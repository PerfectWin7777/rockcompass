"""Check tools moved to scenes: LaTeX unchanged, Typst close to LaTeX.

For every example of the chosen tools:

* the LaTeX figure drawn by this checkout is compared, pixel for pixel, with
  the one drawn by a reference version of RockCompass (a git revision,
  checked out in a temporary worktree): a tool moved to a scene must draw
  exactly what it drew before;
* the Typst figure is compared with the LaTeX one (blurred difference, as in
  ``engine_bench.py``, both cropped to their ink and aligned at the best
  offset of a few pixels), and both are written side by side for a look.

    python scripts/scene_bench.py --reference 981fa58 --tools stereonet ternary --jobs 8

Prints a summary, writes ``results.json`` and the side-by-side pictures in the
output folder, and exits with 1 when a LaTeX figure changed or a Typst figure
differs by more than ``--limit`` percent.
"""
import argparse
import json
import os
import subprocess
import sys
import tempfile
import time
from multiprocessing import Pool
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "scripts"))

from svg_bench import score  # noqa: E402

DPI = 150

_REFERENCE_SCRIPT = r"""
import sys, rockcompass as rc
tool, name, out = sys.argv[1:4]
open(out, "wb").write(rc.draw(tool, rc.examples(tool)[name], engine="pdflatex").pdf())
"""



#: Examples that a tool draws with LaTeX on purpose (a molecule given as chemfig code).
LATEX_ONLY = {("chemistry", "chemfig_passthrough")}

def render(pdf, size=None):
    import pypdfium2
    from PIL import Image

    image = pypdfium2.PdfDocument(pdf)[0].render(scale=DPI / 72, fill_color=(255, 255, 255, 255)).to_pil().convert("L")
    if size is not None and image.size != size:
        image = image.resize(size, Image.LANCZOS)
    return image


def placed_together(reference, drawn, reach=3, far=16):
    """The two renderings on sheets of the same size: the reference, and the drawing at offsets worth trying.

    Cropping puts the corners of the ink together, but the widest line of text
    is a few pixels longer in one engine and would shift the whole figure: the
    offset where the two pictures agree best is looked for first, up to ``far``
    pixels, then ``reach`` pixels around it.
    """
    import numpy as np
    from PIL import Image

    from rockcompass.render.raster import crop_to_content

    a = crop_to_content(reference.convert("RGB")).convert("L")
    b = crop_to_content(drawn.convert("RGB")).convert("L")
    margin = reach + far
    size = (max(a.width, b.width) + 2 * margin, max(a.height, b.height) + 2 * margin)

    def placed(image, dx=0, dy=0):
        sheet = Image.new("L", size, 255)
        sheet.paste(image, (margin + dx, margin + dy))
        return sheet

    base = placed(a)
    ink = [255.0 - np.asarray(sheet, dtype=float) for sheet in (base, placed(b))]
    match = np.fft.irfft2(np.fft.rfft2(ink[0]) * np.conj(np.fft.rfft2(ink[1])), ink[0].shape)
    steps = range(-far, far + 1)
    y, x = max(((dy, dx) for dy in steps for dx in steps), key=lambda p: match[p[0], p[1]])
    near = range(-reach, reach + 1)
    offsets = {(dx, dy) for dx in near for dy in near} | {(x + dx, y + dy) for dx in near for dy in near
                                                          if abs(x + dx) <= margin and abs(y + dy) <= margin}
    return base, [placed(b, dx, dy) for dx, dy in sorted(offsets)]


def aligned_score(reference, drawn):
    """The difference of two renderings at the offset where they agree best."""
    base, others = placed_together(reference, drawn)
    return min(score(base, other) for other in others)


def ink_score(reference, drawn, near=2):
    """The share of ink (percent) that one rendering has and the other lacks within ``near`` pixels.

    The blurred difference hardly sees a missing hairline or hatching: this
    counts dark pixels of either picture with nothing drawn close by in the
    other, at the offset where they agree best, and gives the larger of the two
    shares. A hairline is dark on one pixel or grey on two, depending on where
    it falls: grey counts as drawn, white does not.
    """
    import numpy as np
    from PIL import ImageFilter

    base, others = placed_together(reference, drawn)

    def grown(image):
        return np.asarray(image.filter(ImageFilter.MinFilter(2 * near + 1))) < 225

    ink_a, wide_a = np.asarray(base) < 160, grown(base)
    best = None
    for other in others:
        ink_b, wide_b = np.asarray(other) < 160, grown(other)
        missing = (ink_a & ~wide_b).sum() / max(1, ink_a.sum())
        extra = (ink_b & ~wide_a).sum() / max(1, ink_b.sum())
        value = 100.0 * max(missing, extra)
        best = value if best is None else min(best, value)
    return round(float(best), 2)


def side_by_side(images, path):
    from PIL import Image

    gap = 16
    width = sum(i.width for i in images) + gap * (len(images) - 1)
    height = max(i.height for i in images)
    sheet = Image.new("L", (width, height), 255)
    x = 0
    for image in images:
        sheet.paste(image, (x, 0))
        x += image.width + gap
    sheet.save(path)


