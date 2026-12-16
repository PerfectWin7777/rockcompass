"""Generate the RockCompass logo, icon, favicons and social preview.

The artwork is plain SVG built in code: text is converted to outlines, so the
files need no font to display. PNG copies are rendered with CairoSVG.

    pip install fonttools cairosvg pillow
    python scripts/brand/make_brand.py --font /path/to/InterDisplay-BlackItalic.otf \
        --font-medium /path/to/InterDisplay-Medium.otf

Fonts: Inter Display (SIL Open Font License), https://rsms.me/inter/.
Outputs go to docs/assets/.
"""

import argparse
import io
import math
from pathlib import Path

import cairosvg
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from PIL import Image


BLACK_IT = "/usr/share/fonts/opentype/inter/InterDisplay-BlackItalic.otf"
MEDIUM = "/usr/share/fonts/opentype/inter/InterDisplay-Medium.otf"
_fonts = {}

def font(path):
    if path not in _fonts:
        _fonts[path] = TTFont(path)
    return _fonts[path]

def text_path(text, path, size, tracking=0.0):
    """SVG path d of text at origin (baseline y=0), and its advance width."""
    f = font(path); gs = f.getGlyphSet(); cmap = f.getBestCmap(); upm = f["head"].unitsPerEm
    s = size / upm; x = 0.0; pen = SVGPathPen(gs)
    for ch in text:
        name = cmap[ord(ch)]
        tp = TransformPen(pen, (s, 0, 0, -s, x, 0))
        gs[name].draw(tp)
        x += gs[name].width * s + tracking
    return pen.getCommands(), x - tracking

def text_el(text, path, size, cx, baseline, fill, tracking=0.0, anchor="middle", extra=""):
    d, w = text_path(text, path, size, tracking)
    x = cx - w / 2 if anchor == "middle" else (cx - w if anchor == "end" else cx)
    return f'<path transform="translate({x:.2f},{baseline:.2f})" d="{d}" fill="{fill}" {extra}/>', w

DEFS = """
<defs>
  <linearGradient id="silver" x1="0" y1="0" x2="0.35" y2="1">
    <stop offset="0" stop-color="#ffffff"/><stop offset="0.35" stop-color="#d9dee6"/>
    <stop offset="0.55" stop-color="#9aa4b2"/><stop offset="0.8" stop-color="#e9edf2"/>
    <stop offset="1" stop-color="#8b95a3"/>
  </linearGradient>
  <linearGradient id="blue" x1="0" y1="0" x2="0.3" y2="1">
    <stop offset="0" stop-color="#5cc2ff"/><stop offset="0.5" stop-color="#1e8bff"/><stop offset="1" stop-color="#0a5fe0"/>
  </linearGradient>
  <linearGradient id="cyan" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="#22e1d6"/><stop offset="1" stop-color="#1e8bff"/>
  </linearGradient>
  <radialGradient id="bg" cx="0.5" cy="0.42" r="0.75">
    <stop offset="0" stop-color="#132238"/><stop offset="0.6" stop-color="#0a1322"/><stop offset="1" stop-color="#04070d"/>
  </radialGradient>
  <linearGradient id="tile" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#16243a"/><stop offset="1" stop-color="#0a1220"/>
  </linearGradient>
  <radialGradient id="spark"><stop offset="0" stop-color="#ffffff"/><stop offset="0.25" stop-color="#9fe0ff"/>
    <stop offset="1" stop-color="#1e8bff" stop-opacity="0"/></radialGradient>
</defs>"""

def glow(shape_attrs, color, widths=(26, 16, 9), opacity=(0.06, 0.10, 0.16), cap="round"):
    """A soft halo made of wide, faint strokes (renders the same everywhere, unlike SVG filters)."""
    out = []
    for w, o in zip(widths, opacity):
        out.append(f'<path {shape_attrs} fill="none" stroke="{color}" stroke-width="{w}" stroke-opacity="{o}" stroke-linecap="{cap}"/>')
    return "".join(out)

