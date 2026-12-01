"""Mask sensitive keys in (possibly nested) dictionaries."""

from collections.abc import Iterable
from typing import Any

SENSITIVE_KEYS: set[str] = set()  # TODO (bonus 2): fill in the sensitive keys


def mask_keys(
    data: dict[str, Any],
    keys: Iterable[str] = SENSITIVE_KEYS,
    mask_value: str = "(MASKED)",
) -> dict[str, Any]:
    raise NotImplementedError
