"""Check that two LaTeX engines draw every tool example the same way.

Each example is compiled with both engines, both PDFs are rendered with pdfium
at the same size, blurred a little (to ignore anti-aliasing), and the pixels
that still differ are counted as a share of the inked pixels of the reference.
This catches a figure that one engine draws wrongly, for example a shading
that pdfLaTeX places correctly and the PDF writer of Tectonic does not.

    python scripts/engine_bench.py --engine tectonic --reference pdflatex --jobs 8

Prints a summary and the worst examples, writes ``results.json`` (and with
``--keep`` both PDFs) in the output folder, and exits with 1 when an example
differs by more than ``--limit`` percent.
"""
import argparse
import json
import sys
from multiprocessing import Pool
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "scripts"))

from svg_bench import score  # noqa: E402


def render(pdf, size=None):
    import pypdfium2
    from PIL import Image

    image = pypdfium2.PdfDocument(pdf)[0].render(scale=150 / 72, fill_color=(255, 255, 255, 255)).to_pil().convert("L")
    if size is not None and image.size != size:
        image = image.resize(size, Image.LANCZOS)
    return image


def run(job):
    tool, name, engine, reference, out, keep = job
    import rockcompass as rc

    result = {"example": f"{tool}--{name}"}
    try:
        spec = rc.examples(tool)[name]
        ref_pdf = rc.draw(tool, spec, engine=reference).pdf()
        pdf = rc.draw(tool, spec, engine=engine).pdf()
        ref = render(ref_pdf)
        drawn = render(pdf)
        result["size"] = [list(ref.size), list(drawn.size)]
        result["diff"] = score(ref, drawn if drawn.size == ref.size else render(pdf, ref.size))
        if keep:
            (out / f"{tool}--{name}.{reference}.pdf").write_bytes(ref_pdf)
            (out / f"{tool}--{name}.{engine}.pdf").write_bytes(pdf)
    except Exception as exc:  # reported in the summary
        result["error"] = f"{type(exc).__name__}: {exc}"[:300]
    return result


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--engine", required=True, help="the engine to check, for example tectonic")
    parser.add_argument("--reference", default="pdflatex", help="the engine it is compared with")
    parser.add_argument("--jobs", type=int, default=4)
    parser.add_argument("--out", type=Path, default=Path("engine-bench"))
    parser.add_argument("--tool", action="append", help="only this tool (repeatable)")
    parser.add_argument("--limit", type=float, default=2.0, help="largest accepted difference, in percent")
    parser.add_argument("--keep", action="store_true", help="also write both PDFs")
    args = parser.parse_args(argv)

    import rockcompass as rc

    args.out.mkdir(parents=True, exist_ok=True)
    tools = args.tool or sorted(rc.list_tools())
    jobs = [(t, n, args.engine, args.reference, args.out, args.keep) for t in tools for n in rc.examples(t)]
    with Pool(args.jobs) as pool:
        results = pool.map(run, jobs)
    (args.out / "results.json").write_text(json.dumps(results, indent=1), encoding="utf-8")

    errors = [r for r in results if "error" in r]
    done = [r for r in results if "error" not in r]
    over = [r for r in done if r["diff"] > args.limit]
    resized = [r for r in done if r["size"][0] != r["size"][1]]
    print(f"{args.engine} against {args.reference}, {len(results)} examples: "
          f"{sum(r['diff'] <= args.limit for r in done)} within {args.limit:g} %, {len(over)} over, "
          f"{len(errors)} errors, {len(resized)} with another page size")
    for r in sorted(done, key=lambda r: -r["diff"])[:10]:
        print(f"  {r['diff']:6.2f} %  {r['example']}  {r['size'][0]} {r['size'][1]}")
    for r in errors:
        print(f"  ERROR {r['example']}: {r['error']}")
    return 1 if (errors or over) else 0


if __name__ == "__main__":
    sys.exit(main())
