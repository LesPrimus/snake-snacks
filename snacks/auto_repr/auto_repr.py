"""Class decorator that adds a ``__repr__`` built from chosen attributes."""

from collections.abc import Callable, Iterable
from typing import Any


def format_arguments(*args: Any, **kwargs: Any) -> str:
    """Return a string representation of function call arguments.

    >>> format_arguments(1, 2, color="purple")
    "1, 2, color='purple'"
    """
    return ", ".join(
        [
            *(repr(arg) for arg in args),
            *(f"{name}={value!r}" for name, value in kwargs.items()),
        ]
    )


def make_repr(
    args: Iterable[str] = (), kwargs: Iterable[str] = ()
) -> Callable[[object], str]:
    """Return a ``__repr__`` method showing the given attributes."""
    args, kwargs = tuple(args), tuple(kwargs)

    def __repr__(self: object) -> str:
        arguments = format_arguments(
            *(getattr(self, name) for name in args),
            **{name: getattr(self, name) for name in kwargs},
        )
        return f"{type(self).__name__}({arguments})"

    return __repr__


def auto_repr[C: type](
    *, args: Iterable[str] = (), kwargs: Iterable[str] = ()
) -> Callable[[C], C]:
    raise NotImplementedError
