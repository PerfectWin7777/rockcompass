"""Check that no text given to a tool can break the LaTeX compilation.

Every string of every tool example is replaced by hostile text: LaTeX special
characters, unbalanced braces and dollars, a stray backslash, commands that
would close the picture, accents, symbols, emoji, ideograms and very long
strings. A field that refuses the text (a specification error) is fine: it is
an identifier, a colour or an expression with rules of its own. Every field
that accepts it must still give a figure that compiles.

    python scripts/text_fuzz.py --engine pdflatex --jobs 8

Writes ``results.json`` in the output folder, prints the failures and exits
with 1 when a figure fails to compile or a tool raises anything other than a
specification error.
"""
import argparse
import copy
import json
import sys
import time
from multiprocessing import Pool
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

TRAPS = {
    "specials": "Été {x} $ \\ # % & _ ^ ~ < > | ` \" ' \\end{tikzpicture} } { \\\\ \\par",
    "unicode": "→ α ≥ × ° € ½ µ Ω ẞ ł ő 😀 中文 \u200b\u00a0\t\n end",
    "math": "$\\frac{1$ and $x^2$ then $\\undefinedmacro$ and $}$",
    "long": "A rather long label that keeps going " * 12,
    "commands": "\\input{/etc/passwd} \\write18{ls} \\def\\x{y} \\catcode`\\a=13 \\textbf{",
    "separators": "a, b / c [d] (e) = f; g: h... i",
    "short": "{x$\\%#",
}
#: Arabic, alone and around math. Only engines that write Arabic (LuaLaTeX,
#: Typst) are given it: pdfLaTeX and Tectonic refuse it with a clear error.
ARABIC_TRAPS = {
    "arabic": "الدالة $f(x)=x^2$ متزايدة على [0 ; 1]",
    "arabic words": "مساحة بين منحنيين AB",
}
ARABIC_ENGINES = ("lualatex", "typst")

# Used to find the fields that take free text, so a field with a short length
# limit is tested too.
PROBES = ("specials", "short")


def strings(value, path=()):
    """Paths of every string in a JSON value."""
    if isinstance(value, str):
        yield path
    elif isinstance(value, dict):
        for key, item in value.items():
            yield from strings(item, path + (key,))
    elif isinstance(value, list):
        for index, item in enumerate(value):
            yield from strings(item, path + (index,))


def setting(spec, path, text):
    out = copy.deepcopy(spec)
    target = out
    for part in path[:-1]:
        target = target[part]
    target[path[-1]] = text
    return out


def _latex_error(log):
    lines = log.splitlines()
    for index, line in enumerate(lines):
        if line.startswith("!"):
            return " | ".join(lines[index:index + 3])[:300]
    return log[-300:]


def _apply(spec, edits):
    for paths, text in edits:
        for path in paths:
            spec = setting(spec, path, text)
    return spec


def _check(rc, tool, spec, engine, edits, label, trap):
    """Compile the specification with every edit that it accepts, in as few
    compilations as possible; return one failure per edit to blame."""
    from rockcompass.errors import CompileError, SpecError

    def valid(chosen):
        try:
            rc.validate(tool, _apply(spec, chosen))
            return True
        except SpecError:
            return False

    def compile_error(chosen):
        try:
            rc.draw(tool, _apply(spec, chosen), engine=engine).pdf()
        except SpecError:
            return None
        except CompileError as exc:
            return "compile: " + _latex_error(str(exc))
        except Exception as exc:
            return f"{type(exc).__name__}: {exc}"[:400]
        return None

    if not edits:
        return []
    if not valid(edits):
        edits = [edit for edit in edits if valid([edit])]
        if not edits:
            return []
        groups = [edits] if valid(edits) else [[edit] for edit in edits]
    else:
        groups = [edits]
    failures = []
    for group in groups:
        error = compile_error(group)
        if error is None:
            continue
        if len(group) > 1:  # find the edits to blame
            for edit in group:
                single = compile_error([edit])
                if single:
                    failures.append({"path": label(edit), "trap": trap, "error": single})
        else:
            failures.append({"path": label(group[0]), "trap": trap, "error": error})
    return failures


