"""Compare the LaTeX and Typst engines: pictures for the README and measurements.

Draws every built-in example with pdfLaTeX, Tectonic and Typst, and writes:

* ``docs/assets/engines/<tool>--<example>-latex.png`` and ``-typst.png``: the
  README's reference figures, the fixed list ``SHOWN`` plus the examples where
  the two engines differ the most (by both scores), so the largest gaps are
  never hidden;
* ``docs/assets/engines/measurements.json``: for every example, how far the
  Typst figure is from the pdfLaTeX one (the blurred difference and the share of
  ink only one engine draws, from ``scene_bench.py``), the time each engine
  takes to make the PDF, and the size of the PDF, SVG and PNG; with the
  machine, the versions and the summary the README quotes.

Run from the repository root (it needs pdflatex, Tectonic and the typst extra)::

    python scripts/measure_install.py downloads --out docs/assets/engines/downloads.json
    python scripts/build_engine_comparison.py --jobs 4 --readme

``--readme`` rewrites the part of README.md between ``<!-- engines:start -->`` and
``<!-- engines:end -->`` (pictures and measurements) from these results.
Times are measured with ``--jobs`` figures drawn at once, one per process.
"""

import argparse
import json
import os
import platform
import statistics
import subprocess
import sys
import time
from multiprocessing import Pool
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "scripts"))

from scene_bench import LATEX_ONLY, aligned_score, ink_score, render  # noqa: E402

OUT = ROOT / "docs" / "assets" / "engines"

#: Reference figures shown in the README, from varied tools (the worst ones are added).
SHOWN = [
    ("plot", "complete"),
    ("mechanics", "complete"),
    ("chemistry", "complete"),
    ("circuit", "complete"),
    ("geometry3d", "complete"),
    ("steel_frame", "complete"),
    ("variation", "complete"),
    ("cross_section", "complete"),
]
WORST = 2

#: Pictures: at most this many pixels wide, at most this many colours.
PICTURE_WIDTH = 900
PICTURE_COLOURS = 256
PICTURE_DPI = 150


def picture(pdf: bytes, path: Path) -> None:
    """A light PNG of the page, cropped to its ink."""
    import pypdfium2
    from PIL import Image

    from rockcompass.render.raster import crop_to_content

    # drawn twice as large, then reduced: at 150 dpi a thin rule beside a coloured cell is lost
    image = pypdfium2.PdfDocument(pdf)[0].render(scale=2 * PICTURE_DPI / 72, fill_color=(255, 255, 255, 255))
    image = crop_to_content(image.to_pil().convert("RGB")).reduce(2)
    margin = 12
    sheet = Image.new("RGB", (image.width + 2 * margin, image.height + 2 * margin), "white")
    sheet.paste(image, (margin, margin))
    if sheet.width > PICTURE_WIDTH:
        sheet = sheet.resize((PICTURE_WIDTH, round(sheet.height * PICTURE_WIDTH / sheet.width)), Image.LANCZOS)
    sheet.quantize(colors=PICTURE_COLOURS, method=Image.Quantize.MEDIANCUT, kmeans=2, dither=Image.Dither.NONE).save(path, optimize=True)


def timed(make):
    start = time.perf_counter()
    value = make()
    return value, round(time.perf_counter() - start, 3)


def measure(job):
    tool, name, tectonic = job
    import warnings

    import rockcompass as rc

    warnings.simplefilter("ignore")
    row = {"tool": tool, "example": name}
    try:
        spec = rc.examples(tool)[name]
        latex = rc.draw(tool, spec, engine="pdflatex")
        latex_pdf, row["pdflatex_s"] = timed(latex.pdf)
        row["latex_bytes"] = {"pdf": len(latex_pdf), "svg": len(latex.svg().encode()), "png": len(latex.png(dpi=200))}
        if tectonic:
            try:
                _, row["tectonic_s"] = timed(rc.draw(tool, spec, engine="tectonic").pdf)
            except rc.CompileError:  # a LaTeX file missing from the installed rockcompass-tex, and no network
                row["tectonic_missing_file"] = True
        if (tool, name) in LATEX_ONLY:
            row["latex_only"] = True
            return row, latex_pdf, None
        typst = rc.draw(tool, spec, engine="typst")
        if not typst.uses_typst:
            raise RuntimeError("drawn with LaTeX: the Typst engine could not read this figure")
        typst_pdf, row["typst_s"] = timed(typst.pdf)
        row["typst_bytes"] = {"pdf": len(typst_pdf), "svg": len(typst.svg().encode()), "png": len(typst.png(dpi=200))}
        a, b = render(latex_pdf), render(typst_pdf)
        row["diff"] = aligned_score(a, b)
        row["ink"] = ink_score(a, b)
        return row, latex_pdf, typst_pdf
    except Exception as exc:  # reported in the summary
        row["error"] = f"{type(exc).__name__}: {exc}"[:300]
        return row, None, None


