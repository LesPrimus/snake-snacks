# snake-snacks 🐍

Bite-sized Python exercises and my solutions.

## Setup

```bash
uv sync
uv run pre-commit install
```

## Tooling

| Tool | Purpose | Run manually |
| --- | --- | --- |
| [uv](https://docs.astral.sh/uv/) | Python & dependency management | `uv sync` |
| [ruff](https://docs.astral.sh/ruff/) | Linting & formatting | `uv run ruff check --fix && uv run ruff format` |
| [ty](https://docs.astral.sh/ty/) | Type checking | `uv run ty check` |
| [pytest](https://docs.pytest.org/) | Running exercise tests | `uv run pytest` |
| [pre-commit](https://pre-commit.com/) | Runs all of the above on commit | `uv run pre-commit run --all-files` |
