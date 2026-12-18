"""Boolean expressions for the logic tools: parsing, evaluation, LaTeX and minimisation.

Shared by ``truth_table``, ``karnaugh_map``, ``logic_diagram`` and
``timing_diagram``. No drawing here.

Syntax, from the loosest to the tightest binding:

* OR: ``+``, ``|``, ``or``, ``∨``; NOR: ``nor``
* XOR: ``^``, ``xor``, ``⊕``; XNOR: ``xnor``, ``⊙``
* AND: ``.``, ``*``, ``&``, ``and``, ``·``, ``∧``, or two operands side by side (``AB``,
  ``A(B+C)``); NAND: ``nand``
* NOT: ``!A``, ``~A``, ``¬A``, ``not A``, ``/A`` or ``A'`` (after)
* constants ``0`` and ``1``; brackets ``( )`` and ``[ ]``

A variable is one letter followed by digits or underscores (``A``, ``x1``,
``S_0``), so ``AB`` reads as A AND B. Longer names (``Cin``) are read whole
when they are listed in ``variables``.
"""

from __future__ import annotations

import itertools
import re
from typing import Dict, List, Optional, Sequence, Tuple, Union

Node = Tuple  # ("var", name) | ("const", 0/1) | ("not", node) | (op, [nodes])

OPS = ("or", "nor", "xor", "xnor", "and", "nand")
_WORDS = {"or": "or", "nor": "nor", "xor": "xor", "xnor": "xnor", "and": "and", "nand": "nand", "not": "not"}
_SYMBOLS = {"+": "or", "|": "or", "∨": "or", "^": "xor", "⊕": "xor", "⊙": "xnor", ".": "and", "*": "and",
            "&": "and", "·": "and", "∧": "and", "×": "and", "!": "not", "~": "not", "¬": "not", "/": "not",
            "(": "(", ")": ")", "[": "(", "]": ")", "'": "'", "’": "'", "′": "'"}


class LogicError(ValueError):
    pass


def tokenize(text: str, variables: Sequence[str] = ()) -> List[Tuple[str, str]]:
    names = sorted(variables, key=len, reverse=True)
    out: List[Tuple[str, str]] = []
    i, s = 0, str(text)
    while i < len(s):
        c = s[i]
        if c.isspace():
            i += 1
            continue
        if c in _SYMBOLS:
            out.append(("op", _SYMBOLS[c]))
            i += 1
            continue
        if c in "01":
            out.append(("const", c))
            i += 1
            continue
        word = re.match(r"[A-Za-z_][A-Za-z0-9_]*", s[i:])
        if not word:
            raise LogicError(f"unexpected character {c!r} in {text!r}")
        w = word.group(0)
        if w.lower() in _WORDS and w.lower() not in names:
            out.append(("op", _WORDS[w.lower()]))
            i += len(w)
            continue
        hit = next((n for n in names if s.startswith(n, i) and not (
            len(s) > i + len(n) and re.match(r"[0-9_]", s[i + len(n)]))), None)
        if hit:
            out.append(("var", hit))
            i += len(hit)
            continue
        m = re.match(r"[A-Za-z][0-9_]*", s[i:])
        out.append(("var", m.group(0)))
        i += len(m.group(0))
    return out


