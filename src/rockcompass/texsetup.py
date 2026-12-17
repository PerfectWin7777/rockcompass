"""Find, check and install the LaTeX that RockCompass needs.

RockCompass renders figures with one of three kinds of LaTeX:

* a TeX distribution already on the machine (TeX Live, MacTeX, TinyTeX or
  MiKTeX), used through ``pdflatex`` or ``lualatex``;
* the Tectonic program shipped by the ``rockcompass-tex`` package, which
  ``pip install rockcompass`` installs, with the LaTeX packages already
  downloaded;
* a Tectonic program that ``rockcompass setup --install`` downloaded into the
  RockCompass data folder, or one found on the PATH.

:func:`inspect` reports what is there, :func:`plan` says what
``rockcompass setup --install`` would do, and :func:`install` does it.
"""

import hashlib
import importlib.util
import io
import os
import platform
import re
import shutil
import stat
import subprocess
import sys
import tarfile
import urllib.request
import zipfile
from dataclasses import dataclass, field
from functools import lru_cache
from pathlib import Path
from typing import Callable, Dict, List, Optional, Tuple

from .errors import RockCompassError

#: Tectonic release that ``rockcompass setup --install`` downloads.
TECTONIC_VERSION = "0.17.0"

_RELEASE_URL = (
    "https://github.com/tectonic-typesetting/tectonic/releases/download/"
    "tectonic%40{version}/{asset}"
)

#: (system, machine) -> (asset name, SHA-256). Only these files are accepted.
TECTONIC_ASSETS: Dict[Tuple[str, str], Tuple[str, str]] = {
    ("linux", "x86_64"): (
        "tectonic-0.17.0-x86_64-unknown-linux-musl.tar.gz",
        "8533d07f9ccbd7a65824b9e0459041bca34af1eb33daba48f59215593753a3b7",
    ),
    ("linux", "aarch64"): (
        "tectonic-0.17.0-aarch64-unknown-linux-musl.tar.gz",
        "b10954a95404f3ab2328d2fa59a5ebab8e657f893fab096f98be8db7c0c979b8",
    ),
    ("darwin", "x86_64"): (
        "tectonic-0.17.0-x86_64-apple-darwin.tar.gz",
        "7c90ef5b6ddb1eb1937e4337add5237b79338e4b9676459fa91187d24d6cdf80",
    ),
    ("darwin", "aarch64"): (
        "tectonic-0.17.0-aarch64-apple-darwin.tar.gz",
        "a3f1cac7c5678f01661a92212f58480ae3b0634115d880dbc59e2953ded45667",
    ),
    ("windows", "x86_64"): (
        "tectonic-0.17.0-x86_64-pc-windows-msvc.zip",
        "f61ce51f0b0ade1015b7de7ef368541c5424e9756ecbd0d7af97d6d48030845f",
    ),
}

#: LaTeX files that the preamble loads, checked with kpsewhich.
REQUIRED_FILES = (
    "standalone.cls",
    "lmodern.sty",
    "amsmath.sty",
    "amssymb.sty",
    "tikz.sty",
    "pgfplots.sty",
    "circuitikz.sty",
    "chemfig.sty",
    "mhchem.sty",
    "tkz-base.sty",
    "tkz-tab.sty",
    "tkz-euclide.sty",
    "tkz-graph.sty",
    "tikz-3dplot.sty",
    "tabularx.sty",
    "booktabs.sty",
    "colortbl.sty",
    "caption.sty",
    "float.sty",
)

#: Commands that install everything the preamble needs, for systems whose
#: TeX Live is managed by the system package manager instead of tlmgr.
SYSTEM_PACKAGE_COMMANDS = {
    "apt": "sudo apt install texlive-latex-extra texlive-pictures texlive-science "
           "texlive-plain-generic lmodern",
    "dnf": "sudo dnf install texlive-scheme-medium texlive-tkz-tab texlive-circuitikz "
           "texlive-chemfig",
    "pacman": "sudo pacman -S texlive-latexextra texlive-pictures texlive-science",
}


# --------------------------------------------------------------- locations


def data_dir() -> Path:
    """Folder where RockCompass keeps the Tectonic it installed and its cache.

    ``ROCKCOMPASS_HOME`` overrides it. Removing this folder undoes
    ``rockcompass setup --install``.
    """
    custom = os.environ.get("ROCKCOMPASS_HOME")
    if custom:
        return Path(custom)
    home = Path.home()
    if sys.platform == "win32":
        return Path(os.environ.get("LOCALAPPDATA") or home / "AppData" / "Local") / "rockcompass"
    if sys.platform == "darwin":
        return home / "Library" / "Application Support" / "rockcompass"
    return Path(os.environ.get("XDG_DATA_HOME") or home / ".local" / "share") / "rockcompass"


