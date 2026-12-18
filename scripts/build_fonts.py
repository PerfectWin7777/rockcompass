"""Build the fonts bundled with the Typst engine from Latin Modern.

LaTeX draws RockCompass figures with Latin Modern (``lmodern``), which picks a
different optical design for each size: 8 pt text uses ``lmss8``, not a scaled
``lmss10``. Typst knows a font only by its family name, and every Latin Modern
design size carries the same name, so it cannot choose between them. This
script renames each design to its own family (``RC Sans 8``, ``RC Roman 12``...)
so that the Typst writer can ask for the design LaTeX would use.

The GUST Font License asks that modified fonts carry another name, which is
exactly what is done here; the glyphs are untouched.

Usage: python scripts/build_fonts.py [path to Latin Modern's opentype folder]
"""

import shutil
import sys
from pathlib import Path

from fontTools.ttLib import TTFont

SOURCE = Path("/usr/share/texmf/fonts/opentype/public/lm")
TARGET = Path(__file__).resolve().parents[1] / "src" / "rockcompass" / "typst_assets" / "fonts"

# (source file, family, style name, weight class, italic)
FONTS = []
for size in (5, 6, 7, 8, 9, 10, 12, 17):
    FONTS.append((f"lmroman{size}-regular", f"RC Roman {size}", "Regular", 400, False))
for size in (7, 8, 9, 10, 12):
    FONTS.append((f"lmroman{size}-italic", f"RC Roman {size}", "Italic", 400, True))
for size in (5, 6, 7, 8, 9, 10, 12):
    FONTS.append((f"lmroman{size}-bold", f"RC Roman {size}", "Bold", 700, False))
FONTS.append(("lmroman10-bolditalic", "RC Roman 10", "Bold Italic", 700, True))
FONTS.append(("lmromancaps10-regular", "RC Roman Caps 10", "Regular", 400, False))
for size in (8, 9, 10, 12, 17):
    FONTS.append((f"lmsans{size}-regular", f"RC Sans {size}", "Regular", 400, False))
    FONTS.append((f"lmsans{size}-oblique", f"RC Sans {size}", "Italic", 400, True))
FONTS.append(("lmsans10-bold", "RC Sans 10", "Bold", 700, False))
FONTS.append(("lmsans10-boldoblique", "RC Sans 10", "Bold Italic", 700, True))
for size in (8, 9, 10, 12):
    FONTS.append((f"lmmono{size}-regular", f"RC Mono {size}", "Regular", 400, False))
FONTS.append(("lmmono10-italic", "RC Mono 10", "Italic", 400, True))
FONTS.append(("lmmonolt10-bold", "RC Mono 10", "Bold", 700, False))


def rename(source: Path, target: Path, family: str, style: str, weight: int, italic: bool) -> None:
    font = TTFont(source)
    full = f"{family} {style}" if style != "Regular" else family
    postscript = full.replace(" ", "")
    names = font["name"]
    for record in list(names.names):
        if record.nameID in (16, 17, 21, 22):
            names.removeNames(nameID=record.nameID)
    legacy_style = style if style in ("Regular", "Italic", "Bold", "Bold Italic") else "Regular"
    for name_id, value in ((1, family), (2, legacy_style), (3, f"RockCompass: {postscript}"),
                           (4, full), (6, postscript)):
        names.setName(value, name_id, 3, 1, 0x409)
        names.setName(value, name_id, 1, 0, 0)
    font["OS/2"].usWeightClass = weight
    selection = font["OS/2"].fsSelection & ~0b1100001
    selection |= (0b1 if italic else 0) | (0b100000 if weight >= 700 else 0)
    if not italic and weight < 700:
        selection |= 0b1000000
    font["OS/2"].fsSelection = selection
    font["head"].macStyle = (1 if weight >= 700 else 0) | (2 if italic else 0)
    if "CFF " in font:
        cff = font["CFF "].cff
        cff.fontNames = [postscript]
        top = cff.topDictIndex[0]
        top.FamilyName, top.FullName = family, full
    font.save(target)


def main() -> None:
    source = Path(sys.argv[1]) if len(sys.argv) > 1 else SOURCE
    for old in TARGET.glob("*.otf"):
        old.unlink()
    for name, family, style, weight, italic in FONTS:
        out = TARGET / (family.lower().replace(" ", "") + "-" + style.lower().replace(" ", "") + ".otf")
        rename(source / f"{name}.otf", out, family, style, weight, italic)
    print(f"{len(FONTS)} fonts written to {TARGET}")


if __name__ == "__main__":
    main()
