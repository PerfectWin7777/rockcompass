"""Build and check the Tectonic package cache shipped with rockcompass-tex.

Used by the "TeX bundle" workflow:

    python scripts/tex_bundle.py write-docs docs-out
    python scripts/tex_bundle.py compile-all docs-out --tectonic path/to/tectonic [--only-cached] --report r.json
    python scripts/tex_bundle.py sizes tex-cache

``write-docs`` writes one complete LaTeX document per example of every tool,
plus a few documents that exercise fonts and symbols the examples may miss.
``compile-all`` compiles each document with Tectonic and reports what failed.
Run without ``--only-cached`` it fills the cache named by the
``TECTONIC_CACHE_DIR`` environment variable; run with it, it checks that the
cache alone is enough, with no network.
"""

import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
from multiprocessing.pool import ThreadPool
from pathlib import Path

EXTRA_DOCUMENTS = {
    "fonts": r"""
\begin{tikzpicture}
\node[align=left] at (0,0) {
  {\tiny tiny} {\scriptsize script} {\footnotesize foot} {\small small}
  {\normalsize normal} {\large large} {\Large Large} {\LARGE LARGE}
  {\huge huge} {\Huge Huge}\\
  \textbf{bold} \textit{italic} \textsl{slanted} \textsc{Small Caps}
  \texttt{typewriter} \textsf{sans} \textbf{\textit{bold italic}}
  \textsf{\textbf{sans bold}} \texttt{\textbf{tt bold}}\\
  $\alpha\beta\gamma\Delta\Omega \int_0^1 f(x)\,dx \sum_{n=1}^{\infty}
  \frac{1}{n^2} \sqrt[3]{x} \mathbb{R} \mathcal{C} \mathfrak{g}
  \boldsymbol{v} \vec{u} \overrightarrow{AB} \widehat{ABC}
  \leqslant \geqslant \neq \approx \infty \partial \nabla$\\
  {\large $\displaystyle \lim_{x\to 0}\frac{\sin x}{x}=1$}
  {\Large $\mathbf{F}=m\mathbf{a}$} {\small $\varepsilon_0\mu_0c^2=1$}
  \'e \`a \^o \"u \c{c} \oe{} \ae{} \ss{}
};
\end{tikzpicture}
""",
}

#: A style can ask for any size, weight and family (``label_size``, ``label_bold``,
#: ``label_italic``, ``label_font``) on any text of any figure. Latin Modern has one
#: font file per design size: this document loads them all, in text and in mathematics.
SIZES = (4, 5, 6, 7, 8, 9, 10, 11, 12, 14, 17, 20, 25)
FAMILIES = (r"\rmfamily", r"\sffamily", r"\ttfamily")
SHAPES = ("", r"\itshape", r"\bfseries", r"\bfseries\itshape", r"\scshape", r"\bfseries\scshape")
TEXT = r"A\'e 41\,\% \textperiodcentered{} 5\,\textdegree{} \texteuro{}"
MATHS = (r"$\vec{F}_1 = 2\,\Omega \cdot \mathrm{kg} \times \mathit{CLK} \to \mathbf{u} \leqslant \sum \mathsf{x} "
         r"\mathbb{R} \mathcal{C}$ $\boldsymbol{\vec{F}_1 = 2\,\Omega \cdot \mathrm{kg} \times \mathit{CLK} "
         r"\to \mathbf{u} \leqslant \sum \mathsf{x} \mathbb{R} \mathcal{C} \overline{\mathrm{AB}}}$ \ce{H3O+}")


def styled_document() -> str:
    """Every size, family and shape that a style can ask for."""
    lines = [r"\begin{tikzpicture}"]
    row = 0
    for size in SIZES:
        font = rf"\fontsize{{{size}}}{{{size * 1.2:g}}}\selectfont"
        for text in [family + shape + " " + TEXT for family in FAMILIES for shape in SHAPES] + [MATHS]:
            lines.append(rf"\node[anchor=west, font={font}] at (0,{-row}) {{{text}}};")
            row += 1
    return "\n".join(lines + [r"\end{tikzpicture}"])


EXTRA_DOCUMENTS["styles"] = styled_document()


def cmd_write_docs(args):
    import rockcompass as rc
    from rockcompass.render.preamble import build_document

    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    count = 0
    for tool in rc.list_tools():
        for name, spec in sorted(rc.examples(tool).items()):
            body = rc.draw(tool, spec).tikz
            (out / f"{tool}--{name}.tex").write_text(build_document(body), encoding="utf-8")
            count += 1
    for name, body in EXTRA_DOCUMENTS.items():
        (out / f"_extra--{name}.tex").write_text(build_document(body), encoding="utf-8")
        count += 1
    print(f"{count} documents written to {out}")
    return 0