def versions() -> dict:
    from importlib.metadata import version

    import rockcompass as rc
    from rockcompass.render.latex import find_engine

    def first_line(*command):
        try:
            return subprocess.run(command, capture_output=True, text=True, timeout=60).stdout.splitlines()[0]
        except Exception:
            return None

    cpu = None
    if Path("/proc/cpuinfo").exists():
        for line in Path("/proc/cpuinfo").read_text().splitlines():
            if line.startswith("model name"):
                cpu = line.split(":", 1)[1].strip()
                break
    return {
        "rockcompass": rc.__version__,
        "python": platform.python_version(),
        "system": f"{platform.system()} {platform.machine()}",
        "cpu": cpu or platform.processor() or None,
        "cores": os.cpu_count(),
        "pdflatex": first_line(find_engine("pdflatex"), "--version"),
        "tectonic": first_line(find_engine("tectonic"), "--version"),
        "typst_py": version("typst"),
    }


def summary(rows, jobs) -> dict:
    def median(values):
        return round(statistics.median(values), 3) if values else None

    both = [r for r in rows if "diff" in r]
    worst = max(both, key=lambda r: r["diff"]) if both else None
    out = {
        "examples": len(rows),
        "errors": sum("error" in r for r in rows),
        "tectonic_timed": sum("tectonic_s" in r for r in rows),
        "drawn_with_latex_only": [f"{r['tool']}/{r['example']}" for r in rows if r.get("latex_only")],
        "compared": len(both),
        "jobs": jobs,
        "diff_median": median([r["diff"] for r in both]),
        "diff_under_0_1": sum(r["diff"] < 0.1 for r in both),
        "diff_under_1": sum(r["diff"] < 1 for r in both),
        "diff_worst": worst and {"example": f"{worst['tool']}/{worst['example']}", "diff": worst["diff"]},
        "ink_median": median([r["ink"] for r in both]),
        "ink_worst": max((r["ink"] for r in both), default=None),
    }
    for engine in ("pdflatex", "tectonic", "typst"):
        times = [r[f"{engine}_s"] for r in rows if f"{engine}_s" in r]
        out[f"{engine}_median_s"] = median(times)
        out[f"{engine}_total_s"] = round(sum(times), 1) if times else None
    for engine in ("latex", "typst"):
        for kind in ("pdf", "svg", "png"):
            sizes = [r[f"{engine}_bytes"][kind] for r in both]
            out[f"{engine}_{kind}_median_kb"] = round(statistics.median(sizes) / 1000, 1) if sizes else None
    return out


README = ROOT / "README.md"
START, END = "<!-- engines:start -->", "<!-- engines:end -->"


def _seconds(value):
    return f"{value:.2f} s" if value < 10 else f"{value:.0f} s"


