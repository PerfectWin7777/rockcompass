"""The LaTeX preamble shared by every figure.

Every tool emits only the body of the figure (a ``tikzpicture``, a
``circuitikz`` environment, a ``table``...). The body is wrapped in a
``standalone`` document whose page is cropped to the figure.
"""

PREAMBLE = r"""\documentclass[preview, border=1mm]{standalone}
\usepackage[utf8]{inputenc}
\usepackage[T1]{fontenc}
\usepackage{lmodern}
\usepackage{amsmath}
\usepackage{amssymb}
\usepackage{tikz}
\usetikzlibrary{arrows.meta, positioning, calc, decorations.markings,
  decorations.pathmorphing, svg.path, shapes.geometric, quotes, patterns}
\usepackage{pgfplots}
\pgfplotsset{compat=1.17}
\usepackage[europeanresistors, cuteinductors]{circuitikz}
\usepackage{chemfig}
\usepackage[version=4]{mhchem}
\usepackage{tkz-base}
\usepackage{tkz-tab}
\usepackage{tkz-euclide}
\usepackage{tkz-graph}
\usepackage{tikz-3dplot}
\usepackage{array}
\usepackage{tabularx}
\usepackage{booktabs}
\usepackage{colortbl}
\usepackage{caption}
\usepackage{float}
"""


def build_document(body: str, preamble: str = PREAMBLE) -> str:
    """Wrap a figure body in a complete, compilable LaTeX document."""
    return f"{preamble}\\begin{{document}}\n{body}\n\\end{{document}}\n"