def _exe(name: str) -> str:
    return name + ".exe" if sys.platform == "win32" else name


def installed_tectonic() -> Optional[Path]:
    """The Tectonic that ``rockcompass setup --install`` downloaded, if any."""
    path = data_dir() / "tectonic" / _exe("tectonic")
    return path if path.is_file() else None


def installed_tectonic_cache() -> Path:
    return data_dir() / "tectonic-cache"


def bundled_tex():
    """The ``rockcompass_tex`` module when the rockcompass-tex package is installed."""
    try:
        import rockcompass_tex  # type: ignore[import-not-found]
    except ImportError:
        return None
    return rockcompass_tex


def bundled_tectonic() -> Optional[Path]:
    """The Tectonic shipped by rockcompass-tex, if installed for this system."""
    module = bundled_tex()
    if module is None:
        return None
    try:
        path = Path(module.tectonic_path())
    except Exception:  # a broken install must not stop the rest
        return None
    if not path.is_file():
        return None
    if sys.platform != "win32" and not os.access(path, os.X_OK):
        try:
            path.chmod(path.stat().st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)
        except OSError:
            return None
    return path


def tectonic_candidates() -> List[Path]:
    """Every Tectonic RockCompass can use, best first."""
    found = []
    for path in (bundled_tectonic(), installed_tectonic()):
        if path is not None:
            found.append(path)
    on_path = shutil.which("tectonic")
    if on_path:
        found.append(Path(on_path))
    return found


def tectonic_environment(executable: str) -> Optional[Dict[str, str]]:
    """Environment for running a Tectonic that RockCompass manages.

    The Tectonic shipped by rockcompass-tex and the one installed by
    ``rockcompass setup --install`` keep their LaTeX packages in their own
    cache folder. A Tectonic found on the PATH uses its usual cache, so
    ``None`` is returned for it.
    """
    path = Path(executable)
    bundled = bundled_tectonic()
    if bundled is not None and _same_file(path, bundled):
        return dict(os.environ, TECTONIC_CACHE_DIR=str(bundled_cache_for_use()))
    installed = installed_tectonic()
    if installed is not None and _same_file(path, installed):
        return dict(os.environ, TECTONIC_CACHE_DIR=str(installed_tectonic_cache()))
    return None


def is_bundled_tectonic(executable: str) -> bool:
    """True for the Tectonic shipped by rockcompass-tex, whose cache already
    holds every LaTeX file RockCompass uses."""
    bundled = bundled_tectonic()
    return bundled is not None and _same_file(Path(executable), bundled)


def bundled_cache_for_use() -> Path:
    """The cache folder that the bundled Tectonic is pointed at."""
    module = bundled_tex()
    return Path(module.cache_path())


def _same_file(a: Path, b: Path) -> bool:
    try:
        return a.resolve() == b.resolve()
    except OSError:
        return str(a) == str(b)


# --------------------------------------------------------------- inspection


@dataclass
class Report:
    """What RockCompass found on this machine."""

    pdflatex: Optional[str] = None
    lualatex: Optional[str] = None
    distribution: Optional[str] = None  # "TeX Live", "MiKTeX" or None
    tlmgr: Optional[str] = None
    missing_files: Optional[List[str]] = None  # None when it could not be checked
    bundled_tectonic: Optional[str] = None
    installed_tectonic: Optional[str] = None
    path_tectonic: Optional[str] = None
    dvisvgm: Optional[str] = None
    pdftocairo: Optional[str] = None
    mcp: bool = False
    notes: List[str] = field(default_factory=list)

    @property
    def tex_engine(self) -> Optional[str]:
        return self.pdflatex or self.lualatex

    @property
    def tectonic(self) -> Optional[str]:
        return self.bundled_tectonic or self.installed_tectonic or self.path_tectonic

    @property
    def can_render(self) -> bool:
        if self.tex_engine and not self.missing_files:
            return True
        return self.tectonic is not None

    @property
    def engine(self) -> Optional[str]:
        """The engine RockCompass will use by default."""
        if self.tex_engine and not self.missing_files:
            return self.tex_engine
        return self.tectonic or self.tex_engine


