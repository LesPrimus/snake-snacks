"""Find the parent directory of a file path."""

import os
from pathlib import Path


def parent_directory(path: str | os.PathLike[str], levels: int = 1) -> Path:
    raise NotImplementedError
