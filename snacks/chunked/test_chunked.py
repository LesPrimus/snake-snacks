from collections.abc import Iterator
from itertools import count

import pytest
from chunked import chunked


class CountingIterator:
    """Iterator over ``0, 1, 2, ...`` that records how many items were taken.

    It fails loudly instead of running forever if ``chunked`` reads too far.
    """

    def __init__(self, limit: int = 1_000) -> None:
        self.taken = 0
        self.limit = limit

    def __iter__(self) -> Iterator[int]:
        return self

    def __next__(self) -> int:
        if self.taken >= self.limit:
            raise AssertionError(
                f"chunked read {self.limit} items: it is not lazy enough"
            )
        self.taken += 1
        return self.taken - 1


class TestBase:
    def test_even_split(self):
        assert list(chunked([1, 2, 3, 4, 5, 6], 2)) == [[1, 2], [3, 4], [5, 6]]

    def test_uneven_split(self):
        assert list(chunked([1, 2, 3, 4, 5], 2)) == [[1, 2], [3, 4], [5]]

    def test_chunk_size_one(self):
        assert list(chunked([1, 2, 3], 1)) == [[1], [2], [3]]

    def test_chunk_size_larger_than_input(self):
        assert list(chunked([1, 2, 3], 10)) == [[1, 2, 3]]

    def test_empty_iterable(self):
        assert list(chunked([], 3)) == []

    def test_string(self):
        assert list(chunked("abcdef", 3)) == [["a", "b", "c"], ["d", "e", "f"]]

    def test_range(self):
        assert list(chunked(range(7), 3)) == [[0, 1, 2], [3, 4, 5], [6]]

    def test_tuple_input_gives_list_chunks(self):
        chunks = list(chunked((1, 2, 3), 2))
        assert chunks == [[1, 2], [3]]
        assert all(type(chunk) is list for chunk in chunks)

    def test_returns_an_iterator(self):
        chunks = chunked([1, 2, 3], 2)
        assert iter(chunks) is chunks
        assert next(chunks) == [1, 2]

    def test_does_not_modify_input(self):
        items = [1, 2, 3, 4, 5]
        list(chunked(items, 2))
        assert items == [1, 2, 3, 4, 5]

    @pytest.mark.parametrize("n", [0, -1, -10])
    def test_invalid_size_raises_value_error(self, n):
        with pytest.raises(ValueError):
            list(chunked([1, 2, 3], n))


class TestBonus1:
    def test_generator(self):
        squares = (x * x for x in range(5))
        assert list(chunked(squares, 2)) == [[0, 1], [4, 9], [16]]

    def test_infinite_iterable(self):
        chunks = chunked(count(), 3)
        assert next(chunks) == [0, 1, 2]
        assert next(chunks) == [3, 4, 5]
        assert next(chunks) == [6, 7, 8]

    def test_nothing_read_before_first_chunk_requested(self):
        source = CountingIterator()
        chunked(source, 3)
        assert source.taken == 0

    def test_reads_only_what_each_chunk_needs(self):
        source = CountingIterator()
        chunks = chunked(source, 4)
        assert next(chunks) == [0, 1, 2, 3]
        assert source.taken == 4
        assert next(chunks) == [4, 5, 6, 7]
        assert source.taken == 8

    def test_shares_the_iterator(self):
        source = iter([1, 2, 3, 4, 5])
        chunks = chunked(source, 2)
        assert next(chunks) == [1, 2]
        assert next(source) == 3
        assert next(chunks) == [4, 5]


class TestBonus2:
    def test_strict_even_split(self):
        assert list(chunked([1, 2, 3, 4], 2, strict=True)) == [[1, 2], [3, 4]]

    def test_strict_empty_iterable(self):
        assert list(chunked([], 2, strict=True)) == []

    def test_strict_uneven_split_raises_value_error(self):
        with pytest.raises(ValueError):
            list(chunked([1, 2, 3, 4, 5], 2, strict=True))

    def test_strict_yields_full_chunks_before_raising(self):
        chunks = chunked([1, 2, 3, 4, 5], 2, strict=True)
        assert next(chunks) == [1, 2]
        assert next(chunks) == [3, 4]
        with pytest.raises(ValueError):
            next(chunks)

    def test_strict_defaults_to_false(self):
        assert list(chunked([1, 2, 3], 2)) == [[1, 2], [3]]

    def test_strict_is_keyword_only(self):
        with pytest.raises(TypeError):
            chunked([1, 2, 3], 2, True)  # ty: ignore[too-many-positional-arguments]
