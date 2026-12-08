# snake-snacks 🐍

Bite-sized Python exercises and my solutions.

## Setup

```bash
uv sync
uv run pre-commit install
```

## Exercises

Each exercise lives in its own folder under `snacks/`, with a `README.md`
(the problem), the solution module and its tests. Run one exercise's tests with
`uv run pytest snacks/<exercise>`.

| Exercise | Topics |
| --- | --- |
| [mask_keys](snacks/mask_keys) | dicts, sets, recursion |
| [parent_directory](snacks/parent_directory) | pathlib |
| [chunked](snacks/chunked) | iterators, generators, `itertools` |
| [auto_repr](snacks/auto_repr) | class decorators, closures, dunder methods |

## Tooling

| Tool | Purpose | Run manually |
| --- | --- | --- |
| [uv](https://docs.astral.sh/uv/) | Python & dependency management | `uv sync` |
| [ruff](https://docs.astral.sh/ruff/) | Linting & formatting | `uv run ruff check --fix && uv run ruff format` |
| [ty](https://docs.astral.sh/ty/) | Type checking | `uv run ty check` |
| [pytest](https://docs.pytest.org/) | Running exercise tests | `uv run pytest` |
| [pre-commit](https://pre-commit.com/) | Runs all of the above on commit | `uv run pre-commit run --all-files` |
