"""Find the parent directory of a file path."""

import os
from pathlib import Path


def parent_directory(path: str | os.PathLike[str], levels: int = 1) -> Path:
    parents = Path(path).parents
    if not 1 <= levels <= len(parents):
        raise ValueError(f"levels must be between 1 and {len(parents)}, got {levels}")
    return parents[levels - 1]
