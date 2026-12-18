"""The LaTeX preamble shared by every figure.

Every tool emits only the body of the figure (a ``tikzpicture``, a
``circuitikz`` environment, a ``table``...). The body is wrapped in a
``standalone`` document whose page is cropped to the figure.
"""

from .escape import engine_safe

PREAMBLE = r"""\documentclass[preview, border=1mm]{standalone}
\usepackage[utf8]{inputenc}
\usepackage[T1]{fontenc}
\usepackage{lmodern}
\usepackage{amsmath}
\usepackage{amssymb}
\usepackage{tikz}
\usetikzlibrary{arrows.meta, positioning, calc, decorations.markings,
  decorations.pathmorphing, svg.path, shapes.geometric, quotes, patterns}
\makeatletter
\ifdefined\XeTeXversion
% With XeTeX (and Tectonic) the shading forms of pgf are drawn with
% "pdf:code", which ignores where the form starts. Some xdvipdfmx versions
% (the one in Tectonic) place that start away from the form origin, so the
% shading lands outside the form and nothing shows. "pdf:content" draws
% from the start of the form, whatever the version.
\def\rc@shadingcode{\def\pgfsys@invoke##1{\special{pdf:content ##1}}}
\let\rc@horishading\pgfsys@horishading
\def\pgfsys@horishading#1#2#3{\begingroup\rc@shadingcode\rc@horishading{#1}{#2}{#3}\endgroup}
\let\rc@vertshading\pgfsys@vertshading
\def\pgfsys@vertshading#1#2#3{\begingroup\rc@shadingcode\rc@vertshading{#1}{#2}{#3}\endgroup}
\let\rc@radialshading\pgfsys@radialshading
\def\pgfsys@radialshading#1#2#3{\begingroup\rc@shadingcode\rc@radialshading{#1}{#2}{#3}\endgroup}
\let\rc@functionalshading\pgfsys@functionalshading
\def\pgfsys@functionalshading#1#2#3#4{\begingroup\rc@shadingcode\rc@functionalshading{#1}{#2}{#3}{#4}\endgroup}
\fi
\makeatother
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
    """Wrap a figure body in a complete, compilable LaTeX document.

    Non-ASCII characters are written as LaTeX commands (see
    :func:`~rockcompass.render.escape.engine_safe`), so pdfLaTeX, LuaLaTeX,
    XeLaTeX and Tectonic draw the same figure.
    """
    return f"{preamble}\\begin{{document}}\n{engine_safe(body)}\n\\end{{document}}\n"
