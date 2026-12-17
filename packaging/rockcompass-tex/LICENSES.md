# Licences of rockcompass-tex

This package redistributes, unchanged, files made by other people. Nothing in
it was modified.

## Tectonic (`bin/`)

The Tectonic program, from the official release of the Tectonic project
(https://github.com/tectonic-typesetting/tectonic), is distributed under the
MIT licence, whose text is in `TECTONIC-LICENSE.txt`. Tectonic includes code
from the XeTeX and TeX Live projects under their own free licences, listed in
its source repository.

## LaTeX files (`cache/`)

The `cache/` folder holds the LaTeX packages and fonts that RockCompass uses
(TikZ/PGF, pgfplots, circuitikz, chemfig, mhchem, tkz-tab, tkz-euclide,
tkz-graph, tikz-3dplot, standalone, AMS packages, Latin Modern and Computer
Modern fonts, and the files they load), exactly as Tectonic downloads them
from its default bundle, which is built from TeX Live
(https://tug.org/texlive/).

Each file keeps the licence written in it. They are free licences that allow
unchanged redistribution: mostly the LaTeX Project Public License
(https://www.latex-project.org/lppl/), and also the GNU General Public
License, the SIL Open Font License, the GUST Font License and public domain
dedications. The full list of TeX Live licences is at
https://tug.org/texlive/copying.html. The source of every file is the file
itself, or the CTAN package of the same name (https://ctan.org).

## The rest

The `rockcompass_tex` Python module is part of RockCompass and is under the
MIT licence (https://github.com/PerfectWin7777/rockcompass/blob/main/LICENSE).