def arc_d(cx, cy, r, a0, a1):
    """Arc from angle a0 to a1 (degrees, counter-clockwise in math sense, y up)."""
    p0 = (cx + r * math.cos(math.radians(a0)), cy - r * math.sin(math.radians(a0)))
    p1 = (cx + r * math.cos(math.radians(a1)), cy - r * math.sin(math.radians(a1)))
    large = 1 if (a1 - a0) % 360 > 180 else 0
    return f"M{p0[0]:.2f},{p0[1]:.2f} A{r},{r} 0 {large} 0 {p1[0]:.2f},{p1[1]:.2f}", p1

def leg(x0, y0, x1, y1, w0, w1, fill):
    """A tapered compass leg from hinge (x0,y0) to tip (x1,y1)."""
    dx, dy = x1 - x0, y1 - y0; L = math.hypot(dx, dy); nx, ny = -dy / L, dx / L
    pts = [(x0 + nx * w0, y0 + ny * w0), (x1 + nx * w1, y1 + ny * w1), (x1, y1 + 0.0),
           (x1 - nx * w1, y1 - ny * w1), (x0 - nx * w0, y0 - ny * w0)]
    return '<path d="M' + " L".join(f"{x:.2f},{y:.2f}" for x, y in pts) + f' Z" fill="{fill}"/>'


# ---------------------------------------------------------------- the mark (a 200 x 200 box)
def mark():
    """The RC monogram: a silver R and a graduated blue C with a needle at its centre."""
    g = []
    r_el, _ = text_el("R", BLACK_IT, 150, 0, 0, "url(#silver)", anchor="start")
    g.append(f'<g transform="translate(-6,160)">{r_el}</g>')
    cx, cy, r = 146, 106, 48
    d, _ = arc_d(cx, cy, r, 45, 315)
    g.append(glow(f'd="{d}"', "#1e8bff", cap="butt"))
    g.append(f'<path d="{d}" fill="none" stroke="url(#blue)" stroke-width="17" stroke-linecap="butt"/>')
    for k in range(0, 271, 15):
        a = math.radians(45 + k)
        r1, r2 = r - 12, r - (21 if k % 45 == 0 else 17)
        g.append(
            f'<line x1="{cx + r1 * math.cos(a):.2f}" y1="{cy - r1 * math.sin(a):.2f}" '
            f'x2="{cx + r2 * math.cos(a):.2f}" y2="{cy - r2 * math.sin(a):.2f}" '
            f'stroke="#8fd0ff" stroke-width="1.8" stroke-opacity="0.85"/>'
        )
    tip = r + 16
    g.append(
        f'<line x1="{cx}" y1="{cy}" x2="{cx + tip * math.cos(math.radians(45)):.2f}" '
        f'y2="{cy - tip * math.sin(math.radians(45)):.2f}" stroke="#bfe6ff" stroke-width="2"/>'
    )
    g.append(f'<circle cx="{cx}" cy="{cy}" r="5" fill="#ffffff"/><circle cx="{cx}" cy="{cy}" r="14" fill="url(#spark)"/>')
    return "".join(g)


def svg(width, height, content):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
            f'width="{width}" height="{height}">{DEFS}{content}</svg>')


def icon(tile=True):
    """The app icon: the mark on a rounded night-blue tile (or alone)."""
    if not tile:
        return svg(512, 512, f'<g transform="translate(76,76) scale(1.8)">{mark()}</g>')
    return svg(512, 512,
               '<rect x="24" y="24" width="464" height="464" rx="104" fill="url(#tile)" stroke="#2a3a55" stroke-width="3"/>'
               f'<g transform="translate(76,76) scale(1.8)">{mark()}</g>')


