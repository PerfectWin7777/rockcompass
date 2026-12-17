"""Build and check the Tectonic package cache shipped with rockcompass-tex.

Used by the "TeX bundle" workflow:

    python scripts/tex_bundle.py write-docs docs-out
    python scripts/tex_bundle.py compile-all docs-out --tectonic path/to/tectonic [--only-cached] --report r.json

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
    rows = []
    for doc in docs:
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
            rows.append(row)
            print(json.dumps(row), flush=True)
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
    comp.set_defaults(func=cmd_compile_all)
    args = parser.parse_args()
    return args.func(args) or 0


if __name__ == "__main__":
    sys.exit(main())
