"""The registry of figure tools."""

from typing import Dict, List, Type

from .errors import ToolNotFoundError
from .tools._base import BaseTool

_TOOLS: Dict[str, BaseTool] = {}
_ALIASES: Dict[str, str] = {}


def _key(name: str) -> str:
    return name.strip().lower().replace("-", "_").replace(" ", "_")


def register(cls: Type[BaseTool]) -> Type[BaseTool]:
    """Class decorator that adds a tool to the registry."""
    if not cls.name:
        raise ValueError(f"{cls.__name__} has no name")
    tool = cls()
    key = _key(cls.name)
    if key in _TOOLS and type(_TOOLS[key]) is not cls:
        raise ValueError(f"A tool named '{cls.name}' is already registered")
    _TOOLS[key] = tool
    for alias in cls.aliases:
        _ALIASES[_key(alias)] = key
    return cls


def _load_builtin_tools() -> None:
    from .tools import load_builtin

    load_builtin()


def get_tool(name: str) -> BaseTool:
    """Return the tool registered under a name or an alias.

    Raises:
        ToolNotFoundError: no tool has that name.
    """
    _load_builtin_tools()
    key = _key(name)
    key = _ALIASES.get(key, key)
    if key not in _TOOLS:
        known = ", ".join(sorted(_TOOLS))
        raise ToolNotFoundError(f"Unknown tool '{name}'. Available tools: {known}.")
    return _TOOLS[key]


def list_tools() -> List[str]:
    """Names of every registered tool, sorted."""
    _load_builtin_tools()
    return sorted(_TOOLS)


def all_tools() -> List[BaseTool]:
    """Every registered tool, sorted by name."""
    return [_TOOLS[name] for name in list_tools()]
