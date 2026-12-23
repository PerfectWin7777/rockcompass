"""Write docs/assets/pipeline.svg, the diagram of how RockCompass makes a figure.

Usage: python scripts/build_pipeline_diagram.py docs/assets/pipeline.svg
"""
from xml.sax.saxutils import escape

W, H = 1000, 520
BW, BH = 208, 150
X = [24, 272, 520, 768]
Y1, Y2 = 70, 320
FONT = "Helvetica, Arial, sans-serif"
MONO = "Menlo, Consolas, monospace"

boxes = [
    (X[0], Y1, "#1e8bff", "1", "A request", [
        ("i", "\u201cA 6 m beam on a pin and"),
        ("i", "a roller, 20 kN at 2 m,"),
        ("i", "10 kN/m all along.\u201d"),
        ("s", ""),
        ("s", "You, or an AI assistant"),
        ("s", "(MCP server or skill)"),
    ]),
    (X[1], Y1, "#7c4dff", "2", "JSON specification", [
        ("m", '{"length": 6,'),
        ("m", ' "supports": [...],'),
        ("m", ' "point_loads": [...],'),
        ("m", ' "distributed_loads": [...]}'),
        ("s", ""),
        ("s", "What the figure says"),
    ]),
    (X[2], Y1, "#e65100", "3", "Validation", [
        ("t", "Pydantic model of the tool"),
        ("t", "Every problem listed at once"),
        ("t", "Closest name for a typo"),
        ("s", ""),
        ("s", "Nothing incoherent"),
        ("s", "reaches an engine"),
    ]),
    (X[3], Y1, "#2e7d32", "4", "Computation", [
        ("t", "Python, NumPy, SymPy"),
        ("t", "Exact coordinates,"),
        ("t", "physics, chemistry,"),
        ("t", "classifications"),
        ("s", ""),
        ("s", "Nothing is guessed"),
    ]),
    (X[0], Y2, "#00838f", "5", "Translator", [
        ("t", "One scene per figure,"),
        ("t", "written as TikZ for LaTeX"),
        ("t", "and as Typst for Typst"),
        ("s", ""),
        ("s", "The TikZ is plain code you"),
        ("s", "can paste into a document"),
    ]),
    (X[1], Y2, "#5d4037", "6", "LaTeX or Typst", [
        ("t", "LaTeX: pdflatex, lualatex"),
        ("t", "or Tectonic (the default)"),
        ("t", "Typst: built in, no TeX,"),
        ("t", "about 0.1 s a figure"),
        ("s", ""),
        ("s", "No shell access"),
    ]),
    (X[2], Y2, "#c2185b", "7", "Figure files", [
        ("t", "PDF cropped to the drawing"),
        ("t", "PNG, JPG, WebP, SVG"),
        ("t", ".tex, .tikz and .typ sources"),
        ("s", ""),
        ("s", "Compiled once, then cached"),
    ]),
    (X[3], Y2, "#2e7d32", "8", "Facts", [
        ("t", "Reactions, moments, zeros,"),
        ("t", "extrema, areas, molar"),
        ("t", "masses, rock names..."),
        ("s", ""),
        ("s", "Returned as JSON with"),
        ("s", "every figure"),
    ]),
]

out = []
add = out.append
add(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="{FONT}">')
add('<defs><marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
    '<path d="M0,0 L10,5 L0,10 z" fill="#546e7a"/></marker></defs>')
add(f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="18" fill="#ffffff" stroke="#d0d7de"/>')
add(f'<text x="{W/2}" y="40" text-anchor="middle" font-size="21" font-weight="700" fill="#1f2328">How RockCompass makes a figure</text>')

for x, y, color, num, title, lines in boxes:
    add(f'<rect x="{x}" y="{y}" width="{BW}" height="{BH}" rx="12" fill="#f6f8fa" stroke="{color}" stroke-width="2"/>')
    add(f'<rect x="{x}" y="{y}" width="{BW}" height="34" rx="12" fill="{color}"/>')
    add(f'<rect x="{x}" y="{y+22}" width="{BW}" height="12" fill="{color}"/>')
    add(f'<circle cx="{x+20}" cy="{y+17}" r="11" fill="#ffffff"/>')
    add(f'<text x="{x+20}" y="{y+22}" text-anchor="middle" font-size="13" font-weight="700" fill="{color}">{num}</text>')
    add(f'<text x="{x+38}" y="{y+23}" font-size="15" font-weight="700" fill="#ffffff">{escape(title)}</text>')
    ty = y + 54
    for kind, text in lines:
        if not text:
            ty += 6
            continue
        if kind == "m":
            add(f'<text x="{x+12}" y="{ty}" font-size="11.5" font-family="{MONO}" fill="#24292f">{escape(text)}</text>')
        elif kind == "i":
            add(f'<text x="{x+12}" y="{ty}" font-size="12.5" font-style="italic" fill="#24292f">{escape(text)}</text>')
        elif kind == "s":
            add(f'<text x="{x+12}" y="{ty}" font-size="12" fill="#57606a">{escape(text)}</text>')
        else:
            add(f'<text x="{x+12}" y="{ty}" font-size="12.5" fill="#24292f">{escape(text)}</text>')
        ty += 16

def arrow(d):
    add(f'<path d="{d}" fill="none" stroke="#546e7a" stroke-width="2" marker-end="url(#arrow)"/>')

for i in range(3):
    arrow(f"M{X[i]+BW+4},{Y1+BH/2} L{X[i+1]-4},{Y1+BH/2}")
for i in range(2):
    arrow(f"M{X[i]+BW+4},{Y2+BH/2} L{X[i+1]-4},{Y2+BH/2}")
mid = (Y1 + BH + Y2) / 2
# computation -> translator
arrow(f"M{X[3]+BW*0.3},{Y1+BH+4} L{X[3]+BW*0.3},{mid} L{X[0]+BW/2},{mid} L{X[0]+BW/2},{Y2-4}")
# computation -> facts
arrow(f"M{X[3]+BW*0.7},{Y1+BH+4} L{X[3]+BW*0.7},{Y2-4}")
add(f'<text x="{(X[1]+X[2]+BW)/2}" y="{mid-8}" text-anchor="middle" font-size="12" fill="#57606a">exact coordinates</text>')
add(f'<text x="{W/2}" y="{H-14}" text-anchor="middle" font-size="12" fill="#57606a">'
    'Steps 2 to 5 and 8 need no engine: validation, facts and the TikZ source work anywhere.</text>')
add("</svg>")

import sys
open(sys.argv[1], "w", encoding="utf-8").write("\n".join(out) + "\n")
