# chunked

Write a `chunked` function that accepts an iterable and a chunk size `n`, and
returns an iterator of lists, each holding `n` items. The last list may be
shorter if the items don't divide evenly.

```pycon
>>> list(chunked([1, 2, 3, 4, 5], 2))
[[1, 2], [3, 4], [5]]
>>> list(chunked("abcdef", 3))
[['a', 'b', 'c'], ['d', 'e', 'f']]
>>> list(chunked([], 4))
[]
```

Raise `ValueError` if `n` is less than `1`:

```pycon
>>> list(chunked([1, 2, 3], 0))
Traceback (most recent call last):
  ...
ValueError: ...
```

Try solving it without `itertools.batched` first. Once your solution works,
look at `batched` and compare.

## Bonus 1: be lazy

`chunked` must work with any iterable, including generators and iterables that
never end. It should only take items from the iterable when the next chunk is
asked for, never more than that chunk needs:

```pycon
>>> from itertools import count
>>> chunks = chunked(count(), 3)
>>> next(chunks)
[0, 1, 2]
>>> next(chunks)
[3, 4, 5]
```

## Bonus 2: `strict`

Accept a keyword-only `strict` argument (default `False`). When it's `True`,
raise `ValueError` if the last chunk would be shorter than `n`. The full chunks
before it are still yielded first:

```pycon
>>> list(chunked([1, 2, 3, 4], 2, strict=True))
[[1, 2], [3, 4]]
>>> chunks = chunked([1, 2, 3, 4, 5], 2, strict=True)
>>> next(chunks)
[1, 2]
>>> next(chunks)
[3, 4]
>>> next(chunks)
Traceback (most recent call last):
  ...
ValueError: ...
```

## Running the tests

```bash
uv run pytest snacks/chunked                 # everything
uv run pytest snacks/chunked -k TestBase     # base problem only
uv run pytest snacks/chunked -k TestBonus1   # bonus 1 only
```