@lru_cache(maxsize=8)
def distribution_of(engine: str) -> Optional[str]:
    """``"MiKTeX"`` or ``"TeX Live"`` from the engine's version banner."""
    try:
        result = subprocess.run(
            [engine, "--version"], capture_output=True, text=True, timeout=30, check=False
        )
    except (OSError, subprocess.SubprocessError):
        return None
    banner = result.stdout + result.stderr
    if "MiKTeX" in banner:
        return "MiKTeX"
    if "TeX Live" in banner:
        return "TeX Live"
    return None


def missing_latex_files(kpsewhich: Optional[str] = None) -> Optional[List[str]]:
    """The files of :data:`REQUIRED_FILES` that kpsewhich cannot find.

    Returns ``None`` when kpsewhich is not available.
    """
    kpsewhich = kpsewhich or shutil.which("kpsewhich")
    if not kpsewhich:
        return None
    missing = []
    for name in REQUIRED_FILES:
        try:
            result = subprocess.run(
                [kpsewhich, name], capture_output=True, text=True, timeout=30, check=False
            )
        except (OSError, subprocess.SubprocessError):
            return None
        if not result.stdout.strip():
            missing.append(name)
    return missing


def inspect() -> Report:
    """Look at the LaTeX installed on this machine."""
    report = Report(
        pdflatex=shutil.which("pdflatex"),
        lualatex=shutil.which("lualatex"),
        tlmgr=shutil.which("tlmgr"),
        dvisvgm=shutil.which("dvisvgm"),
        pdftocairo=shutil.which("pdftocairo"),
    )
    if report.tex_engine:
        report.distribution = distribution_of(report.tex_engine)
        report.missing_files = missing_latex_files()
    bundled = bundled_tectonic()
    report.bundled_tectonic = str(bundled) if bundled else None
    if bundled_tex() is not None and bundled is None:
        report.notes.append(
            "rockcompass-tex is installed but has no Tectonic for this system."
        )
    installed = installed_tectonic()
    report.installed_tectonic = str(installed) if installed else None
    report.path_tectonic = shutil.which("tectonic")
    report.mcp = importlib.util.find_spec("mcp") is not None
    return report


# --------------------------------------------------------------- planning


@dataclass
class Step:
    """One thing ``rockcompass setup --install`` would do."""

    kind: str  # "nothing", "tectonic", "tlmgr", "miktex", "manual"
    text: str
    files: List[str] = field(default_factory=list)


def _system_package_manager() -> Optional[str]:
    for tool in ("apt", "dnf", "pacman"):
        if shutil.which(tool):
            return tool
    return None


def plan(report: Report, prefer: Optional[str] = None) -> Step:
    """Decide what ``rockcompass setup --install`` should do.

    Args:
        prefer: ``"tectonic"`` to install Tectonic even when a TeX
            distribution is there, ``"tex"`` to complete the TeX
            distribution, or ``None`` to choose.
    """
    if prefer not in (None, "tectonic", "tex"):
        raise RockCompassError("prefer must be 'tectonic' or 'tex'.")

    if prefer != "tectonic" and report.tex_engine:
        missing = report.missing_files
        if missing == []:
            name = report.distribution or "Your LaTeX"
            return Step("nothing", f"{name} has every package RockCompass needs.")
        listed = ": " + ", ".join(missing) if missing else ""
        if report.distribution == "MiKTeX":
            return Step("miktex", f"Let MiKTeX install the missing LaTeX packages{listed}.", missing or [])
        if report.tlmgr and _tlmgr_usable(report.tlmgr):
            return Step("tlmgr", f"Install the missing LaTeX packages with tlmgr{listed}.", missing or [])
        if prefer == "tex" or not _can_install_tectonic():
            text = "Your TeX distribution is missing" + (listed or " some packages") + "."
            command = SYSTEM_PACKAGE_COMMANDS.get(_system_package_manager() or "")
            if command:
                text += " Install them with:\n  " + command
            else:
                text += " Install them with your TeX distribution's package manager."
            return Step("manual", text, missing or [])
    elif prefer == "tex":
        return Step(
            "manual",
            "No TeX distribution found. Install TeX Live, MacTeX, TinyTeX or MiKTeX, "
            "or run `rockcompass setup --install` to use Tectonic instead.",
        )

    if report.bundled_tectonic:
        return Step("nothing", "RockCompass will use the Tectonic of rockcompass-tex.")
    if report.installed_tectonic:
        return Step("nothing", "RockCompass will use the Tectonic it installed.")
    if report.path_tectonic and prefer != "tectonic":
        return Step(
            "nothing",
            "RockCompass will use the Tectonic on your PATH; it downloads the LaTeX "
            "packages it needs the first time.",
        )
    return _tectonic_step()


