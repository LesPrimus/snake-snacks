"""Split an iterable into lists of a fixed size."""

from collections.abc import Iterable, Iterator


def chunked[T](
    iterable: Iterable[T], n: int, *, strict: bool = False
) -> Iterator[list[T]]:
    raise NotImplementedError