def run(job):
    tool, name, engine = job
    import rockcompass as rc
    from rockcompass.errors import SpecError

    start = time.time()
    spec = rc.examples(tool)[name]
    example = f"{tool}--{name}"
    results = []
    # Fields that take free text: those that accept the hostile text.
    free = []
    for path in strings(spec):
        for probe in PROBES:
            try:
                rc.validate(tool, setting(spec, path, TRAPS[probe] + f" {len(free)}"))
                free.append(path)
                break
            except SpecError:
                pass
            except Exception as exc:  # a crash in validation is a bug too
                results.append({"path": list(path), "trap": probe,
                                "error": f"validate {type(exc).__name__}: {exc}"[:400]})
                break
    traps = dict(TRAPS, **(ARABIC_TRAPS if engine in ARABIC_ENGINES else {}))
    for trap, text in traps.items():
        edits = [((path,), f"{text} {index}") for index, path in enumerate(free)]
        results += _check(rc, tool, spec, engine, edits, lambda e: list(e[0][0]), trap)
        # a field with a length limit refuses the whole text: its start must work
        short = [((path,), text[:8]) for path in free
                 if not _accepts(rc, tool, spec, ((path,), f"{text} 0"))]
        results += _check(rc, tool, spec, engine, short, lambda e: list(e[0][0]), trap + " (start)")
    # Names used as references (ids of points, nodes, layers...): every use of
    # the same string is replaced at once, so the specification stays coherent.
    values = {}
    for path in strings(spec):
        values.setdefault(_get(spec, path), []).append(path)
    repeated = [(tuple(paths), value) for value, paths in values.items() if len(paths) > 1]
    for trap in ("specials", "short", "separators", "unicode"):
        edits = [(paths, f"{TRAPS[trap]}{index}") for index, (paths, _) in enumerate(repeated)]
        names = {paths: value for paths, value in repeated}
        results += _check(rc, tool, spec, engine, edits,
                          lambda e: f"every '{names[e[0]][:20]}'", trap)
    for item in results:
        item["example"] = example
    return {"example": example, "free": [list(p) for p in free], "failures": results,
            "seconds": round(time.time() - start, 1)}


def _accepts(rc, tool, spec, edit):
    from rockcompass.errors import SpecError
    try:
        rc.validate(tool, _apply(spec, [edit]))
        return True
    except SpecError:
        return False


def _get(spec, path):
    for part in path:
        spec = spec[part]
    return spec


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--engine", default="pdflatex")
    parser.add_argument("--jobs", type=int, default=4)
    parser.add_argument("--tool", action="append", help="only this tool (repeatable)")
    parser.add_argument("--part", default="1/1", help="one part of the examples, for several machines: 2/3")
    parser.add_argument("--out", type=Path, default=Path("text-fuzz"))
    args = parser.parse_args(argv)

    import rockcompass as rc

    args.out.mkdir(parents=True, exist_ok=True)
    tools = args.tool or sorted(rc.list_tools())
    jobs = [(t, n, args.engine) for t in tools for n in rc.examples(t)]
    part, parts = map(int, args.part.split("/"))
    jobs = jobs[part - 1::parts]
    results = []
    with Pool(args.jobs) as pool, (args.out / "progress.jsonl").open("w", encoding="utf-8") as log:
        for done, result in enumerate(pool.imap_unordered(run, jobs), 1):
            results.append(result)
            log.write(json.dumps(result, ensure_ascii=False) + "\n")
            log.flush()
            if result["failures"]:
                print(f"[{done}/{len(jobs)}] {result['example']}: {len(result['failures'])} failures", flush=True)
    results.sort(key=lambda r: r["example"])
    (args.out / "results.json").write_text(json.dumps(results, indent=1, ensure_ascii=False), encoding="utf-8")
    failures = [f for r in results for f in r["failures"]]
    fields = sum(len(r["free"]) for r in results)
    print(f"{args.engine}: {len(results)} examples, {fields} free-text fields, "
          f"{len(TRAPS)} kinds of hostile text, {len(failures)} failures")
    for f in failures:
        print(f"  {f['example']}  {f['path']}  [{f['trap']}]  {f['error'][:300]!r}")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
