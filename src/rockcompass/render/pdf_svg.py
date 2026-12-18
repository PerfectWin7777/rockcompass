"""Vector SVG from one page of a PDF, in pure Python.

The page content stream is read with pypdf and interpreted here: paths,
clipping, colours, transparency, tiling patterns, axial and radial shadings,
form XObjects, images and text. Glyph outlines come from the fonts embedded in
the PDF through fontTools, so the SVG shows the same letters everywhere and
needs no font installed.

Tiling patterns (hatching) are written as real tiles clipped by the filled
shape rather than as an SVG ``<pattern>``: every viewer draws them the same
way, and they stay editable as plain lines in a vector editor.
"""
from __future__ import annotations

import base64
import io
import math
import re
import warnings
from typing import Any

from pypdf import PdfReader
from pypdf.generic import ArrayObject, ContentStream, DictionaryObject, NameObject, StreamObject

ID = (1.0, 0.0, 0.0, 1.0, 0.0, 0.0)


def mul(m, n):
    """Apply m, then n (PDF row-vector convention)."""
    a, b, c, d, e, f = m
    A, B, C, D, E, F = n
    return (a * A + b * C, a * B + b * D, c * A + d * C, c * B + d * D,
            e * A + f * C + E, e * B + f * D + F)


def inv(m):
    a, b, c, d, e, f = m
    det = a * d - b * c
    if abs(det) < 1e-14:
        return None
    ia, ib, ic, id_ = d / det, -b / det, -c / det, a / det
    return (ia, ib, ic, id_, -(e * ia + f * ic), -(e * ib + f * id_))


def num(v: float) -> str:
    if abs(v) < 5e-5:
        return "0"
    s = f"{v:.4f}".rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


def mat(m) -> str:
    return "matrix(" + " ".join(num(v) for v in m) + ")"


def obj(x):
    return x.get_object() if hasattr(x, "get_object") else x


def floats(arr):
    return [float(obj(v)) for v in obj(arr)]


# --------------------------------------------------------------------------- colour

def to_rgb(space, comps):
    """Colour components in a (resolved) colour space to an RGB triple 0..1."""
    name, info = space
    comps = [float(c) for c in comps]
    if name in ("DeviceGray", "CalGray") or (name == "ICCBased" and info == 1):
        g = comps[0] if comps else 0.0
        return (g, g, g)
    if name in ("DeviceRGB", "CalRGB", "Lab") or (name == "ICCBased" and info == 3):
        return tuple((comps + [0, 0, 0])[:3])
    if name == "DeviceCMYK" or (name == "ICCBased" and info == 4):
        c, m, y, k = (comps + [0, 0, 0, 1])[:4]
        return ((1 - c) * (1 - k), (1 - m) * (1 - k), (1 - y) * (1 - k))
    if name == "Indexed":
        base, hival, lookup = info
        n = ncomps(base)
        i = max(0, min(int(comps[0]) if comps else 0, hival))
        vals = [b / 255 for b in lookup[i * n:(i + 1) * n]]
        return to_rgb(base, vals)
    if name in ("Separation", "DeviceN"):
        alt, fn = info
        try:
            return to_rgb(alt, eval_function(fn, comps))
        except Exception:
            t = comps[0] if comps else 1.0
            return (1 - t, 1 - t, 1 - t)
    return (0.0, 0.0, 0.0)


def ncomps(space):
    name, info = space
    return {"DeviceGray": 1, "CalGray": 1, "DeviceRGB": 3, "CalRGB": 3, "Lab": 3,
            "DeviceCMYK": 4, "Indexed": 1, "Separation": 1, "Pattern": 0}.get(
        name, info if name == "ICCBased" else 1)


def hexcolor(rgb):
    return "#" + "".join(f"{max(0, min(255, round(v * 255))):02x}" for v in rgb)


def resolve_space(cs, resources):
    """A colour space operand or object to (name, info)."""
    cs = obj(cs)
    if isinstance(cs, NameObject) or isinstance(cs, str):
        n = str(cs).lstrip("/")
        if n in ("DeviceGray", "DeviceRGB", "DeviceCMYK", "Pattern", "G", "RGB", "CMYK"):
            return ({"G": "DeviceGray", "RGB": "DeviceRGB", "CMYK": "DeviceCMYK"}.get(n, n), None)
        named = obj(obj(resources.get("/ColorSpace", {})) if resources else {}).get("/" + n)
        if named is not None:
            return resolve_space(named, resources)
        return ("DeviceGray", None)
    if isinstance(cs, (list, ArrayObject)):
        kind = str(obj(cs[0])).lstrip("/")
        if kind == "ICCBased":
            return ("ICCBased", int(obj(cs[1]).get("/N", 3)))
        if kind in ("CalRGB", "CalGray", "Lab"):
            return (kind, None)
        if kind == "Pattern":
            return ("Pattern", resolve_space(cs[1], resources) if len(cs) > 1 else None)
        if kind in ("Indexed", "I"):
            look = obj(cs[3])
            data = look.get_data() if isinstance(look, StreamObject) else (
                look.original_bytes if hasattr(look, "original_bytes") else bytes(str(look), "latin1"))
            return ("Indexed", (resolve_space(cs[1], resources), int(obj(cs[2])), data))
        if kind == "Separation":
            return ("Separation", (resolve_space(cs[2], resources), obj(cs[3])))
        if kind == "DeviceN":
            return ("DeviceN", (resolve_space(cs[2], resources), obj(cs[3])))
        return resolve_space(cs[0], resources)
    return ("DeviceGray", None)


# --------------------------------------------------------------------------- functions