def readme_block(result: dict, downloads) -> str:
    """The pictures and the table of measurements, in Markdown, for the README."""
    c, m = result["conditions"], result["summary"]
    lines = ["<table>", "<tr><th>Example</th><th>LaTeX (pdfLaTeX)</th><th>Typst</th></tr>"]
    for p in result["pictures"]:
        stem = f"docs/assets/engines/{p['tool']}--{p['example']}"
        note = "<br><sub><b>among the largest gaps</b></sub>" if p["worst"] else ""
        lines.append(
            f"<tr><td><code>{p['tool']}</code><br>{p['example'].replace('_', ' ')}<br>"
            f"<sub>difference {p['diff']} %, ink {p['ink']} %</sub>{note}</td>"
            f'<td><img src="{stem}-latex.png" width="380" alt="{p["tool"]} {p["example"]} drawn with LaTeX"></td>'
            f'<td><img src="{stem}-typst.png" width="380" alt="{p["tool"]} {p["example"]} drawn with Typst"></td></tr>')
    lines += ["</table>", ""]
    worst_ink = max((r for r in result["examples"] if "ink" in r), key=lambda r: r["ink"])
    lines += [
        f"Over the {m['compared']} examples both engines draw, the Typst figure differs from the pdfLaTeX one "
        f"by a median of {m['diff_median']} % ({m['diff_under_0_1']} examples under 0.1 %, {m['diff_under_1']} "
        f"under 1 %), and by {m['diff_worst']['diff']} % at worst (`{m['diff_worst']['example']}`). "
        f"The ink only one engine draws is {m['ink_median']} % at the median and {m['ink_worst']} % at worst "
        f"(`{worst_ink['tool']}/{worst_ink['example']}`).",
        "",
        "| Measure | LaTeX: pdfLaTeX | LaTeX: Tectonic | Typst |",
        "| --- | --- | --- | --- |",
        f"| Time to make one PDF (median) | {_seconds(m['pdflatex_median_s'])} | {_seconds(m['tectonic_median_s'])} "
        f"| {_seconds(m['typst_median_s'])} |",
        f"| Time for every example ({m['examples']} with pdfLaTeX, {m['tectonic_timed']} with Tectonic, "
        f"{m['compared']} with Typst) "
        f"| {_seconds(m['pdflatex_total_s'])} | {_seconds(m['tectonic_total_s'])} | {_seconds(m['typst_total_s'])} |",
    ]
    for kind, label in (("pdf", "PDF"), ("svg", "SVG"), ("png", "PNG at 200 dpi")):
        lines.append(f"| {label} file (median) | {m['latex_' + kind + '_median_kb']} kB | not measured "
                     f"| {m['typst_' + kind + '_median_kb']} kB |")
    if downloads:
        d = downloads["installs"]
        lines += [
            "",
            "| Install | Engines | Download |",
            "| --- | --- | --- |",
            f"| `{d['all']['command']}` | LaTeX (Tectonic and its packages) and Typst | {d['all']['total_mb']} MB |",
            f"| `{d['typst']['command']}` | Typst | {d['typst']['total_mb']} MB |",
            f"| `{d['core']['command']}` | LaTeX from your own TeX distribution | {d['core']['total_mb']} MB |",
        ]
    lines += [
        "",
        f"Measured by `python scripts/build_engine_comparison.py` on {c['system']} ({c['cpu']}, {c['cores']} cores, "
        f"{m['jobs']} figures drawn at once), RockCompass {c['rockcompass']}, Python {c['python']}, "
        f"{c['pdflatex']}, {c['tectonic']}, typst-py {c['typst_py']}. The difference is the share of the LaTeX "
        "figure's ink where the two pictures, rendered at 150 dpi, blurred and aligned, clearly differ; the ink "
        "score counts lines that only one engine draws. Tectonic reads the LaTeX files that ship with "
        "`pip install rockcompass`, so it downloads nothing.",
    ]
    if downloads:
        dc = downloads["conditions"]
        lines[-1] += (f" Downloads are every wheel pip fetches on {dc['system']} with Python {dc['python']}, "
                      f"measured by `python scripts/measure_install.py downloads`.")
    return "\n".join(lines)


