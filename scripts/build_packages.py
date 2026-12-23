"""Build the three packages published on PyPI.

* ``rockcompass-core``: the library itself, built from the repository root
  with ``python -m build`` (no LaTeX inside).
* ``rockcompass-tex``: one wheel per system with the Tectonic program and the
  LaTeX files RockCompass uses, built here by ``tex``.
* ``rockcompass``: the package most people install. It holds no code: it
  installs ``rockcompass-core`` and, on systems Tectonic and Typst support,
  ``rockcompass-tex`` and the Typst engine. Built here by ``meta``.

Usage::

    python scripts/build_packages.py tex --binary tectonic --cache tex-cache \\
        --plat manylinux_2_17_x86_64.manylinux2014_x86_64.musllinux_1_1_x86_64 --out dist
    python scripts/build_packages.py meta --out dist
    python scripts/build_packages.py pypi-readme --ref COMMIT   # before building
"""

import argparse
import base64
import csv
import hashlib
import io
import re
import shutil
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TEX_SOURCE = ROOT / "packaging" / "rockcompass-tex"

#: Version of rockcompass-tex: the Tectonic version, then our build number.
TEX_VERSION = "0.17.0.1"

#: Wheel platform tag for each Tectonic build. The Linux builds are static
#: (musl), so they run on glibc and musl systems alike.
PLATFORMS = {
    "x86_64-unknown-linux-musl": "manylinux_2_17_x86_64.manylinux2014_x86_64.musllinux_1_1_x86_64",
    "aarch64-unknown-linux-musl": "manylinux_2_17_aarch64.manylinux2014_aarch64.musllinux_1_1_aarch64",
    "x86_64-apple-darwin": "macosx_10_12_x86_64",
    "aarch64-apple-darwin": "macosx_11_0_arm64",
    "x86_64-pc-windows-msvc": "win_amd64",
}

#: Systems on which ``pip install rockcompass`` also installs rockcompass-tex.
TEX_MARKER = (
    "(sys_platform == 'win32' and platform_machine == 'AMD64')"
    " or (sys_platform == 'darwin')"
    " or (sys_platform == 'linux' and (platform_machine == 'x86_64' or platform_machine == 'aarch64'))"
)

#: Systems on which ``pip install rockcompass`` also installs the Typst engine: those
#: for which typst publishes wheels (Linux: manylinux and musllinux alike).
TYPST_MARKER = TEX_MARKER

#: Systems on which it also installs pyclipper (patterns inside curved clips under
#: Typst). pyclipper has no musllinux wheel, and pip cannot tell musl from glibc, so
#: on Linux it comes with ``pip install "rockcompass[typst]"`` only: a plain install
#: never has to build it from source.
CLIPPER_MARKER = "(sys_platform == 'win32' and platform_machine == 'AMD64') or (sys_platform == 'darwin')"


def typst_requirements() -> dict:
    """The typst extra of rockcompass-core, by package name, as the root pyproject.toml lists it."""
    text = (ROOT / "pyproject.toml").read_text(encoding="utf-8")
    line = re.search(r"^typst = \[(.*)\]$", text, re.M).group(1)
    requirements = re.findall(r'"([^"]+)"', line)
    return {re.match(r"[A-Za-z0-9_.-]+", r).group(0).lower(): r for r in requirements}


TEX_SUMMARY = "Tectonic and the LaTeX packages RockCompass uses, ready to work offline."

TEX_DESCRIPTION = """\
# rockcompass-tex

The LaTeX engine of [RockCompass](https://github.com/PerfectWin7777/rockcompass),
packaged so that `pip install rockcompass` can draw figures with no other
installation and no network.

It contains:

- the [Tectonic](https://tectonic-typesetting.github.io) program, version {tectonic}
  (MIT licence), unchanged from its official release;
- the LaTeX files RockCompass uses (TikZ, pgfplots, circuitikz, chemfig,
  tkz-tab, Latin Modern fonts...), unchanged, as Tectonic downloads them from
  its TeX Live bundle. Each file keeps its own licence (LPPL, GPL, OFL, public
  domain...), stated in the file itself; see LICENSES.md.

You normally do not install it by hand: `pip install rockcompass` does.
"""


