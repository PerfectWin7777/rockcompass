"""Draw the figures of docs/customise and write its page and the section "Change anything" of the README.

``docs/customise/figures.json`` holds everything: for each figure, the tool, its
specification (``spec``, or ``example``: one that ships with the package) and what
somebody asks to change (``ask``), with the fields (``set``, dotted paths; ``null``
takes the field away) and the ``style`` that do it. ``student`` marks a figure left
for the students to complete, ``home`` one that the README shows.

    python scripts/build_customise.py            # images and text
    python scripts/build_customise.py --text     # text only
"""

import argparse
import copy
import io
import json
import sys
from multiprocessing import Pool
from pathlib import Path
from typing import Any, Dict, Iterator, List, Tuple

import rockcompass as rc

ROOT = Path(__file__).resolve().parent.parent
FOLDER = ROOT / "docs" / "customise"
README = ROOT / "README.md"
START, END = "<!-- change-anything: start -->", "<!-- change-anything: end -->"


def load() -> List[Dict[str, Any]]:
    return json.loads((FOLDER / "figures.json").read_text(encoding="utf-8"))


def figures() -> Iterator[Dict[str, Any]]:
    for subject in load():
        yield from subject["figures"]


def start(figure: Dict[str, Any]) -> Dict[str, Any]:
    """The specification before any change."""
    spec = figure.get("spec") or rc.examples(figure["tool"])[figure["example"]]
    return copy.deepcopy(spec)


def changed(figure: Dict[str, Any], variant: Dict[str, Any]) -> Dict[str, Any]:
    """The specification with what a variant asks for."""
    spec = start(figure)
    for path, value in variant.get("set", {}).items():
        *way, last = [int(p) if p.isdigit() else p for p in path.split(".")]
        place: Any = spec
        for step in way:
            place = place[step] if isinstance(step, int) else place.setdefault(step, {})
        if value is None:
            place.pop(last, None)
        else:
            place[last] = copy.deepcopy(value)
    if variant.get("style"):
        own = spec.get("style")
        spec["style"] = {**({"preset": own} if isinstance(own, str) else {}), **copy.deepcopy(variant["style"])}
    return spec


def pictures() -> Iterator[Tuple[str, str, Dict[str, Any]]]:
    """Every image of the page: its name, its tool and its specification."""
    for figure in figures():
        yield figure["id"], figure["tool"], start(figure)
        for n, variant in enumerate(figure["variants"], 1):
            yield f"{figure['id']}_{n}", figure["tool"], changed(figure, variant)


def write_json(value: Any, indent: int = 0, width: int = 100) -> str:
    """JSON with one line for each small object."""
    flat = json.dumps(value, ensure_ascii=False)
    if not isinstance(value, (dict, list)) or not value or len(flat) + indent <= width and indent:
        return flat
    pad = " " * (indent + 2)
    if isinstance(value, dict):
        items = [f"{pad}{json.dumps(k, ensure_ascii=False)}: {write_json(v, indent + 2, width - len(k) - 4)}" for k, v in value.items()]
    else:
        items = [pad + write_json(v, indent + 2, width) for v in value]
    ends = "{}" if isinstance(value, dict) else "[]"
    return ends[0] + "\n" + ",\n".join(items) + "\n" + " " * indent + ends[1]


def change_text(variant: Dict[str, Any]) -> str:
    """What was written to get the figure, in one paragraph of code."""
    fields = [f"`{path.replace('.', ' > ')}` taken away" if value is None else
              f"`{path.replace('.', ' > ')}`: `{json.dumps(value, ensure_ascii=False)}`" for path, value in variant.get("set", {}).items()]
    lines = []
    if fields:
        lines.append("Fields: " + ", ".join(fields) + ".")
    if variant.get("style"):
        lines.append("Style: `" + json.dumps(variant["style"], ensure_ascii=False) + "`")
    return "\n\n".join(lines)


def full(tool: str, spec: Dict[str, Any]) -> str:
    return (f"<details>\n<summary>Full JSON</summary>\n\n<!-- tool: {tool} -->\n```json\n{write_json(spec)}\n```\n\n</details>")