def write_readme(block: str) -> None:
    text = README.read_text(encoding="utf-8")
    start, end = text.index(START) + len(START), text.index(END)
    README.write_text(text[:start] + "\n" + block + "\n" + text[end:], encoding="utf-8")


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--jobs", type=int, default=os.cpu_count() or 1)
    parser.add_argument("--no-tectonic", action="store_true", help="do not time Tectonic")
    parser.add_argument("--tools", nargs="*", help="only these tools (a quick check; the pictures need all)")
    parser.add_argument("--out", type=Path, default=OUT, help="output folder (default: docs/assets/engines)")
    parser.add_argument("--keep-times", action="store_true",
                        help="score --tools again and keep the saved times, and the saved scores of the other tools")
    parser.add_argument("--readme", action="store_true", help="rewrite the engines part of README.md")
    parser.add_argument("--from-results", action="store_true",
                        help="do not draw anything: rewrite the README from the saved measurements")
    args = parser.parse_args(argv)
    out = args.out

    import rockcompass as rc

    if args.from_results:
        result = json.loads((out / "measurements.json").read_text(encoding="utf-8"))
        downloads_file = out / "downloads.json"
        downloads = json.loads(downloads_file.read_text(encoding="utf-8")) if downloads_file.exists() else None
        write_readme(readme_block(result, downloads))
        return 0
    tools = args.tools or rc.list_tools()
    jobs = [(tool, name, not (args.no_tectonic or args.keep_times)) for tool in tools for name in rc.examples(tool)]
    if args.keep_times:
        jobs += [(tool, name, False) for tool, name in SHOWN if tool not in tools]
    with Pool(args.jobs) as pool:
        done = pool.map(measure, jobs, chunksize=1)
    rows = [row for row, _, _ in done]
    pdfs = {(row["tool"], row["example"]): (a, b) for row, a, b in done}
    conditions, at_once = versions(), args.jobs
    if args.keep_times:
        saved = json.loads((OUT / "measurements.json").read_text(encoding="utf-8"))
        conditions, at_once = saved["conditions"], saved["summary"]["jobs"]
        new = {(row["tool"], row["example"]): row for row in rows}
        rows = [{**row, **{k: v for k, v in new.get((row["tool"], row["example"]), {}).items() if not k.endswith("_s")}}
                for row in saved["examples"]]

    shown = [key for key in SHOWN if key in pdfs]
    ranked = sorted((r for r in rows if "diff" in r), key=lambda r: -r["diff"])
    tools_shown = set()
    for r in ranked:  # the worst example of each of the WORST tools that differ the most
        if len(tools_shown) == WORST:
            break
        if r["tool"] not in tools_shown and (r["tool"], r["example"]) not in shown:
            tools_shown.add(r["tool"])
            shown.append((r["tool"], r["example"]))
    for key in [k for k in shown if k not in pdfs]:             # its scores are the saved ones: draw it for its picture
        row, latex_pdf, typst_pdf = measure((*key, False))
        pdfs[key] = (latex_pdf, typst_pdf)
    by_ink = max((r for r in rows if "ink" in r), key=lambda r: r["ink"], default=None)
    if by_ink and (by_ink["tool"], by_ink["example"]) not in shown:  # the most ink only one engine draws
        shown.append((by_ink["tool"], by_ink["example"]))
    out.mkdir(parents=True, exist_ok=True)
    for old in out.glob("*.png"):
        old.unlink()
    pictures = []
    for tool, name in shown:
        latex_pdf, typst_pdf = pdfs[(tool, name)]
        if latex_pdf is None or typst_pdf is None:
            continue
        stem = f"{tool}--{name}"
        picture(latex_pdf, out / f"{stem}-latex.png")
        picture(typst_pdf, out / f"{stem}-typst.png")
        row = next(r for r in rows if r["tool"] == tool and r["example"] == name)
        pictures.append({"tool": tool, "example": name, "diff": row["diff"], "ink": row["ink"],
                         "worst": (tool, name) not in SHOWN})

    result = {"conditions": conditions, "summary": summary(rows, at_once), "pictures": pictures, "examples": rows}
    (out / "measurements.json").write_text(json.dumps(result, indent=1) + "\n", encoding="utf-8")
    print(json.dumps({"conditions": result["conditions"], "summary": result["summary"]}, indent=1))
    if args.readme:
        downloads_file = out / "downloads.json"
        downloads = json.loads(downloads_file.read_text(encoding="utf-8")) if downloads_file.exists() else None
        write_readme(readme_block(result, downloads))
    for p in pictures:
        print(f"  {p['tool']}/{p['example']}: diff {p['diff']}%, ink {p['ink']}%{' (worst)' if p['worst'] else ''}")
    for r in rows:
        if "error" in r:
            print("ERROR", r["tool"], r["example"], r["error"])
    return 1 if result["summary"]["errors"] else 0


if __name__ == "__main__":
    sys.exit(main())