def _record_hash(data: bytes) -> str:
    digest = hashlib.sha256(data).digest()
    return "sha256=" + base64.urlsafe_b64encode(digest).rstrip(b"=").decode()


class _Wheel:
    """Write a wheel file by hand, keeping executable bits."""

    def __init__(self, path: Path, dist_info: str):
        self.zip = zipfile.ZipFile(path, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9)
        self.dist_info = dist_info
        self.records = []

    def add(self, name: str, data: bytes, executable: bool = False):
        info = zipfile.ZipInfo(name, date_time=(2026, 1, 1, 0, 0, 0))
        info.compress_type = zipfile.ZIP_DEFLATED
        info.external_attr = ((0o755 if executable else 0o644) | 0o100000) << 16
        self.zip.writestr(info, data)
        self.records.append((name, _record_hash(data), str(len(data))))

    def close(self):
        record_name = f"{self.dist_info}/RECORD"
        out = io.StringIO()
        writer = csv.writer(out, lineterminator="\n")
        for row in self.records:
            writer.writerow(row)
        writer.writerow((record_name, "", ""))
        info = zipfile.ZipInfo(record_name, date_time=(2026, 1, 1, 0, 0, 0))
        info.external_attr = (0o644 | 0o100000) << 16
        self.zip.writestr(info, out.getvalue())
        self.zip.close()


def cmd_tex(args) -> int:
    binary = Path(args.binary)
    cache = Path(args.cache)
    version = args.version
    tectonic = ".".join(version.split(".")[:3])
    name = "rockcompass_tex"
    dist_info = f"{name}-{version}.dist-info"
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    wheel_path = out / f"{name}-{version}-py3-none-{args.plat}.whl"
    wheel = _Wheel(wheel_path, dist_info)

    module = (TEX_SOURCE / name / "__init__.py").read_text(encoding="utf-8")
    module = module.replace("@VERSION@", version).replace("@TECTONIC_VERSION@", tectonic)
    wheel.add(f"{name}/__init__.py", module.encode())
    program = "tectonic.exe" if args.plat.startswith("win") else "tectonic"
    wheel.add(f"{name}/bin/{program}", binary.read_bytes(), executable=True)
    count = 0
    for path in sorted(cache.rglob("*")):
        if path.is_file():
            wheel.add(f"{name}/cache/{path.relative_to(cache).as_posix()}", path.read_bytes())
            count += 1
    licenses = (TEX_SOURCE / "LICENSES.md").read_text(encoding="utf-8")
    wheel.add(f"{name}/LICENSES.md", licenses.encode())
    wheel.add(f"{dist_info}/licenses/LICENSES.md", licenses.encode())
    tectonic_license = Path(args.tectonic_license).read_bytes()
    wheel.add(f"{name}/TECTONIC-LICENSE.txt", tectonic_license)
    wheel.add(f"{dist_info}/licenses/TECTONIC-LICENSE.txt", tectonic_license)

    description = TEX_DESCRIPTION.format(tectonic=tectonic)
    metadata = "\n".join([
        "Metadata-Version: 2.4",
        "Name: rockcompass-tex",
        f"Version: {version}",
        f"Summary: {TEX_SUMMARY}",
        "Author: Tony Winter (PerfectWin)",
        "License-Expression: MIT AND LPPL-1.3c AND GPL-2.0-or-later AND OFL-1.1",
        "License-File: LICENSES.md",
        "License-File: TECTONIC-LICENSE.txt",
        "Project-URL: Source, https://github.com/PerfectWin7777/rockcompass",
        "Project-URL: Tectonic, https://tectonic-typesetting.github.io",
        "Requires-Python: >=3.9",
        "Description-Content-Type: text/markdown",
        "",
        description,
    ])
    wheel.add(f"{dist_info}/METADATA", metadata.encode())
    wheel.add(f"{dist_info}/WHEEL", "\n".join([
        "Wheel-Version: 1.0",
        "Generator: rockcompass build_packages.py",
        "Root-Is-Purelib: false",
        *[f"Tag: py3-none-{tag}" for tag in args.plat.split(".")],
        "",
    ]).encode())
    wheel.add(f"{dist_info}/top_level.txt", b"rockcompass_tex\n")
    wheel.close()
    print(f"{wheel_path} ({wheel_path.stat().st_size / 1e6:.1f} MB, {count} LaTeX files)")
    return 0