def eval_function(fn, inputs):
    fn = obj(fn)
    if isinstance(fn, (list, ArrayObject)):
        return [eval_function(f, inputs)[0] for f in fn]
    t = int(fn.get("/FunctionType"))
    domain = floats(fn.get("/Domain", [0, 1]))
    x = [min(max(float(v), domain[2 * i]), domain[2 * i + 1]) for i, v in enumerate(inputs[:len(domain) // 2])]
    rng = floats(fn["/Range"]) if "/Range" in fn else None
    if t == 2:
        c0 = floats(fn.get("/C0", [0]))
        c1 = floats(fn.get("/C1", [1]))
        n = float(fn.get("/N", 1))
        out = [a + (x[0] ** n) * (b - a) for a, b in zip(c0, c1)]
    elif t == 3:
        funcs = obj(fn["/Functions"])
        bounds = floats(fn.get("/Bounds", []))
        encode = floats(fn["/Encode"])
        k = 0
        while k < len(bounds) and x[0] >= bounds[k]:
            k += 1
        lo = domain[0] if k == 0 else bounds[k - 1]
        hi = domain[1] if k == len(bounds) else bounds[k]
        e0, e1 = encode[2 * k], encode[2 * k + 1]
        u = e0 if hi == lo else e0 + (x[0] - lo) * (e1 - e0) / (hi - lo)
        out = eval_function(funcs[k], [u])
    elif t == 0:
        out = eval_sampled(fn, x, domain)
    elif t == 4:
        nout = len(rng) // 2 if rng else 1
        try:
            out = [float(v) for v in run_calculator(fn.get_data(), x)[-nout:]]
        except Exception:  # a malformed program: use the middle of the range
            out = [0.5] * nout
    else:
        out = [0.5] * (len(rng) // 2 if rng else 1)
    if rng:
        out = [min(max(v, rng[2 * i]), rng[2 * i + 1]) for i, v in enumerate(out)]
    return out


def parse_calculator(data):
    """Nested lists of tokens of a PostScript calculator function."""
    tokens = re.findall(rb"[{}]|[^\s{}]+", data)
    stack = [[]]
    for tok in tokens:
        if tok == b"{":
            stack.append([])
        elif tok == b"}":
            block = stack.pop()
            stack[-1].append(block)
        else:
            word = tok.decode("latin1")
            try:
                stack[-1].append(float(word) if any(c in word for c in ".eE") else int(word))
            except ValueError:
                stack[-1].append(word)
    return stack[0][0] if len(stack[0]) == 1 and isinstance(stack[0][0], list) else stack[0]


def run_calculator(data, inputs):
    """Evaluate a type 4 (PostScript calculator) function."""
    s = list(inputs)

    def num(v):
        return float(v)

    unary = {"abs": abs, "neg": lambda a: -a, "ceiling": math.ceil, "floor": math.floor,
             "round": lambda a: math.floor(a + 0.5), "truncate": math.trunc, "sqrt": math.sqrt,
             "sin": lambda a: math.sin(math.radians(a)), "cos": lambda a: math.cos(math.radians(a)),
             "ln": math.log, "log": math.log10, "cvi": lambda a: int(a), "cvr": float,
             "not": lambda a: (not a) if isinstance(a, bool) else ~int(a)}
    binary = {"add": lambda a, b: a + b, "sub": lambda a, b: a - b, "mul": lambda a, b: a * b,
              "div": lambda a, b: num(a) / b, "idiv": lambda a, b: int(a / b), "mod": lambda a, b: int(math.fmod(a, b)),
              "exp": lambda a, b: num(a) ** b, "atan": lambda a, b: math.degrees(math.atan2(a, b)) % 360,
              "eq": lambda a, b: a == b, "ne": lambda a, b: a != b, "gt": lambda a, b: a > b,
              "ge": lambda a, b: a >= b, "lt": lambda a, b: a < b, "le": lambda a, b: a <= b,
              "and": lambda a, b: (a and b) if isinstance(a, bool) else int(a) & int(b),
              "or": lambda a, b: (a or b) if isinstance(a, bool) else int(a) | int(b),
              "xor": lambda a, b: (a != b) if isinstance(a, bool) else int(a) ^ int(b),
              "bitshift": lambda a, b: int(a) << int(b) if b >= 0 else int(a) >> -int(b)}

    def execute(prog):
        k = 0
        while k < len(prog):
            item = prog[k]
            k += 1
            if isinstance(item, list):
                nxt = prog[k] if k < len(prog) else None
                if nxt == "if":
                    k += 1
                    if s.pop():
                        execute(item)
                elif isinstance(nxt, list) and k + 1 < len(prog) and prog[k + 1] == "ifelse":
                    k += 2
                    execute(item if s.pop() else nxt)
                else:
                    s.append(item)
            elif not isinstance(item, str):
                s.append(item)
            elif item in ("true", "false"):
                s.append(item == "true")
            elif item in binary:
                b, a = s.pop(), s.pop()
                s.append(binary[item](a, b))
            elif item in unary:
                s.append(unary[item](s.pop()))
            elif item == "dup":
                s.append(s[-1])
            elif item == "pop":
                s.pop()
            elif item == "exch":
                s[-1], s[-2] = s[-2], s[-1]
            elif item == "copy":
                n = int(s.pop())
                if n:
                    s.extend(s[-n:])
            elif item == "index":
                s.append(s[-1 - int(s.pop())])
            elif item == "roll":
                j, n = int(s.pop()), int(s.pop())
                if n:
                    part = s[-n:]
                    j %= n
                    s[-n:] = part[-j:] + part[:-j] if j else part
            else:
                raise ValueError(f"unknown operator {item}")

    execute(parse_calculator(data))
    return s


def eval_sampled(fn, x, domain):
    size = [int(obj(s)) for s in obj(fn["/Size"])]
    bps = int(fn["/BitsPerSample"])
    rng = floats(fn["/Range"])
    nout = len(rng) // 2
    encode = floats(fn["/Encode"]) if "/Encode" in fn else [0, size[0] - 1]
    decode = floats(fn["/Decode"]) if "/Decode" in fn else rng
    data = fn.get_data()
    e = encode[0] + (x[0] - domain[0]) * (encode[1] - encode[0]) / ((domain[1] - domain[0]) or 1)
    e = min(max(e, 0), size[0] - 1)
    i0 = int(math.floor(e))
    i1 = min(i0 + 1, size[0] - 1)
    frac = e - i0

    def sample(i, j):
        bit = (i * nout + j) * bps
        if bps == 8:
            v = data[bit // 8]
        elif bps == 16:
            v = data[bit // 8] << 8 | data[bit // 8 + 1]
        else:
            byte = data[bit // 8]
            v = (byte >> (8 - bps - bit % 8)) & ((1 << bps) - 1)
        return v / ((1 << bps) - 1)

    out = []
    for j in range(nout):
        s = sample(i0, j) * (1 - frac) + sample(i1, j) * frac
        out.append(decode[2 * j] + s * (decode[2 * j + 1] - decode[2 * j]))
    return out


# --------------------------------------------------------------------------- fonts

def std_encoding(name):
    from fontTools.encodings import StandardEncoding
    from fontTools.encodings import MacRoman
    if name == "MacRomanEncoding":
        return list(MacRoman.MacRoman)
    if name == "WinAnsiEncoding":
        from fontTools import agl
        enc = list(StandardEncoding.StandardEncoding)
        for code in range(32, 256):
            try:
                ch = bytes([code]).decode("cp1252")
            except UnicodeDecodeError:
                continue
            g = agl.UV2AGL.get(ord(ch))
            if g:
                enc[code] = g
        return enc
    return list(StandardEncoding.StandardEncoding)


class Font:
    """Glyph outlines and widths of one PDF font."""

    def __init__(self, fdict):
        self.d = fdict
        self.subtype = str(fdict.get("/Subtype", "/Type1")).lstrip("/")
        self.composite = self.subtype == "Type0"
        self.glyphs: dict[Any, tuple[str, float]] = {}
        self.matrix = (0.001, 0, 0, 0.001, 0, 0)
        self.glyphset = None
        self.names = None          # simple fonts: code -> glyph name
        self.cid_names = None      # CFF CID fonts: cid -> glyph name
        self.ttf = None
        self.cid_to_gid = None
        self.base = str(fdict.get("/BaseFont", "")).lstrip("/")
        self.type3 = self.subtype == "Type3"
        try:
            self._load()
        except Exception as exc:  # keep going without this font's glyphs
            warnings.warn(f"SVG: glyphs of font {self.base} not read ({exc})")
            self.glyphset = None

    # widths ---------------------------------------------------------------
    def width(self, code):
        if self.composite:
            return self.cid_widths.get(code, self.dw) / 1000
        fc = int(self.d.get("/FirstChar", 0))
        w = self.d.get("/Widths")
        if w is not None:
            w = obj(w)
            if fc <= code < fc + len(w):
                v = float(obj(w[code - fc]))
                return v * (self.matrix[0] if self.type3 else 0.001)
        desc = obj(self.d.get("/FontDescriptor", {})) or {}
        return float(desc.get("/MissingWidth", 0)) / 1000

    def _load(self):
        d = self.d
        if self.type3:
            self.matrix = tuple(floats(d.get("/FontMatrix", [0.001, 0, 0, 0.001, 0, 0])))
            return
        if self.composite:
            desc_font = obj(obj(d["/DescendantFonts"])[0])
            self.dw = float(desc_font.get("/DW", 1000))
            self.cid_widths = {}
            warr = obj(desc_font.get("/W", []))
            i = 0
            while i < len(warr):
                first = int(obj(warr[i]))
                nxt = obj(warr[i + 1])
                if isinstance(nxt, (list, ArrayObject)):
                    for k, v in enumerate(nxt):
                        self.cid_widths[first + k] = float(obj(v))
                    i += 2
                else:
                    last = int(nxt)
                    v = float(obj(warr[i + 2]))
                    for c in range(first, last + 1):
                        self.cid_widths[c] = v
                    i += 3
            desc = obj(desc_font.get("/FontDescriptor"))
            c2g = desc_font.get("/CIDToGIDMap")
            if c2g is not None and isinstance(obj(c2g), StreamObject):
                raw = obj(c2g).get_data()
                self.cid_to_gid = [raw[k] << 8 | raw[k + 1] for k in range(0, len(raw) - 1, 2)]
        else:
            desc = obj(d.get("/FontDescriptor"))
        if desc is None:
            return
        if "/FontFile" in desc:
            ff = obj(desc["/FontFile"])
            self._load_type1(ff.get_data(), int(ff.get("/Length1", 0)), int(ff.get("/Length2", 0)))
        elif "/FontFile3" in desc:
            ff = obj(desc["/FontFile3"])
            kind = str(ff.get("/Subtype", "")).lstrip("/")
            if kind == "OpenType":
                self._load_ttf(ff.get_data())
            else:
                self._load_cff(ff.get_data())
        elif "/FontFile2" in desc:
            self._load_ttf(obj(desc["/FontFile2"]).get_data())
        if not self.composite and self.names is None:
            self.names = self._simple_encoding(None)

    def _load_type1(self, data, length1=None, length2=None):
        from fontTools.t1Lib import T1Font
        if length1 and length2:
            clear, binary = data[:length1], data[length1:length1 + length2]
        else:
            k = data.find(b"eexec")
            k = data.find(b"\n", k) + 1 if k >= 0 else len(data)
            clear, binary = data[:k], data[k:]
        if binary[:4] and all(c in b"0123456789abcdefABCDEF \r\n\t" for c in binary[:64]):
            binary = bytes.fromhex(re.sub(rb"\s", b"", binary).decode("ascii"))
        # pdfTeX drops the 512 zeros and cleartomark that close the eexec part
        trailer = b"\n" + (b"0" * 64 + b"\n") * 8 + b"cleartomark\n"
        chunks = [clear, binary, trailer]
        font = T1Font.__new__(T1Font)
        font.data = b"".join(chunks)
        font.encoding = "ascii"
        font.parse()
        self.glyphset = font["CharStrings"]
        fm = font.font.get("FontMatrix")
        if fm:
            self.matrix = tuple(float(v) for v in fm)
        builtin = font.font.get("Encoding")
        if isinstance(builtin, list):
            builtin = [n if n else ".notdef" for n in builtin]
        else:
            builtin = std_encoding("StandardEncoding")
        self.names = self._simple_encoding(builtin)

    def _load_cff(self, data):
        from fontTools.cffLib import CFFFontSet
        cff = CFFFontSet()
        cff.decompile(io.BytesIO(data), None)
        top = cff[cff.fontNames[0]]
        self.glyphset = top.CharStrings
        fm = getattr(top, "FontMatrix", None)
        if fm:
            self.matrix = tuple(float(v) for v in fm)
        if hasattr(top, "ROS"):
            self.cid_names = {int(n[3:]): n for n in top.charset if n.startswith("cid")}
            self.cid_names.setdefault(0, top.charset[0])
            # FDArray fonts can carry their own matrix; the usual one is 1/1000
            if not fm:
                self.matrix = (0.001, 0, 0, 0.001, 0, 0)
        self.charset = list(top.charset)
        if not self.composite:
            builtin = None
            enc = getattr(top, "Encoding", None)
            if isinstance(enc, list):
                builtin = [n if n else ".notdef" for n in enc] + [".notdef"] * (256 - len(enc))
            elif enc == "ExpertEncoding" or enc is None or enc == "StandardEncoding":
                builtin = std_encoding("StandardEncoding")
            self.names = self._simple_encoding(builtin)

    def _load_ttf(self, data):
        from fontTools.ttLib import TTFont
        tt = TTFont(io.BytesIO(data), lazy=True)
        self.ttf = tt
        self.glyphset = tt.getGlyphSet()
        self.order = tt.getGlyphOrder()
        upem = tt["head"].unitsPerEm if "head" in tt else 1000
        if "CFF " in tt:
            top = tt["CFF "].cff.topDictIndex[0]
            fm = getattr(top, "FontMatrix", None)
            self.matrix = tuple(float(v) for v in fm) if fm else (1 / upem, 0, 0, 1 / upem, 0, 0)
        else:
            self.matrix = (1 / upem, 0, 0, 1 / upem, 0, 0)
        if not self.composite:
            self.names = self._simple_encoding(None)

    def _simple_encoding(self, builtin):
        enc = obj(self.d.get("/Encoding"))
        names = list(builtin) if builtin else None
        diffs = None
        if isinstance(enc, NameObject):
            names = std_encoding(str(enc).lstrip("/"))
        elif isinstance(enc, DictionaryObject):
            base = enc.get("/BaseEncoding")
            if base is not None:
                names = std_encoding(str(base).lstrip("/"))
            diffs = enc.get("/Differences")
        if names is None:
            names = std_encoding("StandardEncoding")
        names = names + [".notdef"] * (256 - len(names))
        if diffs is not None:
            code = 0
            for item in obj(diffs):
                item = obj(item)
                if isinstance(item, NameObject):
                    if 0 <= code < 256:
                        names[code] = str(item).lstrip("/")
                    code += 1
                else:
                    code = int(item)
        return names

    # glyph lookup ---------------------------------------------------------
    def glyph(self, code):
        """SVG path data of the glyph for one character code, in glyph space."""
        if code in self.glyphs:
            return self.glyphs[code]
        d = None
        if self.glyphset is not None:
            name = self._glyph_name(code)
            if name is not None and name in self.glyphset:
                from fontTools.pens.svgPathPen import SVGPathPen
                pen = SVGPathPen(self.glyphset, ntos=lambda v: num(v))
                try:
                    self.glyphset[name].draw(pen)
                    d = pen.getCommands()
                except Exception:
                    d = None
        self.glyphs[code] = d
        return d

    def _glyph_name(self, code):
        if self.composite:
            cid = code
            if self.ttf is not None:
                gid = self.cid_to_gid[cid] if self.cid_to_gid and cid < len(self.cid_to_gid) else cid
                return self.order[gid] if gid < len(self.order) else None
            if self.cid_names is not None:
                return self.cid_names.get(cid)
            cs = getattr(self, "charset", None)
            return cs[cid] if cs and cid < len(cs) else None
        name = self.names[code] if self.names and code < 256 else None
        if self.ttf is not None:
            return self._ttf_simple_name(code, name)
        if name in (None, ".notdef") and getattr(self, "charset", None):
            return None
        return name

    def _ttf_simple_name(self, code, name):
        tt = self.ttf
        if name and name != ".notdef" and name in self.glyphset:
            return name
        cmap = tt["cmap"] if "cmap" in tt else None
        if cmap is not None:
            for pid, eid, cc in ((3, 0, 0xF000 + code), (3, 0, code), (1, 0, code)):
                t = cmap.getcmap(pid, eid)
                if t is not None and cc in t.cmap:
                    return t.cmap[cc]
            if name:
                from fontTools import agl
                uni = agl.toUnicode(name)
                t = cmap.getcmap(3, 1)
                if t is not None and len(uni) == 1 and ord(uni) in t.cmap:
                    return t.cmap[ord(uni)]
        return self.order[code] if code < len(self.order) else None

    def codes(self, data: bytes):
        if self.composite:
            return [data[k] << 8 | data[k + 1] for k in range(0, len(data) - 1, 2)]
        return list(data)


# --------------------------------------------------------------------------- state

class State:
    __slots__ = ("ctm", "clip", "fill", "stroke", "fill_space", "stroke_space", "lw", "cap",
                 "join", "miter", "dash", "dash_phase", "ca", "CA", "font", "size", "tc",
                 "tw", "tz", "tl", "rise", "tr", "softmask", "blend")

    def __init__(self):
        self.ctm = ID
        self.clip = ()
        self.fill = ("color", (0.0, 0.0, 0.0))
        self.stroke = ("color", (0.0, 0.0, 0.0))
        self.fill_space = ("DeviceGray", None)
        self.stroke_space = ("DeviceGray", None)
        self.lw = 1.0
        self.cap = 0
        self.join = 0
        self.miter = 10.0
        self.dash = ()
        self.dash_phase = 0.0
        self.ca = 1.0
        self.CA = 1.0
        self.font = None
        self.size = 0.0
        self.tc = 0.0
        self.tw = 0.0
        self.tz = 1.0
        self.tl = 0.0
        self.rise = 0.0
        self.tr = 0
        self.softmask = False
        self.blend = None

    def copy(self):
        s = State.__new__(State)
        for k in State.__slots__:
            setattr(s, k, getattr(self, k))
        return s


class Converter:
    def __init__(self, pdf: bytes, page: int = 0):
        self.reader = PdfReader(io.BytesIO(pdf))
        self.keep_alive: list = []
        self.page = self.reader.pages[page]
        self.defs: list[str] = []
        self.ids: dict[Any, str] = {}
        self.fonts: dict[int, Font] = {}
        self.glyph_ids: dict[tuple, str] = {}
        self.counter = 0

    def new_id(self, prefix):
        self.counter += 1
        return f"{prefix}{self.counter}"

    def convert(self) -> str:
        box = [float(v) for v in (self.page.cropbox or self.page.mediabox)]
        x0, y0, x1, y1 = min(box[0], box[2]), min(box[1], box[3]), max(box[0], box[2]), max(box[1], box[3])
        self.page_box = (x0, y0, x1, y1)
        out = Output(self)
        res = obj(self.page.get("/Resources")) or DictionaryObject()
        content = self.page.get_contents()
        st = State()
        if content is not None:
            self.run(ContentStream(content, self.reader), res, st, out, base=ID)
        out.close_clips()
        w, h = x1 - x0, y1 - y0
        head = (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
                f'version="1.1" width="{num(w)}pt" height="{num(h)}pt" viewBox="0 0 {num(w)} {num(h)}">\n')
        defs = "<defs>\n" + "\n".join(self.defs) + "\n</defs>\n" if self.defs else ""
        body = f'<g transform="matrix(1 0 0 -1 {num(-x0)} {num(y1)})">\n' + "\n".join(out.lines) + "\n</g>\n"
        return head + defs + body + "</svg>\n"

    # ------------------------------------------------------------------ helpers
    def font(self, ref, resources):
        fonts = obj(resources.get("/Font", {}))
        fobj = obj(fonts.get(ref))
        if fobj is None:
            return None
        raw = fonts.raw_get(ref) if hasattr(fonts, "raw_get") else None
        key = (raw.idnum, raw.generation) if hasattr(raw, "idnum") else id(fobj)
        if key not in self.fonts:
            font = Font(fobj)
            font.key = len(self.fonts) + 1
            self.fonts[key] = font
        return self.fonts[key]

    def clip_id(self, d, ctm, evenodd):
        key = ("clip", d, ctm, evenodd)
        if key not in self.ids:
            cid = self.new_id("c")
            rule = ' clip-rule="evenodd"' if evenodd else ""
            self.defs.append(f'<clipPath id="{cid}" clipPathUnits="userSpaceOnUse">'
                             f'<path transform="{mat(ctm)}" d="{d}"{rule}/></clipPath>')
            self.ids[key] = cid
        return self.ids[key]

    def paint_server(self, paint, space_ctm, resources, base):
        """fill or stroke attribute value for a colour or a pattern."""
        if paint[0] == "color":
            return hexcolor(paint[1])
        _, name, rgb = paint
        pat = obj(obj(resources.get("/Pattern", {})).get(name)) if resources else None
        if pat is None:
            return hexcolor(rgb or (0, 0, 0))
        pm = tuple(floats(pat.get("/Matrix", ID)))
        inv_ctm = inv(space_ctm) or ID
        to_user = mul(mul(pm, base), inv_ctm)
        ptype = int(pat.get("/PatternType", 1))
        if ptype == 2:
            gid = self.gradient(obj(pat["/Shading"]), to_user, resources)
            return f"url(#{gid})" if gid else "#808080"
        key = ("pat", id(pat), rgb, to_user)
        if key not in self.ids:
            self.ids[key] = self.tiling(pat, rgb, to_user)
        return f"url(#{self.ids[key]})"

    def pattern_cell(self, pat, rgb):
        """Defs id of one tiling-pattern cell, clipped to its BBox, in pattern space."""
        key = ("cell", id(pat), rgb)
        if key in self.ids:
            return self.ids[key]
        bbox = floats(pat["/BBox"])
        res = obj(pat.get("/Resources")) or DictionaryObject()
        cell = Output(self)
        st = State()
        if int(pat.get("/PaintType", 1)) == 2 and rgb is not None:
            st.fill = st.stroke = ("color", rgb)
            cell.forced = rgb
        self.run(ContentStream(pat, self.reader), res, st, cell, base=ID)
        cell.close_clips()
        bx0, by0, bx1, by1 = min(bbox[0], bbox[2]), min(bbox[1], bbox[3]), max(bbox[0], bbox[2]), max(bbox[1], bbox[3])
        cid = self.new_id("c")
        self.defs.append(f'<clipPath id="{cid}" clipPathUnits="userSpaceOnUse"><rect x="{num(bx0)}" y="{num(by0)}" '
                         f'width="{num(bx1 - bx0)}" height="{num(by1 - by0)}"/></clipPath>')
        gid = self.new_id("t")
        self.defs.append(f'<g id="{gid}" clip-path="url(#{cid})">' + "".join(cell.lines) + "</g>")
        self.ids[key] = (gid, (bx0, by0, bx1, by1))
        return self.ids[key]

    def tiled_fill(self, st, d, pts, evenodd, resources, base):
        """A tiling-pattern fill drawn as real tiles clipped by the shape.

        Every SVG renderer draws this the same way, unlike <pattern>, which
        some renderers rasterise at low resolution.
        """
        _, name, rgb = st.fill
        pat = obj(obj(resources.get("/Pattern", {})).get(name)) if resources else None
        if pat is None or int(pat.get("/PatternType", 1)) != 1 or not pts:
            return None
        to_page = mul(tuple(floats(pat.get("/Matrix", ID))), base)
        from_page = inv(to_page)
        if from_page is None:
            return None
        xs, ys = float(pat["/XStep"]), float(pat["/YStep"])
        if not xs or not ys:
            return None
        page_pts = [(x * st.ctm[0] + y * st.ctm[2] + st.ctm[4], x * st.ctm[1] + y * st.ctm[3] + st.ctm[5]) for x, y in pts]
        px0, px1 = min(p[0] for p in page_pts), max(p[0] for p in page_pts)
        py0, py1 = min(p[1] for p in page_pts), max(p[1] for p in page_pts)
        bx0, by0, bx1, by1 = self.page_box
        px0, py0, px1, py1 = max(px0, bx0 - 5), max(py0, by0 - 5), min(px1, bx1 + 5), min(py1, by1 + 5)
        if px0 >= px1 or py0 >= py1:
            return ""
        corners = [(x * from_page[0] + y * from_page[2] + from_page[4], x * from_page[1] + y * from_page[3] + from_page[5])
                   for x, y in ((px0, py0), (px1, py0), (px0, py1), (px1, py1))]
        gid, (cx0, cy0, cx1, cy1) = self.pattern_cell(pat, rgb)
        ax, ay = abs(xs), abs(ys)
        u0, u1 = min(c[0] for c in corners), max(c[0] for c in corners)
        v0, v1 = min(c[1] for c in corners), max(c[1] for c in corners)
        i0, i1 = math.floor((u0 - cx1) / ax), math.ceil((u1 - cx0) / ax)
        j0, j1 = math.floor((v0 - cy1) / ay), math.ceil((v1 - cy0) / ay)
        if (i1 - i0 + 1) * (j1 - j0 + 1) > 200000:
            return None
        clip = self.clip_id(d, st.ctm, evenodd)
        op = f' opacity="{num(st.ca)}"' if st.ca < 1 else ""
        uses = "".join(f'<use xlink:href="#{gid}" x="{num(i * ax)}" y="{num(j * ay)}"/>'
                       for i in range(i0, i1 + 1) for j in range(j0, j1 + 1))
        return f'<g clip-path="url(#{clip})"{op}><g transform="{mat(to_page)}">{uses}</g></g>'

    def tiling(self, pat, rgb, to_user):
        """An SVG <pattern>, used where a tiled copy cannot be made (pattern strokes)."""
        pid = self.new_id("p")
        xs, ys = abs(float(pat["/XStep"])), abs(float(pat["/YStep"]))
        cellg, (bx0, by0, bx1, by1) = self.pattern_cell(pat, rgb)
        # every copy of the cell whose box meets the tile [0, xs] x [0, ys]
        i0, i1 = math.floor((0 - bx1) / xs), math.ceil((xs - bx0) / xs)
        j0, j1 = math.floor((0 - by1) / ys), math.ceil((ys - by0) / ys)
        copies = "".join(f'<use xlink:href="#{cellg}" x="{num(i * xs)}" y="{num(j * ys)}"/>'
                         for i in range(i0, i1 + 1) for j in range(j0, j1 + 1))
        self.defs.append(f'<pattern id="{pid}" patternUnits="userSpaceOnUse" x="0" y="0" width="{num(xs)}" '
                         f'height="{num(ys)}" patternTransform="{mat(to_user)}">{copies}</pattern>')
        return pid

    def gradient(self, sh, to_user, resources):
        stype = int(sh.get("/ShadingType", 0))
        if stype not in (2, 3):
            return None
        space = resolve_space(sh.get("/ColorSpace", "/DeviceRGB"), resources)
        coords = floats(sh["/Coords"])
        dom = floats(sh.get("/Domain", [0, 1]))
        fn = sh.get("/Function")
        n = 48
        stops = []
        for k in range(n + 1):
            t = dom[0] + (dom[1] - dom[0]) * k / n
            rgb = to_rgb(space, eval_function(fn, [t]))
            stops.append((k / n, hexcolor(rgb)))
        # BooleanObject(False) is truthy, so compare with True
        extend = [obj(e) == True for e in obj(sh.get("/Extend", [False, False]))] or [False, False]  # noqa: E712
        clear = "#000000"
        gid = self.new_id("s")
        if stype == 2:
            x0, y0, x1, y1 = coords
            # nothing is painted beyond an end that is not extended
            if not extend[0]:
                stops = [(0, clear, 0)] + stops
            if not extend[-1]:
                stops = stops + [(1, clear, 0)]
            head = (f'<linearGradient id="{gid}" gradientUnits="userSpaceOnUse" x1="{num(x0)}" y1="{num(y0)}" '
                    f'x2="{num(x1)}" y2="{num(y1)}" gradientTransform="{mat(to_user)}">')
            tail = "</linearGradient>"
        else:
            x0, y0, r0, x1, y1, r1 = coords
            if r1 < r0:  # draw from the larger circle: swap and reverse the stops
                x0, y0, r0, x1, y1, r1 = x1, y1, r1, x0, y0, r0
                stops = [(1 - o, c) for o, c in reversed(stops)]
                extend = extend[::-1]
            rr = r1 or 1e-6
            stops = [((r0 + o * (r1 - r0)) / rr, c) for o, c in stops]
            # nothing is painted inside the start circle or outside the end circle
            # when that end is not extended
            if not extend[0] and r0 > 0:
                stops = [(0, clear, 0), (r0 / rr, clear, 0)] + stops
            if not extend[-1]:
                stops = stops + [(1, clear, 0)]
            head = (f'<radialGradient id="{gid}" gradientUnits="userSpaceOnUse" cx="{num(x1)}" cy="{num(y1)}" '
                    f'r="{num(r1)}" fx="{num(x0)}" fy="{num(y0)}" gradientTransform="{mat(to_user)}">')
            tail = "</radialGradient>"
        body = "".join(f'<stop offset="{num(st[0])}" stop-color="{st[1]}"' + (' stop-opacity="0"/>' if len(st) > 2 else "/>")
                       for st in stops)
        self.defs.append(head + body + tail)
        return gid

    def glyph_use(self, font, code):
        key = (font.key, code)
        if key not in self.glyph_ids:
            d = font.glyph(code)
            if d is None:
                self.glyph_ids[key] = None
            else:
                gid = f"g{font.key}-{code}"
                self.defs.append(f'<path id="{gid}" d="{d}"/>')
                self.glyph_ids[key] = gid
        return self.glyph_ids[key]

    # ------------------------------------------------------------------ interpreter
    def run(self, content, resources, st, out, base):
        stack = []
        path: list[str] = []
        pts: list[tuple] = []
        pending_clip = None
        text_m = ID
        line_m = ID
        for operands, op in content.operations:
            op = op.decode("latin1") if isinstance(op, bytes) else op
            if op == "q":
                stack.append(st.copy())
            elif op == "Q":
                if stack:
                    st = stack.pop()
            elif op == "cm":
                st.ctm = mul(tuple(float(v) for v in operands), st.ctm)
            elif op == "w":
                st.lw = float(operands[0])
            elif op == "J":
                st.cap = int(operands[0])
            elif op == "j":
                st.join = int(operands[0])
            elif op == "M":
                st.miter = float(operands[0])
            elif op == "d":
                st.dash = tuple(float(v) for v in operands[0])
                st.dash_phase = float(operands[1])
            elif op == "gs":
                self.ext_gstate(obj(obj(resources.get("/ExtGState", {})).get(operands[0])), st, resources)
            # path construction
            elif op == "m":
                path.append(f"M{num(float(operands[0]))} {num(float(operands[1]))}")
                cur = (float(operands[0]), float(operands[1]))
                pts.append(cur)
            elif op == "l":
                path.append(f"L{num(float(operands[0]))} {num(float(operands[1]))}")
                cur = (float(operands[0]), float(operands[1]))
                pts.append(cur)
            elif op == "c":
                v = [float(x) for x in operands]
                path.append("C" + " ".join(num(x) for x in v))
                cur = (v[4], v[5])
                pts.extend(((v[0], v[1]), (v[2], v[3]), cur))
            elif op == "v":
                v = [float(x) for x in operands]
                path.append("C" + " ".join(num(x) for x in (cur[0], cur[1], *v)))
                cur = (v[2], v[3])
                pts.extend(((v[0], v[1]), cur))
            elif op == "y":
                v = [float(x) for x in operands]
                path.append("C" + " ".join(num(x) for x in (*v, v[2], v[3])))
                cur = (v[2], v[3])
                pts.extend(((v[0], v[1]), cur))
            elif op == "h":
                path.append("Z")
            elif op == "re":
                x, y, w, h = (float(v) for v in operands)
                path.append(f"M{num(x)} {num(y)}H{num(x + w)}V{num(y + h)}H{num(x)}Z")
                cur = (x, y)
                pts.extend(((x, y), (x + w, y + h)))
            elif op in ("W", "W*"):
                pending_clip = op == "W*"
            elif op in ("S", "s", "f", "F", "f*", "B", "B*", "b", "b*", "n"):
                if op in ("s", "b", "b*"):
                    path.append("Z")
                d = " ".join(path)
                if op != "n" and d:
                    fill = op in ("f", "F", "f*", "B", "B*", "b", "b*")
                    stroke = op in ("S", "s", "B", "B*", "b", "b*")
                    out.path(st, d, pts, fill, stroke, op.endswith("*"), resources, base)
                if pending_clip is not None and d:
                    st.clip = st.clip + (self.clip_id(d, st.ctm, pending_clip),)
                pending_clip = None
                path = []
                pts = []
            # colour
            elif op in ("CS", "cs"):
                space = resolve_space(operands[0], resources)
                default = ("color", to_rgb(space, [0] * ncomps(space) if space[0] != "DeviceCMYK" else [0, 0, 0, 1])) \
                    if space[0] != "Pattern" else ("color", (0, 0, 0))
                if op == "CS":
                    st.stroke_space, st.stroke = space, default
                else:
                    st.fill_space, st.fill = space, default
            elif op in ("SC", "SCN", "sc", "scn"):
                space = st.stroke_space if op.isupper() else st.fill_space
                if space[0] == "Pattern":
                    name = operands[-1] if operands and isinstance(operands[-1], NameObject) else None
                    comps = [float(v) for v in operands if not isinstance(v, NameObject)]
                    rgb = to_rgb(space[1], comps) if (space[1] and comps) else None
                    paint = ("pattern", name, rgb) if name else ("color", rgb or (0, 0, 0))
                else:
                    paint = ("color", to_rgb(space, [float(v) for v in operands if not isinstance(v, NameObject)]))
                if op.isupper():
                    st.stroke = paint
                else:
                    st.fill = paint
            elif op in ("G", "g"):
                paint = ("color", to_rgb(("DeviceGray", None), operands))
                if op == "G":
                    st.stroke, st.stroke_space = paint, ("DeviceGray", None)
                else:
                    st.fill, st.fill_space = paint, ("DeviceGray", None)
            elif op in ("RG", "rg"):
                paint = ("color", to_rgb(("DeviceRGB", None), operands))
                if op == "RG":
                    st.stroke, st.stroke_space = paint, ("DeviceRGB", None)
                else:
                    st.fill, st.fill_space = paint, ("DeviceRGB", None)
            elif op in ("K", "k"):
                paint = ("color", to_rgb(("DeviceCMYK", None), operands))
                if op == "K":
                    st.stroke, st.stroke_space = paint, ("DeviceCMYK", None)
                else:
                    st.fill, st.fill_space = paint, ("DeviceCMYK", None)
            # shading, XObjects, images
            elif op == "sh":
                sh = obj(obj(resources.get("/Shading", {})).get(operands[0]))
                if sh is not None:
                    out.shading(st, sh, resources)
            elif op == "Do":
                xo = obj(obj(resources.get("/XObject", {})).get(operands[0]))
                if xo is None:
                    continue
                sub = str(xo.get("/Subtype", "")).lstrip("/")
                if sub == "Form":
                    saved = st.copy()
                    m = tuple(floats(xo.get("/Matrix", ID)))
                    st.ctm = mul(m, st.ctm)
                    bb = xo.get("/BBox")
                    if bb is not None:
                        b = floats(bb)
                        d = f"M{num(b[0])} {num(b[1])}H{num(b[2])}V{num(b[3])}H{num(b[0])}Z"
                        st.clip = st.clip + (self.clip_id(d, st.ctm, False),)
                    sub_res = obj(xo.get("/Resources")) or resources
                    self.run(ContentStream(xo, self.reader), sub_res, st, out, base=st.ctm)
                    st = saved
                elif sub == "Image":
                    out.image(st, xo, resources)
            elif op == "INLINE IMAGE":
                out.inline_image(st, operands[0], resources)
            # text
            elif op == "BT":
                text_m = line_m = ID
            elif op == "ET":
                pass
            elif op == "Tc":
                st.tc = float(operands[0])
            elif op == "Tw":
                st.tw = float(operands[0])
            elif op == "Tz":
                st.tz = float(operands[0]) / 100
            elif op == "TL":
                st.tl = float(operands[0])
            elif op == "Ts":
                st.rise = float(operands[0])
            elif op == "Tr":
                st.tr = int(operands[0])
            elif op == "Tf":
                st.font = self.font(operands[0], resources)
                st.size = float(operands[1])
            elif op == "Td":
                line_m = mul((1, 0, 0, 1, float(operands[0]), float(operands[1])), line_m)
                text_m = line_m
            elif op == "TD":
                st.tl = -float(operands[1])
                line_m = mul((1, 0, 0, 1, float(operands[0]), float(operands[1])), line_m)
                text_m = line_m
            elif op == "Tm":
                line_m = text_m = tuple(float(v) for v in operands)
            elif op == "T*":
                line_m = mul((1, 0, 0, 1, 0, -st.tl), line_m)
                text_m = line_m
            elif op in ("Tj", "'", '"', "TJ"):
                if op == "'":
                    line_m = mul((1, 0, 0, 1, 0, -st.tl), line_m)
                    text_m = line_m
                elif op == '"':
                    st.tw, st.tc = float(operands[0]), float(operands[1])
                    line_m = mul((1, 0, 0, 1, 0, -st.tl), line_m)
                    text_m = line_m
                items = operands[0] if op == "TJ" else [operands[-1]]
                text_m = out.text(st, items, text_m, resources, base)
        return st

    def ext_gstate(self, gs, st, resources):
        if gs is None:
            return
        for k, v in gs.items():
            v = obj(v)
            if k == "/CA":
                st.CA = float(v)
            elif k == "/ca":
                st.ca = float(v)
            elif k == "/LW":
                st.lw = float(v)
            elif k == "/LC":
                st.cap = int(v)
            elif k == "/LJ":
                st.join = int(v)
            elif k == "/ML":
                st.miter = float(v)
            elif k == "/D":
                st.dash = tuple(float(obj(x)) for x in obj(v[0]))
                st.dash_phase = float(obj(v[1]))
            elif k == "/Font":
                st.font = Font(obj(v[0]))
                st.font.key = f"x{len(self.keep_alive)}"
                self.keep_alive.append(st.font)
                st.size = float(obj(v[1]))
            elif k == "/SMask":
                st.softmask = not (isinstance(v, NameObject) and str(v) == "/None")
            elif k == "/BM":
                b = str(v[0] if isinstance(v, (list, ArrayObject)) else v).lstrip("/")
                st.blend = None if b in ("Normal", "Compatible") else b


BLEND = {"Multiply": "multiply", "Screen": "screen", "Overlay": "overlay", "Darken": "darken",
         "Lighten": "lighten", "ColorDodge": "color-dodge", "ColorBurn": "color-burn",
         "HardLight": "hard-light", "SoftLight": "soft-light", "Difference": "difference",
         "Exclusion": "exclusion", "Hue": "hue", "Saturation": "saturation", "Color": "color",
         "Luminosity": "luminosity"}


class Output:
    """SVG elements of one content stream, with clip groups opened as needed."""

    def __init__(self, conv: Converter):
        self.conv = conv
        self.lines: list[str] = []
        self.open: tuple = ()
        self.forced = None

    def set_clip(self, clip):
        k = 0
        while k < len(self.open) and k < len(clip) and self.open[k] == clip[k]:
            k += 1
        for _ in range(len(self.open) - k):
            self.lines.append("</g>")
        for cid in clip[k:]:
            self.lines.append(f'<g clip-path="url(#{cid})">')
        self.open = tuple(clip)

    def close_clips(self):
        self.set_clip(())

    def style(self, st, fill, stroke, evenodd, resources, base):
        conv = self.conv
        a = []
        if fill:
            a.append(f'fill="{conv.paint_server(st.fill, st.ctm, resources, base)}"')
            if evenodd:
                a.append('fill-rule="evenodd"')
            if st.ca < 1:
                a.append(f'fill-opacity="{num(st.ca)}"')
        else:
            a.append('fill="none"')
        if stroke:
            a.append(f'stroke="{conv.paint_server(st.stroke, st.ctm, resources, base)}"')
            lw = st.lw
            if lw <= 0:  # thinnest line the device can draw
                det = abs(st.ctm[0] * st.ctm[3] - st.ctm[1] * st.ctm[2]) or 1
                lw = 0.25 / math.sqrt(det)
            a.append(f'stroke-width="{num(lw)}"')
            if st.cap:
                a.append(f'stroke-linecap="{("butt", "round", "square")[min(st.cap, 2)]}"')
            if st.join:
                a.append(f'stroke-linejoin="{("miter", "round", "bevel")[min(st.join, 2)]}"')
            if st.join == 0 and st.miter != 4:
                a.append(f'stroke-miterlimit="{num(max(st.miter, 1))}"')
            if st.dash and any(v > 0 for v in st.dash):
                a.append('stroke-dasharray="' + " ".join(num(v) for v in st.dash) + '"')
                if st.dash_phase:
                    a.append(f'stroke-dashoffset="{num(st.dash_phase)}"')
            if st.CA < 1:
                a.append(f'stroke-opacity="{num(st.CA)}"')
        if st.blend in BLEND:
            a.append(f'style="mix-blend-mode:{BLEND[st.blend]}"')
        return " ".join(a)

    def path(self, st, d, pts, fill, stroke, evenodd, resources, base):
        if self.forced is not None:
            st = st.copy()
            st.fill = st.stroke = ("color", self.forced)
        self.set_clip(st.clip)
        if fill and st.fill[0] == "pattern":
            tiled = self.conv.tiled_fill(st, d, pts, evenodd, resources, base)
            if tiled is not None:
                self.lines.append(tiled)
                if not stroke:
                    return
                fill = False
        self.lines.append(f'<path transform="{mat(st.ctm)}" d="{d}" {self.style(st, fill, stroke, evenodd, resources, base)}/>')

    def shading(self, st, sh, resources):
        self.set_clip(st.clip)
        gid = self.conv.gradient(sh, st.ctm, resources)
        x0, y0, x1, y1 = self.conv.page_box
        op = f' fill-opacity="{num(st.ca)}"' if st.ca < 1 else ""
        if gid is None:
            return
        bb = sh.get("/BBox")
        if bb is not None:
            b = floats(bb)
            self.lines.append(f'<path transform="{mat(st.ctm)}" d="M{num(b[0])} {num(b[1])}H{num(b[2])}V{num(b[3])}H{num(b[0])}Z" '
                              f'fill="url(#{self.conv.gradient(sh, ID, resources)})"{op}/>')
            return
        pad = 10
        self.lines.append(f'<rect x="{num(x0 - pad)}" y="{num(y0 - pad)}" width="{num(x1 - x0 + 2 * pad)}" '
                          f'height="{num(y1 - y0 + 2 * pad)}" fill="url(#{gid})"{op}/>')

    def text(self, st, items, tm, resources, base):
        font = st.font
        if font is None:
            return tm
        mode = st.tr % 4
        th = st.tz
        conv = self.conv
        for item in items:
            item = obj(item)
            if not isinstance(item, (bytes, str)) and not hasattr(item, "original_bytes"):
                try:
                    tm = mul((1, 0, 0, 1, -float(item) / 1000 * st.size * th, 0), tm)
                except (TypeError, ValueError):
                    pass
                continue
            data = item.original_bytes if hasattr(item, "original_bytes") else (
                item if isinstance(item, bytes) else item.encode("latin1"))
            for code in font.codes(data):
                if mode != 3:
                    trm = mul((st.size * th, 0, 0, st.size, 0, st.rise), mul(tm, st.ctm))
                    if font.type3:
                        self.type3_glyph(st, font, code, trm, resources)
                    else:
                        gid = conv.glyph_use(font, code)
                        if gid is not None:
                            self.set_clip(st.clip)
                            full = mul(font.matrix, trm)
                            sst = st.copy()
                            sst.ctm = full
                            attrs = self.style(sst, mode in (0, 2), mode in (1, 2), False, resources, base)
                            if mode in (1, 2):  # stroke width is in text space
                                attrs = re.sub(r'stroke-width="[^"]*"',
                                               f'stroke-width="{num(st.lw / math.sqrt(abs(font.matrix[0] * font.matrix[3]) or 1) / max(st.size, 1e-6))}"',
                                               attrs)
                            self.lines.append(f'<use xlink:href="#{gid}" transform="{mat(full)}" {attrs}/>')
                w0 = font.width(code)
                single_space = (not font.composite and code == 32) or (font.composite and code == 32)
                tx = (w0 * st.size + st.tc + (st.tw if single_space else 0)) * th
                tm = mul((1, 0, 0, 1, tx, 0), tm)
        return tm

    def type3_glyph(self, st, font, code, trm, resources):
        procs = obj(font.d.get("/CharProcs", {}))
        names = font._simple_encoding(None)
        proc = obj(procs.get("/" + names[code])) if code < len(names) else None
        if proc is None:
            return
        sub = st.copy()
        sub.ctm = mul(font.matrix, trm)
        res = obj(font.d.get("/Resources")) or resources
        self.conv.run(ContentStream(proc, self.conv.reader), res, sub, self, base=sub.ctm)

    def image(self, st, xo, resources):
        try:
            img = xo.decode_as_image()
        except Exception as exc:
            warnings.warn(f"SVG: an image was left out ({exc})")
            return
        self._emit_image(st, img)

    def inline_image(self, st, settings, resources):
        warnings.warn("SVG: an inline image was left out")

    def _emit_image(self, st, img):
        buf = io.BytesIO()
        if img.mode not in ("RGB", "RGBA", "L", "LA"):
            img = img.convert("RGBA")
        img.save(buf, format="PNG")
        data = base64.b64encode(buf.getvalue()).decode("ascii")
        self.set_clip(st.clip)
        op = f' opacity="{num(st.ca)}"' if st.ca < 1 else ""
        self.lines.append(f'<image transform="{mat(mul((1, 0, 0, -1, 0, 1), st.ctm))}" width="1" height="1" '
                          f'preserveAspectRatio="none" xlink:href="data:image/png;base64,{data}"{op}/>')


def convert(pdf: bytes, page: int = 0) -> str:
    """SVG text of one page (counted from 0) of a PDF."""
    return Converter(pdf, page).convert()