def cmd_compile_all(args):
    docs = sorted(Path(args.docs).glob("*.tex"))
    if args.limit:
        docs = docs[: args.limit]
    tectonic = str(Path(args.tectonic).resolve()) if os.sep in args.tectonic or "/" in args.tectonic else shutil.which(args.tectonic)

    def compile_one(doc):
        with tempfile.TemporaryDirectory(prefix="texbundle-") as tmp:
            shutil.copy(doc, Path(tmp) / "figure.tex")
            command = [tectonic, "--keep-logs", "--chatter", "minimal", "--untrusted"]
            if args.only_cached:
                command.append("--only-cached")
            command.append("figure.tex")
            start = time.perf_counter()
            try:
                result = subprocess.run(command, cwd=tmp, capture_output=True, timeout=args.timeout)
                ok = (Path(tmp) / "figure.pdf").exists()
                tail = (result.stdout + result.stderr).decode("utf-8", "replace")[-400:]
            except subprocess.TimeoutExpired:
                ok, tail = False, "timeout"
            row = {"doc": doc.stem, "ok": ok, "seconds": round(time.perf_counter() - start, 2)}
            if not ok:
                row["output"] = tail
            print(json.dumps(row), flush=True)
            return row

    if args.jobs > 1 and not args.only_cached:
        raise SystemExit("--jobs is for --only-cached: two compilations must not fill the cache at once")
    with ThreadPool(args.jobs) as pool:
        rows = pool.map(compile_one, docs, chunksize=1)
    failed = [r for r in rows if not r["ok"]]
    times = [r["seconds"] for r in rows if r["ok"]]
    summary = {
        "platform": sys.platform,
        "only_cached": args.only_cached,
        "documents": len(rows),
        "ok": len(rows) - len(failed),
        "first_s": rows[0]["seconds"] if rows else None,
        "median_s": sorted(times)[len(times) // 2] if times else None,
        "total_s": round(sum(r["seconds"] for r in rows), 1),
    }
    if args.report:
        Path(args.report).write_text(json.dumps({"summary": summary, "rows": rows}, indent=1))
    lines = [f"### compile-all ({sys.platform}, only_cached={args.only_cached})", ""]
    lines += [f"- {key}: {value}" for key, value in summary.items()]
    for r in failed[:10]:
        lines.append(f"- FAILED {r['doc']}: `{r.get('output', '').strip().splitlines()[-1:] }`")
    report = "\n".join(lines) + "\n"
    print(report)
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as handle:
            handle.write(report)
    return 0 if not failed else 1


def cmd_sizes(args):
    """Print where the space of a cache folder goes, without du or tar."""
    root = Path(args.folder)
    total = 0
    by_part, by_ext, files = {}, {}, []
    for path in root.rglob("*"):
        if not path.is_file():
            continue
        size = path.stat().st_size
        total += size
        rel = path.relative_to(root)
        part = rel.parts[0] if len(rel.parts) > 1 else "."
        by_part[part] = by_part.get(part, 0) + size
        ext = path.suffix or "(none)"
        by_ext[ext] = by_ext.get(ext, 0) + size
        files.append((size, str(rel)))
    mb = 1024 * 1024
    lines = [f"### Cache {root}: {total / mb:.1f} MB in {len(files)} files", ""]
    lines.append("By folder: " + ", ".join(f"{k} {v / mb:.1f} MB" for k, v in sorted(by_part.items(), key=lambda kv: -kv[1])))
    lines.append("")
    lines.append("By extension: " + ", ".join(f"{k} {v / mb:.1f} MB" for k, v in sorted(by_ext.items(), key=lambda kv: -kv[1])[:15]))
    lines.append("")
    lines.append("Largest files:")
    for size, name in sorted(files, reverse=True)[: args.top]:
        lines.append(f"- {size / mb:.2f} MB {name}")
    report = "\n".join(lines) + "\n"
    print(report)
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as handle:
            handle.write(report)
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    write = sub.add_parser("write-docs")
    write.add_argument("out")
    write.set_defaults(func=cmd_write_docs)
    comp = sub.add_parser("compile-all")
    comp.add_argument("docs")
    comp.add_argument("--tectonic", default="tectonic")
    comp.add_argument("--only-cached", action="store_true")
    comp.add_argument("--timeout", type=float, default=900)
    comp.add_argument("--limit", type=int, default=0)
    comp.add_argument("--report")
    comp.add_argument("--jobs", type=int, default=1, help="documents compiled at once, with --only-cached")
    comp.set_defaults(func=cmd_compile_all)
    sizes = sub.add_parser("sizes")
    sizes.add_argument("folder")
    sizes.add_argument("--top", type=int, default=40)
    sizes.set_defaults(func=cmd_sizes)
    args = parser.parse_args()
    return args.func(args) or 0


if __name__ == "__main__":
    sys.exit(main())
