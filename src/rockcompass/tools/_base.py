"""The base class every figure tool derives from."""

import json
from pathlib import Path
from typing import Any, ClassVar, Dict, List, Mapping, Tuple, Type, Union

from pydantic import BaseModel, ConfigDict, ValidationError

from ..errors import SpecError


class Spec(BaseModel):
    """Base class of tool specifications.

    Unknown fields are rejected: a typo in a field name is reported instead of
    being silently ignored.
    """

    model_config = ConfigDict(extra="forbid")


def format_validation_error(tool: str, error: ValidationError) -> str:
    """Turn a pydantic error into a short list that names every problem."""
    lines = [f"Invalid specification for the '{tool}' tool ({error.error_count()} problem(s)):"]
    for item in error.errors():
        location = ".".join(str(part) for part in item.get("loc", ())) or "(root)"
        message = item.get("msg", "invalid value")
        message = message.removeprefix("Value error, ")
        lines.append(f"- {location}: {message}")
    return "\n".join(lines)


class BaseTool:
    """A figure tool: a validated specification in, a LaTeX figure body out.

    Subclasses set :attr:`name`, :attr:`spec_model` and :attr:`summary`, and
    implement :meth:`to_tikz`. They may override :meth:`facts` to return
    values computed from the specification.
    """

    #: Canonical name, used by :func:`rockcompass.draw`.
    name: ClassVar[str] = ""
    #: Other accepted names.
    aliases: ClassVar[Tuple[str, ...]] = ()
    #: One-line description shown by ``rockcompass list``.
    summary: ClassVar[str] = ""
    #: The pydantic model that validates a specification.
    spec_model: ClassVar[Type[Spec]]
    #: Subject area, used to group tools in listings.
    domain: ClassVar[str] = "general"

    # -- specification -------------------------------------------------
    def validate(self, spec: Union[Mapping[str, Any], str, BaseModel]) -> Spec:
        """Validate a specification given as a dict, a JSON string or a model.

        Raises:
            SpecError: the specification does not match the schema.
        """
        if isinstance(spec, self.spec_model):
            return spec
        if isinstance(spec, BaseModel):
            spec = spec.model_dump()
        try:
            if isinstance(spec, (str, bytes)):
                return self.spec_model.model_validate_json(spec)
            return self.spec_model.model_validate(spec)
        except ValidationError as exc:
            raise SpecError(format_validation_error(self.name, exc)) from None

    def json_schema(self) -> Dict[str, Any]:
        """The JSON Schema of the specification."""
        return self.spec_model.model_json_schema()

    # -- output ----------------------------------------------------------
    def to_tikz(self, spec: Any) -> str:
        """Return the LaTeX body of the figure for a validated specification."""
        raise NotImplementedError

    def facts(self, spec: Any) -> Dict[str, Any]:
        """Values computed from the specification (none by default)."""
        return {}

    # -- documentation -------------------------------------------------
    @classmethod
    def folder(cls) -> Path:
        """The folder holding the tool's guide and examples."""
        import inspect

        return Path(inspect.getfile(cls)).parent

    def guide(self) -> str:
        """The tool's guide, written for people and for language models."""
        path = self.folder() / "guide.md"
        return path.read_text(encoding="utf-8") if path.exists() else ""

    def examples(self) -> Dict[str, Dict[str, Any]]:
        """The tool's example specifications, by name."""
        folder = self.folder() / "examples"
        if not folder.is_dir():
            return {}
        return {
            path.stem: json.loads(path.read_text(encoding="utf-8"))
            for path in sorted(folder.glob("*.json"))
        }

    def example_names(self) -> List[str]:
        return list(self.examples())

    def __repr__(self) -> str:
        return f"<{type(self).__name__} name={self.name!r}>"