def wordmark(x_center, baseline, size):
    rock, wr = text_el("Rock", BLACK_IT, size, 0, 0, "url(#silver)", tracking=-size / 75, anchor="start")
    comp, wc = text_el("Compass", BLACK_IT, size, 0, 0, "url(#blue)", tracking=-size / 75, anchor="start")
    gap = size / 25
    x0 = x_center - (wr + gap + wc) / 2
    return (f'<g transform="translate({x0:.2f},{baseline})">{rock}</g>'
            f'<g transform="translate({x0 + wr + gap:.2f},{baseline})">{comp}</g>')


def tagline(x_center, baseline, size, text="TEXT TO SCIENTIFIC FIGURES"):
    tag, wt = text_el(text, MEDIUM, size, x_center, baseline, "#a9b3c1", tracking=size / 4.3)
    y = baseline - size * 0.37
    gap, length = size * 0.8, size * 2.9
    return (f'<line x1="{x_center - wt / 2 - gap - length:.0f}" y1="{y:.1f}" x2="{x_center - wt / 2 - gap:.0f}" y2="{y:.1f}" '
            f'stroke="#1e8bff" stroke-width="{size / 12:.1f}"/>'
            f'<line x1="{x_center + wt / 2 + gap:.0f}" y1="{y:.1f}" x2="{x_center + wt / 2 + gap + length:.0f}" y2="{y:.1f}" '
            f'stroke="#1e8bff" stroke-width="{size / 12:.1f}"/>{tag}')


def banner():
    """The README banner, 1600 x 600, like the RockTranslate logo."""
    w, h = 1600, 600
    return svg(w, h, f'<rect width="{w}" height="{h}" fill="url(#bg)"/>'
                     f'<g transform="translate({w / 2 - 150},4) scale(1.5)">{mark()}</g>'
                     f'{wordmark(w / 2, 455, 150)}{tagline(w / 2, 540, 30)}')


def social_preview():
    """GitHub social preview, 1280 x 640."""
    w, h = 1280, 640
    return svg(w, h, f'<rect width="{w}" height="{h}" fill="url(#bg)"/>'
                     f'<g transform="translate({w / 2 - 135},40) scale(1.35)">{mark()}</g>'
                     f'{wordmark(w / 2, 450, 130)}{tagline(w / 2, 530, 26)}'
                     + text_el("pip install rockcompass", MEDIUM, 24, w / 2, 600, "#5cc2ff", tracking=1)[0])


def png(svg_text, path, width=None):
    cairosvg.svg2png(bytestring=svg_text.encode(), write_to=str(path), output_width=width)


def main():
    global BLACK_IT, MEDIUM
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--font", default=BLACK_IT, help="Inter Display Black Italic (wordmark and monogram).")
    parser.add_argument("--font-medium", default=MEDIUM, help="Inter Display Medium (tagline).")
    parser.add_argument("--out", default=str(Path(__file__).resolve().parents[2] / "docs" / "assets"))
    args = parser.parse_args()
    BLACK_IT, MEDIUM = args.font, args.font_medium
    out = Path(args.out)
    (out / "web").mkdir(parents=True, exist_ok=True)

    files = {
        "rockcompass_logo.svg": banner(),
        "rockcompass_icon.svg": icon(),
        "rockcompass_mark.svg": icon(tile=False),
        "social_preview.svg": social_preview(),
    }
    for name, text in files.items():
        (out / name).write_text(text, encoding="utf-8")
    png(files["rockcompass_logo.svg"], out / "rockcompass_logo.png")
    png(files["rockcompass_icon.svg"], out / "rockcompass_icon.png", 1024)
    png(files["social_preview.svg"], out / "social_preview.png")
    for size in (32, 96, 180, 192, 512):
        png(files["rockcompass_icon.svg"], out / "web" / f"icon_{size}.png", size)
    big = Image.open(io.BytesIO(cairosvg.svg2png(bytestring=files["rockcompass_icon.svg"].encode(), output_width=256)))
    big.save(out / "web" / "favicon.ico", sizes=[(16, 16), (32, 32), (48, 48), (64, 64)])
    print(f"wrote the brand assets to {out}")


if __name__ == "__main__":
    main()