class _Parser:
    LEVELS = (("or", "nor"), ("xor", "xnor"), ("and", "nand"))

    def __init__(self, tokens, text):
        self.t, self.i, self.text = tokens, 0, text

    def peek(self):
        return self.t[self.i] if self.i < len(self.t) else None

    def take(self):
        tok = self.peek()
        self.i += 1
        return tok

    def parse(self) -> Node:
        if not self.t:
            raise LogicError("the expression is empty")
        node = self.level(0)
        if self.peek() is not None:
            raise LogicError(f"unexpected {self.peek()[1]!r} in {self.text!r}")
        return node

    def level(self, k: int) -> Node:
        if k == len(self.LEVELS):
            return self.unary()
        ops = self.LEVELS[k]
        node = self.level(k + 1)
        while True:
            tok = self.peek()
            starts = tok is not None and (tok[0] in ("var", "const") or tok[1] in ("(", "not"))
            if tok is not None and tok[0] == "op" and tok[1] in ops:
                op = self.take()[1]
            elif k == 2 and starts:
                op = "and"  # operands side by side
            else:
                return node
            right = self.level(k + 1)
            if op in ("and", "or", "xor") and node[0] == op:
                node = (op, node[1] + [right])
            else:
                node = (op, [node, right])

    def unary(self) -> Node:
        tok = self.take()
        if tok is None:
            raise LogicError(f"the expression {self.text!r} ends too early")
        if tok == ("op", "not"):
            node: Node = ("not", self.unary())
        elif tok == ("op", "("):
            node = self.level(0)
            if self.take() != ("op", ")"):
                raise LogicError(f"a bracket is not closed in {self.text!r}")
        elif tok[0] == "var":
            node = ("var", tok[1])
        elif tok[0] == "const":
            node = ("const", int(tok[1]))
        else:
            raise LogicError(f"unexpected {tok[1]!r} in {self.text!r}")
        while self.peek() == ("op", "'"):
            self.take()
            node = ("not", node)
        return node


def parse(text: str, variables: Sequence[str] = ()) -> Node:
    return _Parser(tokenize(text, variables), text).parse()


def variables_of(node: Node, acc: Optional[List[str]] = None) -> List[str]:
    acc = [] if acc is None else acc
    if node[0] == "var":
        if node[1] not in acc:
            acc.append(node[1])
    elif node[0] == "not":
        variables_of(node[1], acc)
    elif node[0] in OPS:
        for c in node[1]:
            variables_of(c, acc)
    return acc


def evaluate(node: Node, env: Dict[str, int]) -> int:
    kind = node[0]
    if kind == "var":
        return env[node[1]]
    if kind == "const":
        return node[1]
    if kind == "not":
        return 1 - evaluate(node[1], env)
    vals = [evaluate(c, env) for c in node[1]]
    if kind == "and":
        return int(all(vals))
    if kind == "nand":
        return 1 - int(all(vals))
    if kind == "or":
        return int(any(vals))
    if kind == "nor":
        return 1 - int(any(vals))
    if kind == "xor":
        return sum(vals) % 2
    if kind == "xnor":
        return 1 - sum(vals) % 2
    raise LogicError(f"unknown node {kind}")


def var_tex(name: str) -> str:
    if not re.fullmatch(r"[A-Za-z0-9_]+", name or ""):  # anything else is shown as text
        from ...render.escape import safe_text

        return r"\text{" + safe_text(name, max_length=20) + "}"
    m = re.match(r"^([A-Za-z]+)_?([0-9]+)$", name)
    if m:
        base = m.group(1) if len(m.group(1)) == 1 else r"\mathit{" + m.group(1) + "}"
        return rf"{base}_{{{m.group(2)}}}"
    if len(name) > 1:
        return r"\mathit{" + name.replace("_", r"\_") + "}"
    return name


_PREC = {"or": 1, "nor": 1, "xor": 2, "xnor": 2, "and": 3, "nand": 3, "not": 4, "var": 5, "const": 5}


def to_tex(node: Node, parent: int = 0) -> str:
    """Math-mode LaTeX: overlines for NOT, a centred dot for AND, + for OR."""
    kind = node[0]
    if kind == "var":
        return var_tex(node[1])
    if kind == "const":
        return str(node[1])
    if kind == "not":
        return r"\overline{" + to_tex(node[1], 0) + "}"
    sep = {"and": r" \cdot ", "or": " + ", "xor": r" \oplus ", "xnor": r" \odot ", "nand": r" \uparrow ",
           "nor": r" \downarrow "}[kind]
    p = _PREC[kind]
    body = sep.join(to_tex(c, p + (1 if kind in ("nand", "nor") else 0)) for c in node[1])
    return rf"\left({body}\right)" if p <= parent else body


