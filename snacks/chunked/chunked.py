"""Split an iterable into lists of a fixed size."""

from collections.abc import Iterable, Iterator
from itertools import islice


def chunked[T](
    iterable: Iterable[T], n: int, *, strict: bool = False
) -> Iterator[list[T]]:
    if n < 1:
        raise ValueError("n must be >= 1")
    return _chunked(iter(iterable), n, strict=strict)


def _chunked[T](it: Iterator[T], n: int, strict: bool) -> Iterator[list[T]]:
    while batch := list(islice(it, n)):
        if strict and len(batch) < n:
            raise ValueError(f"last chunk has {len(batch)} items, expected {n}")
        yield batch
