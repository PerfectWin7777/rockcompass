"""Measure what a user gets after `pip install rockcompass`.

Used by the "Install check" workflow on Linux, macOS and Windows:

    python scripts/measure_install.py packages            # size of the installed packages
    python scripts/measure_install.py render --engine tectonic --out results.json
    python scripts/measure_install.py downloads --out downloads.json   # what each install downloads

`render` draws the first example of every tool to PDF, PNG and SVG and reports
the time of each step and every failure. The first compilation is reported on
its own: with Tectonic it includes downloading the LaTeX packages.
"""

import argparse
import importlib.util
import json
import os
import statistics
import sys
import time
from pathlib import Path

PACKAGES = ("rockcompass", "pydantic", "pydantic_core", "numpy", "PIL", "pypdfium2", "pypdfium2_raw", "sympy", "mpmath")


def folder_size(path: Path) -> int:
    if path.is_file():
        return path.stat().st_size
    return sum(f.stat().st_size for f in path.rglob("*") if f.is_file())


def megabytes(size: int) -> float:
    return round(size / 1_000_000, 1)


def tectonic_cache() -> Path:
    home = Path.home()
    if sys.platform == "win32":
        return Path(os.environ.get("LOCALAPPDATA", home)) / "TectonicProject" / "Tectonic"
    if sys.platform == "darwin":
        return home / "Library" / "Caches" / "Tectonic"
    return Path(os.environ.get("XDG_CACHE_HOME", home / ".cache")) / "Tectonic"


def cmd_packages(args):
    rows, total = [], 0
    for name in PACKAGES:
        spec = importlib.util.find_spec(name)
        if spec is None or not spec.origin:
            rows.append((name, None))
            continue
        origin = Path(spec.origin)
        size = folder_size(origin.parent if origin.name == "__init__.py" else origin)
        total += size
        rows.append((name, size))
    print("| Package | MB |\n|---|---|")
    for name, size in rows:
        print(f"| {name} | {'missing' if size is None else megabytes(size)} |")
    print(f"| **total** | **{megabytes(total)}** |")


#: The installs the README describes: the command, and what pip is asked for besides the
#: library's own wheel ("meta": what the rockcompass package requires on this system).
INSTALLS = {
    "all": ("pip install rockcompass", "meta"),
    "all_typst": ('pip install "rockcompass[typst]"', "meta+typst"),
    "typst": ('pip install "rockcompass-core[typst]"', "typst"),
    "core": ("pip install rockcompass-core", ""),
}


def cmd_downloads(args):
    """Download, for this system and Python, what each install pulls in, and add up the files.

    The library's wheel is built from this checkout (it may not be on PyPI yet);
    everything else, rockcompass-tex included, comes from PyPI as pip picks it.
    """
    import subprocess
    import tempfile

    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from packaging.markers import Marker

    from build_packages import CLIPPER_MARKER, TEX_MARKER, TEX_VERSION, TYPST_MARKER, typst_requirements

    typst = typst_requirements()
    meta = [f"rockcompass-tex=={TEX_VERSION}"] if Marker(TEX_MARKER).evaluate() else []
    meta += [typst["typst"]] if Marker(TYPST_MARKER).evaluate() else []
    meta += [typst["pyclipper"]] if Marker(CLIPPER_MARKER).evaluate() else []

    root = Path(__file__).resolve().parent.parent
    results = {}
    with tempfile.TemporaryDirectory() as folder:
        wheels = Path(folder) / "wheels"
        subprocess.run([sys.executable, "-m", "pip", "wheel", "-q", "--no-deps", "-w", str(wheels), str(root)],
                       check=True)
        core_wheel = next(wheels.glob("rockcompass_core-*.whl"))
        for key, (command, wanted) in INSTALLS.items():
            target = Path(folder) / key
            asked = [f"{core_wheel}[typst]" if "typst" in wanted else str(core_wheel)]
            asked += meta if "meta" in wanted else []
            subprocess.run([sys.executable, "-m", "pip", "download", "-q", "--only-binary=:all:",
                            "-d", str(target), *asked], check=True)
            files = sorted(target.iterdir())
            results[key] = {
                "command": command,
                "files": {f.name: megabytes(f.stat().st_size) for f in files},
                "total_mb": megabytes(sum(f.stat().st_size for f in files)),
            }
        results["core_wheel_mb"] = megabytes(core_wheel.stat().st_size)
    import platform

    out = {"conditions": {"system": f"{platform.system()} {platform.machine()}",
                          "python": platform.python_version()}, "installs": results}
    Path(args.out).write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
    print("| Install | Command | Download (MB) |\n|---|---|---|")
    for key in INSTALLS:
        print(f"| {key} | `{results[key]['command']}` | {results[key]['total_mb']} |")
    return 0