def to_text(node: Node, parent: int = 0) -> str:
    kind = node[0]
    if kind == "var":
        return node[1]
    if kind == "const":
        return str(node[1])
    if kind == "not":
        inner = to_text(node[1], 4)
        return inner + "'"
    sep = {"and": ".", "or": " + ", "xor": " xor ", "xnor": " xnor ", "nand": " nand ", "nor": " nor "}[kind]
    p = _PREC[kind]
    body = sep.join(to_text(c, p + (1 if kind in ("nand", "nor") else 0)) for c in node[1])
    return f"({body})" if p <= parent else body


# -- truth tables and minimisation ------------------------------------------------

def rows(names: Sequence[str]) -> List[Dict[str, int]]:
    """All combinations, the first variable as the most significant bit."""
    n = len(names)
    return [{v: (k >> (n - 1 - j)) & 1 for j, v in enumerate(names)} for k in range(2 ** n)]


Cube = Tuple[int, int]  # (value, mask of the bits that are free)


def _combine(a: Cube, b: Cube) -> Optional[Cube]:
    if a[1] != b[1]:
        return None
    d = a[0] ^ b[0]
    if d and not d & (d - 1):
        return (a[0] & ~d, a[1] | d)
    return None


def prime_implicants(ones: Sequence[int], dont: Sequence[int], n: int) -> List[Cube]:
    current = {(m, 0) for m in set(ones) | set(dont)}
    primes = set()
    while current:
        nxt, used = set(), set()
        cur = sorted(current)
        for a, b in itertools.combinations(cur, 2):
            c = _combine(a, b)
            if c is not None:
                nxt.add(c)
                used.add(a)
                used.add(b)
        primes |= current - used
        current = nxt
    return sorted(primes, key=lambda c: (-bin(c[1]).count("1"), c[0]))


def covers(c: Cube, m: int) -> bool:
    return (m & ~c[1]) == c[0]


def minimal_cover(ones: Sequence[int], dont: Sequence[int], n: int) -> List[Cube]:
    """A minimal sum of products: fewest terms, then fewest literals (exact, by Petrick's method)."""
    ones = sorted(set(ones))
    if not ones:
        return []
    if len(set(ones) | set(dont)) == 2 ** n:
        return [(0, 2 ** n - 1)]
    primes = prime_implicants(ones, dont, n)
    chosen: List[Cube] = []
    left = set(ones)
    # essential prime implicants first
    for m in ones:
        cov = [p for p in primes if covers(p, m)]
        if len(cov) == 1 and cov[0] not in chosen:
            chosen.append(cov[0])
    for p in chosen:
        left -= {m for m in left if covers(p, m)}
    if left:
        rest = [p for p in primes if p not in chosen and any(covers(p, m) for m in left)]
        best = None
        for k in range(1, len(rest) + 1):
            for combo in itertools.combinations(rest, k):
                if all(any(covers(p, m) for p in combo) for m in left):
                    lits = sum(n - bin(p[1]).count("1") for p in combo)
                    if best is None or lits < best[0]:
                        best = (lits, combo)
            if best is not None:
                break
        chosen += list(best[1])
    return sorted(chosen, key=lambda c: (-bin(c[1]).count("1"), -c[0]))


def cube_literals(c: Cube, names: Sequence[str]) -> List[Tuple[str, int]]:
    n = len(names)
    out = []
    for j, v in enumerate(names):
        bit = 1 << (n - 1 - j)
        if not c[1] & bit:
            out.append((v, 1 if c[0] & bit else 0))
    return out


def _joiner(names: Sequence[str]) -> str:
    return "." if any(len(v) > 1 for v in names) else ""


def sop_text(cover: Sequence[Cube], names: Sequence[str]) -> str:
    if not cover:
        return "0"
    j = _joiner(names)
    terms = []
    for c in cover:
        lits = cube_literals(c, names)
        terms.append(j.join(v + ("" if b else "'") for v, b in lits) if lits else "1")
    return " + ".join(terms)