def _can_install_tectonic() -> bool:
    return _platform_key() in TECTONIC_ASSETS


def _tectonic_step() -> Step:
    key = _platform_key()
    if key not in TECTONIC_ASSETS:
        return Step(
            "manual",
            f"No Tectonic build for {key[0]} {key[1]}. Install TeX Live or MiKTeX instead.",
        )
    asset, _ = TECTONIC_ASSETS[key]
    return Step(
        "tectonic",
        f"Download Tectonic {TECTONIC_VERSION} ({asset}) into {data_dir()}, "
        "then download the LaTeX packages RockCompass uses (about 50 MB).",
    )


def _platform_key() -> Tuple[str, str]:
    system = sys.platform
    if system.startswith("linux"):
        system = "linux"
    elif system == "win32":
        system = "windows"
    machine = platform.machine().lower()
    if machine in ("amd64", "x86_64", "x64"):
        machine = "x86_64"
    elif machine in ("arm64", "aarch64"):
        machine = "aarch64"
    return system, machine


def _tlmgr_usable(tlmgr: str) -> bool:
    """False for distributions whose tlmgr cannot install (Debian, Fedora...)."""
    try:
        result = subprocess.run(
            [tlmgr, "--version"], capture_output=True, text=True, timeout=60, check=False
        )
    except (OSError, subprocess.SubprocessError):
        return False
    return result.returncode == 0


# --------------------------------------------------------------- installing

Echo = Callable[[str], None]


def install(step: Step, echo: Echo = print) -> bool:
    """Carry out a step from :func:`plan`. Returns True when it worked."""
    if step.kind == "nothing":
        echo(step.text)
        return True
    if step.kind == "manual":
        echo(step.text)
        return False
    if step.kind == "tectonic":
        path = install_tectonic(echo)
        warm_up(str(path), echo)
        return True
    if step.kind == "tlmgr":
        return install_with_tlmgr(echo)
    if step.kind == "miktex":
        return install_with_miktex(echo)
    raise RockCompassError(f"Unknown step {step.kind!r}.")


def install_tectonic(echo: Echo = print, opener=urllib.request.urlopen) -> Path:
    """Download Tectonic, check its SHA-256 and put it in the data folder."""
    key = _platform_key()
    if key not in TECTONIC_ASSETS:
        raise RockCompassError(f"No Tectonic build for {key[0]} {key[1]}.")
    asset, expected = TECTONIC_ASSETS[key]
    url = _RELEASE_URL.format(version=TECTONIC_VERSION, asset=asset)
    echo(f"Downloading {url}")
    try:
        with opener(url, timeout=120) as response:
            payload = response.read()
    except OSError as exc:
        raise RockCompassError(f"Could not download Tectonic: {exc}") from exc
    digest = hashlib.sha256(payload).hexdigest()
    if digest != expected:
        raise RockCompassError(
            f"The downloaded Tectonic does not match the expected checksum "
            f"(got {digest}). Nothing was installed."
        )
    program = _extract_program(asset, payload)
    target_dir = data_dir() / "tectonic"
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / _exe("tectonic")
    partial = target.with_name(target.name + ".part")
    partial.write_bytes(program)
    if sys.platform != "win32":
        partial.chmod(0o755)
    os.replace(partial, target)
    echo(f"Installed Tectonic {TECTONIC_VERSION} in {target}")
    return target


def _extract_program(asset: str, payload: bytes) -> bytes:
    wanted = ("tectonic.exe",) if asset.endswith(".zip") else ("tectonic",)
    if asset.endswith(".zip"):
        with zipfile.ZipFile(io.BytesIO(payload)) as archive:
            for name in archive.namelist():
                if name.rsplit("/", 1)[-1] in wanted:
                    return archive.read(name)
    else:
        with tarfile.open(fileobj=io.BytesIO(payload), mode="r:gz") as archive:
            for member in archive.getmembers():
                if member.isfile() and member.name.rsplit("/", 1)[-1] in wanted:
                    handle = archive.extractfile(member)
                    if handle is not None:
                        return handle.read()
    raise RockCompassError(f"No Tectonic program found in {asset}.")