def cmd_render(args):
    import rockcompass as rc
    from rockcompass.render.latex import find_engine

    engine = find_engine(args.engine)
    results = []
    for tool in rc.list_tools():
        examples = rc.examples(tool)
        name = sorted(examples)[0]
        row = {"tool": tool, "example": name}
        figure = rc.draw(tool, examples[name], engine=args.engine)
        for kind in ("pdf", "png", "svg"):
            start = time.perf_counter()
            try:
                if kind == "pdf":
                    figure.pdf()
                elif kind == "png":
                    figure.png(dpi=150)
                else:
                    figure.svg()
                row[kind] = round(time.perf_counter() - start, 2)
            except Exception as exc:  # report every failure, keep going
                row[kind] = None
                row[kind + "_error"] = (type(exc).__name__ + ": " + str(exc)).splitlines()[0][:200]
                log = getattr(exc, "log", "")
                if log:
                    row[kind + "_log"] = log[-600:]
        results.append(row)
        print(json.dumps(row), flush=True)

    compiled = [r["pdf"] for r in results if r["pdf"] is not None]
    cache = tectonic_cache()
    summary = {
        "platform": sys.platform,
        "python": sys.version.split()[0],
        "engine": engine,
        "engine_mb": megabytes(folder_size(Path(engine))),
        "tectonic_cache_mb": megabytes(folder_size(cache)) if cache.exists() else None,
        "tools": len(results),
        "pdf_ok": len(compiled),
        "png_ok": sum(r["png"] is not None for r in results),
        "svg_ok": sum(r["svg"] is not None for r in results),
        "first_compile_s": compiled[0] if compiled else None,
        "median_compile_s": statistics.median(compiled[1:]) if len(compiled) > 1 else None,
        "total_compile_s": round(sum(compiled), 1),
    }
    Path(args.out).write_text(json.dumps({"summary": summary, "results": results}, indent=1))

    lines = [f"### {sys.platform}: {Path(engine).name}", "", "| Measure | Value |", "|---|---|"]
    lines += [f"| {key} | {value} |" for key, value in summary.items()]
    failures = [r for r in results if any(k.endswith("_error") for k in r)]
    if failures:
        lines += ["", "| Tool | Failure |", "|---|---|"]
        for r in failures:
            errors = "; ".join(f"{k[:-6]}: {v}" for k, v in r.items() if k.endswith("_error"))
            lines.append(f"| {r['tool']} | {errors.replace('|', '/')} |")
    report = "\n".join(lines) + "\n"
    print(report)
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as handle:
            handle.write(report)
    return 0 if summary["pdf_ok"] == summary["tools"] else 1


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("packages").set_defaults(func=cmd_packages)
    downloads = sub.add_parser("downloads")
    downloads.add_argument("--out", default="downloads.json")
    downloads.set_defaults(func=cmd_downloads)
    render = sub.add_parser("render")
    render.add_argument("--engine", default=None)
    render.add_argument("--out", default="results.json")
    render.set_defaults(func=cmd_render)
    args = parser.parse_args()
    return args.func(args) or 0


if __name__ == "__main__":
    sys.exit(main())
