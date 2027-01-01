"""Steps that use an object defined further down are run after it."""

import re
from typing import Any, Iterable, List, Sequence, Tuple

from pydantic import BaseModel

_TEXTS = re.compile(r"(^|_)(label|labels|text|title|unit|color|fill|style|type|description|anchor)$")


def _strings(value: Any, own: bool = True) -> Iterable[str]:
    """The strings of a step that may name another object: everything but its texts and its own id."""
    if isinstance(value, BaseModel):
        for name in type(value).model_fields:
            if not _TEXTS.search(name) and not (own and name == "id"):
                yield from _strings(getattr(value, name), own=False)
    elif isinstance(value, str):
        yield value
    elif isinstance(value, dict):
        for item in value.values():
            yield from _strings(item, own=False)
    elif isinstance(value, (list, tuple)):
        for item in value:
            yield from _strings(item, own=False)


def _defined(step: Any) -> List[str]:
    """The names that a step gives: its id, and those of the points it makes."""
    out = [getattr(step, "id", None)]
    for attribute in ("ids", "names", "top_names"):
        value = getattr(step, attribute, None)
        out += value if isinstance(value, (list, tuple)) else []
    return [name for name in out if isinstance(name, str)]


def ordered(steps: Sequence[Any]) -> List[Tuple[int, Any]]:
    """``(rank from 1, step)`` in the order to run them: the given one, but each object after those it refers to."""
    where = {}
    for i, step in enumerate(steps):
        for name in _defined(step):
            where.setdefault(name, i)
    for i, step in enumerate(steps):                 # the apex of a pyramid is a point of the figure, or a new one
        name = getattr(step, "apex", None)
        if isinstance(name, str):
            where.setdefault(name, i)
    out: List[Tuple[int, Any]] = []
    state = [0] * len(steps)                       # 0 not seen, 1 being placed, 2 placed

    def place(i: int) -> None:
        state[i] = 1
        for name in _strings(steps[i]):
            j = where.get(name)
            if j is not None and not state[j]:     # a step already being placed is a loop: left as it is
                place(j)
        state[i] = 2
        out.append((i + 1, steps[i]))

    for i in range(len(steps)):
        if not state[i]:
            place(i)
    return out