def run(job):
    tool, name, reference_src, out = job
    import numpy as np

    import rockcompass as rc

    result = {"example": f"{tool}--{name}"}
    try:
        spec = rc.examples(tool)[name]
        start = time.perf_counter()
        latex_pdf = rc.draw(tool, spec, engine="pdflatex").pdf()
        result["latex_s"] = round(time.perf_counter() - start, 2)
        latex = render(latex_pdf)
        images = [latex]
        if reference_src:
            with tempfile.TemporaryDirectory() as folder:
                target = os.path.join(folder, "ref.pdf")
                env = dict(os.environ, PYTHONPATH=reference_src)
                subprocess.run([sys.executable, "-c", _REFERENCE_SCRIPT, tool, name, target],
                               check=True, env=env, cwd=folder, capture_output=True, timeout=300)
                ref = render(Path(target).read_bytes())
            same = ref.size == latex.size and bool((np.asarray(ref) == np.asarray(latex)).all())
            result["latex_unchanged"] = same
            if not same:
                result["latex_diff"] = score(ref, latex if latex.size == ref.size else render(latex_pdf, ref.size))
                images = [ref, latex]
        if rc.get_tool(tool).has_scene():
            start = time.perf_counter()
            figure = rc.draw(tool, spec, engine="typst")
            if not figure.uses_typst:
                if (tool, name) not in LATEX_ONLY:
                    raise RuntimeError("drawn with LaTeX: the Typst engine could not read this figure")
                result["latex_only"] = True
                side_by_side(images, out / f"{tool}--{name}.png")
                return result
            typst_pdf = figure.pdf()
            result["typst_s"] = round(time.perf_counter() - start, 2)
            drawn = render(typst_pdf)
            result["typst_size"] = [list(latex.size), list(drawn.size)]
            result["typst_diff"] = aligned_score(latex, drawn)
            result["typst_ink"] = ink_score(latex, drawn)
            images.append(drawn)
            from rockcompass.render import typst as typst_engine

            result["typst_warnings"] = typst_engine.warnings(figure.typ())
            unknown = set()
            from rockcompass.scene.typst import write_typst_document

            write_typst_document(figure.scene, unknown=unknown)
            result["unknown"] = sorted(unknown)
        side_by_side(images, out / f"{tool}--{name}.png")
    except Exception as exc:  # reported in the summary
        result["error"] = f"{type(exc).__name__}: {exc}"[:400]
    return result


def worktree(reference):
    folder = tempfile.mkdtemp(prefix="rockcompass-ref-")
    subprocess.run(["git", "-C", str(ROOT), "worktree", "add", "--detach", folder, reference],
                   check=True, capture_output=True)
    return folder


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--reference", help="git revision whose LaTeX figures must be reproduced exactly")
    parser.add_argument("--tools", nargs="*", help="tools to check (default: every tool drawn as a scene)")
    parser.add_argument("--out", default="scene-bench", help="output folder")
    parser.add_argument("--jobs", type=int, default=os.cpu_count() or 1)
    parser.add_argument("--limit", type=float, default=8.0, help="largest Typst difference allowed, in percent")
    parser.add_argument("--ink-limit", type=float, default=10.0,
                        help="largest share of ink only one engine draws, in percent")
    args = parser.parse_args(argv)

    import rockcompass as rc

    tools = args.tools or [t.name for t in rc.registry.all_tools() if t.has_scene()]
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    tree = worktree(args.reference) if args.reference else None
    try:
        reference_src = str(Path(tree) / "src") if tree else ""
        jobs = [(tool, name, reference_src, out) for tool in tools for name in rc.examples(tool)]
        with Pool(args.jobs) as pool:
            results = pool.map(run, jobs)
    finally:
        if tree:
            subprocess.run(["git", "-C", str(ROOT), "worktree", "remove", "--force", tree], capture_output=True)

    (out / "results.json").write_text(json.dumps(results, indent=1), encoding="utf-8")
    errors = [r for r in results if "error" in r]
    changed = [r for r in results if r.get("latex_unchanged") is False]
    typst = [r for r in results if "typst_diff" in r]
    far = [r for r in typst if r["typst_diff"] > args.limit or r.get("typst_ink", 0) > args.ink_limit]
    print(f"{len(results)} examples, {len(errors)} errors")
    only = [r for r in results if r.get("latex_only")]
    if only:
        print(f"Drawn with LaTeX by design (chemfig code): {', '.join(r['example'] for r in only)}")
    if args.reference:
        print(f"LaTeX identical to {args.reference}: {len(results) - len(changed) - len(errors)}/{len(results)}")
    if typst:
        diffs = sorted(r["typst_diff"] for r in typst)
        print(f"Typst vs LaTeX: median {diffs[len(diffs) // 2]}%, worst {diffs[-1]}%, "
              f"{len(far)} above {args.limit}% (or ink above {args.ink_limit}%)")
        inks = sorted(r.get("typst_ink", 0) for r in typst)
        print(f"Ink only one engine draws: median {inks[len(inks) // 2]}%, worst {inks[-1]}%")
        lt = sum(r.get("latex_s", 0) for r in typst)
        ty = sum(r.get("typst_s", 0) for r in typst)
        print(f"Time: LaTeX {lt:.1f} s, Typst {ty:.1f} s")
    for r in errors:
        print("ERROR", r["example"], r["error"])
    for r in changed:
        print("LATEX CHANGED", r["example"], r.get("latex_diff"))
    worst = sorted(typst, key=lambda r: -max(r["typst_diff"], r.get("typst_ink", 0) * args.limit / args.ink_limit))
    for r in worst[:12]:
        extra = f" unknown={r['unknown']}" if r.get("unknown") else ""
        warn = f" warnings={len(r['typst_warnings'])}" if r.get("typst_warnings") else ""
        print(f"  {r['typst_diff']:6.2f}%  ink {r.get('typst_ink', 0):6.2f}%  {r['example']}{extra}{warn}")
    return 1 if errors or changed or far else 0


if __name__ == "__main__":
    sys.exit(main())