def core_version() -> str:
    text = (ROOT / "src" / "rockcompass" / "__init__.py").read_text(encoding="utf-8")
    return re.search(r'__version__ = "([^"]+)"', text).group(1)


def cmd_meta(args) -> int:
    version = core_version()
    out = Path(args.out).resolve()
    out.mkdir(parents=True, exist_ok=True)
    template = (ROOT / "packaging" / "rockcompass" / "pyproject.toml.in").read_text(encoding="utf-8")
    pyproject = (template.replace("@VERSION@", version)
                 .replace("@TEX_VERSION@", args.tex_version)
                 .replace("@TEX_MARKER@", TEX_MARKER)
                 .replace("@TYPST@", typst_requirements()["typst"])
                 .replace("@TYPST_MARKER@", TYPST_MARKER)
                 .replace("@PYCLIPPER@", typst_requirements()["pyclipper"])
                 .replace("@CLIPPER_MARKER@", CLIPPER_MARKER))
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)
        (folder / "pyproject.toml").write_text(pyproject, encoding="utf-8")
        shutil.copy(ROOT / "README.md", folder / "README.md")
        shutil.copy(ROOT / "LICENSE", folder / "LICENSE")
        subprocess.run([sys.executable, "-m", "build", "--outdir", str(out), str(folder)], check=True)
    return 0


REPOSITORY = "https://github.com/PerfectWin7777/rockcompass"
RAW = "https://raw.githubusercontent.com/PerfectWin7777/rockcompass"


def pypi_readme(text: str, ref: str) -> str:
    """The README with links that work on PyPI.

    PyPI shows the README away from the repository: relative links and images
    would point nowhere, and headings get no anchors. Images are pointed to the
    raw files of ``ref``, other files and folders to their GitHub pages, and
    ``#anchor`` links to the README on GitHub.
    """

    def target(path: str) -> str:
        path, _, anchor = path.partition("#")
        local = ROOT / path
        if local.suffix.lower() in {".png", ".svg", ".jpg", ".jpeg", ".gif", ".webp"}:
            url = f"{RAW}/{ref}/{path}"
        else:
            kind = "tree" if local.is_dir() else "blob"
            url = f"{REPOSITORY}/{kind}/{ref}/{path.rstrip('/')}"
        return url + (f"#{anchor}" if anchor else "")

    def fix(link: str) -> str:
        if re.match(r"[a-z][a-z0-9+.-]*:", link):
            return link
        if link.startswith("#"):
            return f"{REPOSITORY}/blob/{ref}/README.md{link}"
        return target(link)

    text = re.sub(r"\]\(([^)\s]+)\)", lambda m: f"]({fix(m.group(1))})", text)
    return re.sub(r'(src|href)="([^"]+)"', lambda m: f'{m.group(1)}="{fix(m.group(2))}"', text)


def cmd_pypi_readme(args) -> int:
    readme = ROOT / "README.md"
    readme.write_text(pypi_readme(readme.read_text(encoding="utf-8"), args.ref), encoding="utf-8")
    print(f"README.md links now point to {args.ref}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    tex = sub.add_parser("tex", help="build one rockcompass-tex wheel")
    tex.add_argument("--binary", required=True, help="the Tectonic program")
    tex.add_argument("--cache", required=True, help="the filled Tectonic cache folder")
    tex.add_argument("--tectonic-license", required=True, help="Tectonic's LICENSE file")
    tex.add_argument("--plat", required=True, help="wheel platform tag(s), dot separated")
    tex.add_argument("--version", default=TEX_VERSION)
    tex.add_argument("--out", default="dist")
    tex.set_defaults(func=cmd_tex)
    meta = sub.add_parser("meta", help="build the rockcompass package (no code, only dependencies)")
    meta.add_argument("--tex-version", default=TEX_VERSION)
    meta.add_argument("--out", default="dist")
    meta.set_defaults(func=cmd_meta)
    readme = sub.add_parser("pypi-readme", help="rewrite README.md in place with links that work on PyPI")
    readme.add_argument("--ref", required=True, help="the commit or tag the links point to")
    readme.set_defaults(func=cmd_pypi_readme)
    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
