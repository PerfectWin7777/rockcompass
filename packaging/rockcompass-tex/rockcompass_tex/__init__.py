"""Tectonic and the LaTeX packages RockCompass uses, ready to work offline.

This package is installed by ``pip install rockcompass``. It holds:

* ``bin/``: the Tectonic program (https://tectonic-typesetting.github.io),
  a complete LaTeX engine in one file, MIT licence;
* ``cache/``: the LaTeX files RockCompass uses, already downloaded from the
  Tectonic bundle (TeX Live), so the first figure needs no network.

RockCompass finds it by itself; nothing needs to be configured.
"""

import os
import sys
from pathlib import Path

__version__ = "@VERSION@"

#: Version of the Tectonic program in ``bin/``.
TECTONIC_VERSION = "@TECTONIC_VERSION@"

_HERE = Path(__file__).resolve().parent


def tectonic_path() -> str:
    """Path of the Tectonic program."""
    name = "tectonic.exe" if sys.platform == "win32" else "tectonic"
    return str(_HERE / "bin" / name)


def bundled_cache_path() -> str:
    """Folder of the LaTeX files shipped with this package (read only)."""
    return str(_HERE / "cache")


def cache_path() -> str:
    """Cache folder Tectonic should use.

    ``ROCKCOMPASS_TEX_CACHE`` overrides it. Otherwise it is the shipped
    folder when it can be written to, or a copy of it in the user's cache
    folder, made once, when the package was installed for all users.
    """
    custom = os.environ.get("ROCKCOMPASS_TEX_CACHE")
    if custom:
        return custom
    shipped = Path(bundled_cache_path())
    if os.access(shipped, os.W_OK):
        return str(shipped)
    return str(_user_copy(shipped))


def _user_cache_root() -> Path:
    home = Path.home()
    if sys.platform == "win32":
        return Path(os.environ.get("LOCALAPPDATA") or home / "AppData" / "Local") / "rockcompass"
    if sys.platform == "darwin":
        return home / "Library" / "Caches" / "rockcompass"
    return Path(os.environ.get("XDG_CACHE_HOME") or home / ".cache") / "rockcompass"


def _user_copy(shipped: Path) -> Path:
    import shutil

    target = _user_cache_root() / f"tex-cache-{__version__}"
    done = target / ".complete"
    if done.exists():
        return target
    partial = target.with_name(target.name + f".part-{os.getpid()}")
    shutil.rmtree(partial, ignore_errors=True)
    shutil.copytree(shipped, partial)
    if target.exists() and not (target / ".complete").exists():
        # left over by a copy that was interrupted
        shutil.rmtree(target, ignore_errors=True)
    try:
        os.replace(partial, target)
    except OSError:  # another process finished first
        shutil.rmtree(partial, ignore_errors=True)
    (target / ".complete").touch()
    return target