#: Documents compiled once so that every LaTeX file RockCompass uses is
#: downloaded (Tectonic) or installed (MiKTeX) ahead of time.
WARM_UP_BODIES = (
    r"\begin{tikzpicture}\draw (0,0) -- (1,1) node[right] {$x^2$};\end{tikzpicture}",
    r"""\begin{tikzpicture}
\node[align=left] at (0,0) {
  {\tiny a} {\scriptsize a} {\footnotesize a} {\small a} {\large a} {\Large a}
  {\LARGE a} {\huge a} {\Huge a}\\
  \textbf{bold} \textit{italic} \textsl{slanted} \textsc{Caps} \texttt{mono}
  \textsf{sans} \textbf{\textit{bi}} \textsf{\textbf{sb}}\\
  $\alpha\Delta\int_0^1 f\,dx \sum \frac{1}{n^2} \sqrt[3]{x} \mathbb{R}
  \mathcal{C} \boldsymbol{v} \vec{u} \overrightarrow{AB} \leqslant \infty$
  {\Large $\mathbf{F}=m\mathbf{a}$} \'e \`a \^o \c{c} \oe{} \ss{}
};
\end{tikzpicture}""",
)


def warm_up(engine: str, echo: Echo = print, extra_args: Tuple[str, ...] = ()) -> None:
    """Compile the warm-up documents so the needed LaTeX files are fetched."""
    from .render.latex import compile_pdf

    echo("Fetching the LaTeX packages RockCompass uses (the first time takes a minute or two)...")
    for body in WARM_UP_BODIES:
        compile_pdf(body, engine=engine, timeout=900)
    echo("LaTeX is ready.")


_NOT_FOUND = re.compile(r"File `([^']+)' not found")


def install_with_tlmgr(echo: Echo = print, max_rounds: int = 40) -> bool:
    """Install missing packages with tlmgr, finding each from the missing file."""
    tlmgr = shutil.which("tlmgr")
    if not tlmgr:
        echo("tlmgr not found.")
        return False
    from .errors import CompileError
    from .render.latex import compile_pdf

    installed: List[str] = []
    for _ in range(max_rounds):
        missing = None
        try:
            for body in WARM_UP_BODIES:
                compile_pdf(body, timeout=300)
        except CompileError as exc:
            match = _NOT_FOUND.search(exc.log or "")
            if not match:
                echo("LaTeX failed for another reason than a missing file:\n" + (exc.log or str(exc)))
                return False
            missing = match.group(1)
        if missing is None:
            if installed:
                echo("Installed: " + ", ".join(installed))
            echo("LaTeX is ready.")
            return True
        package = _tlmgr_package_for(tlmgr, missing)
        if not package or package in installed:
            echo(f"Could not find which TeX Live package provides {missing}.")
            return False
        echo(f"{missing} is missing: installing the TeX Live package {package}")
        result = subprocess.run([tlmgr, "install", package], capture_output=True, text=True, check=False)
        if result.returncode != 0:
            output = (result.stdout + result.stderr).strip()
            echo(output[-800:])
            if "permission" in output.lower() or "not writable" in output.lower():
                echo(f"Run it with administrator rights: sudo tlmgr install {package}")
            return False
        installed.append(package)
    echo("Stopped after too many rounds.")
    return False


def _tlmgr_package_for(tlmgr: str, filename: str) -> Optional[str]:
    result = subprocess.run(
        [tlmgr, "search", "--global", "--file", "/" + filename],
        capture_output=True, text=True, check=False, timeout=600,
    )
    for line in result.stdout.splitlines():
        line = line.strip()
        if line.endswith(":") and " " not in line:
            return line[:-1].split(".")[0]
    return None


def install_with_miktex(echo: Echo = print) -> bool:
    """Let MiKTeX install what is missing while compiling the warm-up documents."""
    engine = shutil.which("pdflatex")
    if not engine:
        echo("pdflatex not found.")
        return False
    from .errors import CompileError
    from .render.latex import compile_pdf

    try:
        for body in WARM_UP_BODIES:
            compile_pdf(body, engine=engine, timeout=1800, extra_args=("-enable-installer",))
    except CompileError as exc:
        echo("MiKTeX could not install everything:\n" + (exc.log or str(exc)))
        echo("Open the MiKTeX Console and install the missing packages, or allow "
             "MiKTeX to install missing packages automatically.")
        return False
    echo("LaTeX is ready.")
    return True
