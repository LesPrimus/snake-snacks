"""Class decorator that adds a ``__repr__`` built from chosen attributes."""

from collections.abc import Callable, Iterable


class AutoRepr:
    def __init__(self, *, args: Iterable[str] = (), kwargs: Iterable[str] = ()) -> None:
        self._args = tuple(args)
        self._kwargs = tuple(kwargs)

    def __call__[T](self, cls: type[T]) -> type[T]:
        cls.__repr__ = self._make_repr()  # ty: ignore[invalid-assignment]
        return cls

    @staticmethod
    def _format_args(*args, **kwargs) -> str:
        return ", ".join(
            [
                *(repr(arg) for arg in args),
                *(f"{key}={value!r}" for key, value in kwargs.items()),
            ]
        )

    def _make_repr(self) -> Callable[[object], str]:
        def __repr__(instance: object) -> str:
            args = (getattr(instance, name) for name in self._args)
            kwargs = {name: getattr(instance, name) for name in self._kwargs}
            arguments = self._format_args(*args, **kwargs)
            return f"{type(instance).__name__}({arguments})"

        return __repr__


auto_repr = AutoRepr
