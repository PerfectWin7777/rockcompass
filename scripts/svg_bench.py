"""Check the built-in SVG converter on every tool example.

For each example, the PDF is rendered with pdfium and the SVG with CairoSVG at
the same size, both are blurred a little (to ignore anti-aliasing), and the
pixels that still differ are counted as a share of the inked pixels.

    pip install cairosvg
    python scripts/svg_bench.py --engine pdflatex --jobs 8 --out svg-bench

Prints a summary and the worst examples, writes ``results.json`` (and with
``--keep`` the PDF and SVG files) in the output folder, and exits with 1 when an
example differs by more than ``--limit`` percent.
"""
import argparse
import io
import json
import sys
import time
import warnings
from multiprocessing import Pool
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))


def score(reference, drawn, blur=1.5, threshold=70):
    from PIL import ImageChops, ImageFilter

    a = reference.filter(ImageFilter.GaussianBlur(blur))
    b = drawn.filter(ImageFilter.GaussianBlur(blur))
    bad = ImageChops.difference(a, b).point(lambda v: 255 if v > threshold else 0).histogram()[255]
    ink = reference.point(lambda v: 255 if v < 200 else 0).histogram()[255] or 1
    return round(100 * bad / ink, 2)


def run(job):
    tool, name, engine, out, keep = job
    import cairosvg
    import pypdfium2
    from PIL import Image

    import rockcompass as rc
    from rockcompass.render import pdf_svg

    result = {"example": f"{tool}--{name}"}
    try:
        pdf = rc.draw(tool, rc.examples(tool)[name], engine=engine).pdf()
        start = time.perf_counter()
        with warnings.catch_warnings(record=True) as caught:
            warnings.simplefilter("always")
            svg = pdf_svg.convert(pdf)
        result["seconds"] = round(time.perf_counter() - start, 2)
        result["kb"] = round(len(svg.encode()) / 1024)
        result["warnings"] = sorted({str(w.message) for w in caught if not issubclass(w.category, ResourceWarning)})
        reference = pypdfium2.PdfDocument(pdf)[0].render(scale=150 / 72, fill_color=(255, 255, 255, 255)).to_pil().convert("L")
        png = cairosvg.svg2png(bytestring=svg.encode(), output_width=reference.width,
                               output_height=reference.height, background_color="white")
        result["diff"] = score(reference, Image.open(io.BytesIO(png)).convert("L"))
        if keep:
            (out / f"{tool}--{name}.pdf").write_bytes(pdf)
            (out / f"{tool}--{name}.svg").write_text(svg, encoding="utf-8")
    except Exception as exc:  # reported in the summary
        result["error"] = f"{type(exc).__name__}: {exc}"[:300]
    return result


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--engine", default=None, help="pdflatex, lualatex or tectonic (default: the usual choice)")
    parser.add_argument("--jobs", type=int, default=4)
    parser.add_argument("--out", type=Path, default=Path("svg-bench"))
    parser.add_argument("--tool", action="append", help="only this tool (repeatable)")
    parser.add_argument("--limit", type=float, default=1.0, help="largest accepted difference, in percent")
    parser.add_argument("--keep", action="store_true", help="also write the PDF and SVG files")
    args = parser.parse_args(argv)

    import rockcompass as rc

    args.out.mkdir(parents=True, exist_ok=True)
    tools = args.tool or sorted(rc.list_tools())
    jobs = [(t, n, args.engine, args.out, args.keep) for t in tools for n in rc.examples(t)]
    with Pool(args.jobs) as pool:
        results = pool.map(run, jobs)
    (args.out / "results.json").write_text(json.dumps(results, indent=1), encoding="utf-8")

    errors = [r for r in results if "error" in r]
    done = [r for r in results if "error" not in r]
    over = [r for r in done if r["diff"] > args.limit]
    print(f"{len(results)} examples: {sum(r['diff'] <= 1 for r in done)} within 1 %, "
          f"{sum(1 < r['diff'] <= 5 for r in done)} within 5 %, {sum(r['diff'] > 5 for r in done)} over 5 %, "
          f"{len(errors)} errors")
    if done:
        print(f"conversion time: {sum(r['seconds'] for r in done):.1f} s in all, "
              f"{max(r['seconds'] for r in done):.2f} s at most; SVG size {sum(r['kb'] for r in done)} KB in all")
    for r in sorted(done, key=lambda r: -r["diff"])[:10]:
        print(f"  {r['diff']:6.2f} %  {r['example']}  {'; '.join(r['warnings'])[:120]}")
    for r in errors:
        print(f"  ERROR {r['example']}: {r['error']}")
    return 1 if (errors or over) else 0


if __name__ == "__main__":
    sys.exit(main())