def page() -> str:
    out = ["# Change anything", "",
           "Every figure below starts from a plain request, then changes the way a teacher would ask for it: a colour, a name,",
           "a direction, less text, or a blank left for the students. Under each image, what was written to get it, and the",
           "whole JSON to copy.", "",
           "- The look of a figure is its `style`: the names of its elements, and how they look. `rockcompass elements TOOL",
           "  SPEC.json` lists the names of a figure; [the README](../../README.md#style-the-look-of-every-element) gives every setting.",
           "- What changes the exercise itself, such as the way a force points, is a field of the tool, and the figure is",
           "  computed again.", ""]
    for subject in load():
        links = ", ".join(f"[{f['title']}](#{anchor(f['title'])})" for f in subject["figures"])
        out.append(f"- **{subject['subject']}:** {links}")
    for subject in load():
        out += ["", f"## {subject['subject']}"]
        for figure in subject["figures"]:
            name, tool = figure["id"], figure["tool"]
            out += ["", f"### {figure['title']}", "",
                    f"Tool: [`{tool}`](../../README.md#{anchor(heading(tool))}).", "",
                    image(name, figure["title"]), "", full(tool, start(figure))]
            for n, variant in enumerate(figure["variants"], 1):
                left = "**For the students.** " if variant.get("student") else ""
                out += ["", f"{left}*\"{variant['ask']}\"*", "", image(f"{name}_{n}", variant["ask"]), "",
                        change_text(variant), "", full(tool, changed(figure, variant))]
    return "\n".join(out) + "\n"


def image(name: str, alt: str) -> str:
    text = alt.replace('"', "&quot;")
    return f'<p align="center"><img src="images/{name}.png" alt="{text}" width="560"></p>'


def heading(tool: str) -> str:
    return next(line[4:] for line in README.read_text(encoding="utf-8").splitlines() if line.startswith(f"### `{tool}`"))


def anchor(title: str) -> str:
    return "".join(c for c in title.lower() if c.isalnum() or c in "-_ ").replace(" ", "-")


def section() -> str:
    """The part of the README between its two marks."""
    count = sum(1 + len(f["variants"]) for f in figures())
    out = [START, "## Change anything", "",
           "Ask for what you want to see: each element of each figure has a name, and takes a colour, a size, another text,",
           "or goes away. On the left the figure as it comes, on the right after the request."]
    for figure in figures():
        for n, variant in enumerate(figure["variants"], 1):
            if not variant.get("home"):
                continue
            name = figure["id"]
            out += ["", f"**\"{variant['ask']}\"**", "", '<p align="center">',
                    f'  <img src="docs/customise/images/{name}.png" alt="{figure["title"]}, as it comes" width="48%">',
                    f'  <img src="docs/customise/images/{name}_{n}.png" alt="{variant["ask"]}" width="48%">', "</p>", "",
                    change_text(variant)]
    out += ["", f"**[See the {count} figures of this kind, by subject](docs/customise/README.md)**, each with its JSON to copy:",
            "forces the other way, figures without any text, blanks for the students, black and white for the photocopier.",
            "All the settings are in [Style](#style-the-look-of-every-element).", END]
    return "\n".join(out)


def readme() -> str:
    text = README.read_text(encoding="utf-8")
    return text[:text.index(START)] + section() + text[text.index(END) + len(END):]


def draw(item: Tuple[str, str, Dict[str, Any]]) -> None:
    from PIL import Image

    name, tool, spec = item
    picture = Image.open(io.BytesIO(rc.draw(tool, spec).png(dpi=170, padding=10))).convert("RGB")
    if picture.width > 1100:
        picture = picture.resize((1100, round(picture.height * 1100 / picture.width)), Image.LANCZOS)
    picture.quantize(96, dither=Image.Dither.NONE).save(FOLDER / "images" / f"{name}.png", optimize=True)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--text", action="store_true", help="write the page and the section only")
    parser.add_argument("--only", nargs="*", help="draw the images whose name starts with one of these")
    args = parser.parse_args()
    if not args.text:
        (FOLDER / "images").mkdir(exist_ok=True)
        items = [p for p in pictures() if not args.only or p[0].startswith(tuple(args.only))]
        with Pool(4) as pool:
            pool.map(draw, items)
        known = {name for name, _, _ in pictures()}
        for old in (FOLDER / "images").glob("*.png"):
            if old.stem not in known:
                old.unlink()
    (FOLDER / "README.md").write_text(page(), encoding="utf-8")
    README.write_text(readme(), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