def pos_text(cover0: Sequence[Cube], names: Sequence[str]) -> str:
    """Product of sums from a minimal cover of the zeros."""
    if not cover0:
        return "1"
    parts = []
    for c in cover0:
        lits = cube_literals(c, names)
        if not lits:
            return "0"
        s = " + ".join(v + ("'" if b else "") for v, b in lits)
        parts.append(f"({s})" if len(lits) > 1 else s)
    return ".".join(parts) if len(parts) > 1 else parts[0]


def sop_tex(cover: Sequence[Cube], names: Sequence[str]) -> str:
    if not cover:
        return "0"
    terms = []
    for c in cover:
        lits = cube_literals(c, names)
        terms.append(r" \cdot ".join(var_tex(v) if b else r"\overline{" + var_tex(v) + "}" for v, b in lits)
                     if lits else "1")
    return " + ".join(terms)


def pos_tex(cover0: Sequence[Cube], names: Sequence[str]) -> str:
    if not cover0:
        return "1"
    parts = []
    for c in cover0:
        lits = cube_literals(c, names)
        if not lits:
            return "0"
        s = " + ".join(r"\overline{" + var_tex(v) + "}" if b else var_tex(v) for v, b in lits)
        parts.append(rf"\left({s}\right)" if len(lits) > 1 else s)
    return r" \cdot ".join(parts)


class Function:
    """A Boolean function of named variables, from an expression or from its minterms."""

    def __init__(self, name: str, names: Sequence[str], ones: Sequence[int], dont: Sequence[int] = (),
                 node: Optional[Node] = None) -> None:
        self.name, self.names = name, list(names)
        self.ones, self.dont = sorted(set(ones)), sorted(set(dont) - set(ones))
        self.node = node
        n = len(self.names)
        self.zeros = [m for m in range(2 ** n) if m not in self.ones and m not in self.dont]

    def value(self, m: int) -> Union[int, str]:
        return 1 if m in self.ones else ("X" if m in self.dont else 0)

    def sop(self) -> List[Cube]:
        return minimal_cover(self.ones, self.dont, len(self.names))

    def pos_cover(self) -> List[Cube]:
        return minimal_cover(self.zeros, self.dont, len(self.names))

    def facts(self) -> Dict[str, object]:
        names = self.names
        cov, cov0 = self.sop(), self.pos_cover()
        return {
            "variables": names,
            "minterms": self.ones,
            "maxterms": self.zeros,
            "dont_cares": self.dont,
            "canonical_sop": f"sum m({', '.join(map(str, self.ones))})" + (
                f" + d({', '.join(map(str, self.dont))})" if self.dont else ""),
            "canonical_pos": f"product M({', '.join(map(str, self.zeros))})",
            "minimal_sop": sop_text(cov, names),
            "minimal_pos": pos_text(cov0, names),
            "terms": len(cov),
            "literals": sum(len(cube_literals(c, names)) for c in cov),
        }


def function_from_spec(name: str, expression: Optional[str], minterms: Optional[Sequence[int]],
                       dont_cares: Optional[Sequence[int]], names: Optional[Sequence[str]]) -> Function:
    """Build a function from an expression, or from minterms over the given variables."""
    if expression is not None:
        node = parse(expression, names or ())
        found = variables_of(node)
        if names:
            missing = [v for v in found if v not in names]
            if missing:
                raise LogicError(f"{', '.join(missing)} in {expression!r} is not among the variables")
            order = list(names)
        else:
            order = sorted(found, key=lambda v: (v.lower(), v))
        if not order:
            order = ["A"]
        ones = [k for k, env in enumerate(rows(order)) if evaluate(node, env)]
        dont = list(dont_cares or [])
        return Function(name, order, [m for m in ones if m not in dont], dont, node)
    if not names:
        raise LogicError("give the variables with the minterms")
    n = len(names)
    for m in list(minterms or []) + list(dont_cares or []):
        if not 0 <= m < 2 ** n:
            raise LogicError(f"minterm {m} is out of range for {n} variables (0 to {2 ** n - 1})")
    if set(minterms or []) & set(dont_cares or []):
        raise LogicError("a minterm cannot also be a don't care")
    return Function(name, names, minterms or [], dont_cares or [])
