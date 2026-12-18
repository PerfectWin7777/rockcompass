"""Exceptions raised by RockCompass."""


class RockCompassError(Exception):
    """Base class of every RockCompass error."""


class ToolNotFoundError(RockCompassError, KeyError):
    """No registered tool has the requested name or alias."""

    def __str__(self) -> str:  # KeyError would quote the message
        return str(self.args[0]) if self.args else "tool not found"


class SpecError(RockCompassError, ValueError):
    """The specification does not match the tool's schema.

    The message lists every problem found, so that a person or a language model
    can fix the specification in a single pass.
    """


class OutputFormatError(RockCompassError, ValueError):
    """The output file has an extension RockCompass cannot write."""


class LatexNotFoundError(RockCompassError, FileNotFoundError):
    """No LaTeX engine (pdflatex or lualatex) was found on the PATH."""


class CompileError(RockCompassError, RuntimeError):
    """LaTeX ran but did not produce a usable figure.

    Attributes:
        log: the end of the LaTeX log, where the cause is usually stated.
        source: the full LaTeX document that failed.
    """

    def __init__(self, message: str, log: str = "", source: str = "") -> None:
        super().__init__(message)
        self.log = log
        self.source = source

    def __str__(self) -> str:
        base = super().__str__()
        return f"{base}\n--- LaTeX log (end) ---\n{self.log}" if self.log else base


class TypstNotFoundError(RockCompassError, ImportError):
    """The Typst engine was asked for but the ``typst`` package is not installed."""


class TypstCompileError(CompileError):
    """Typst ran but refused the figure's document."""

    def __str__(self) -> str:
        return RockCompassError.__str__(self)


class RockCompassWarning(UserWarning):
    """A figure was drawn, but not quite as asked (for example, by another engine)."""
