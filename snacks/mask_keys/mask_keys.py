"""Mask sensitive keys in (possibly nested) dictionaries."""

from collections import UserDict
from collections.abc import Iterable, Mapping
from typing import Any

SENSITIVE_KEYS = frozenset(
    (
        "password",
        "secret",
        "api_key",
        "auth",
        "credentials",
        "token",
    )
)


class MaskedKey(UserDict[str, Any]):
    def __init__(
        self,
        data: Mapping[str, Any],
        *,
        sensitive_keys: Iterable[str] = SENSITIVE_KEYS,
        mask_value: str = "(MASKED)",
    ):
        self.sensitive_keys = set(sensitive_keys)
        self.mask_value = mask_value
        super().__init__(data)

    def __setitem__(self, key: str, item: Any):
        if key in self.sensitive_keys:
            item = self.mask_value
        elif isinstance(item, Mapping):
            item = MaskedKey(
                item, sensitive_keys=self.sensitive_keys, mask_value=self.mask_value
            ).data
        super().__setitem__(key, item)


def mask_keys(
    data: dict[str, Any],
    sensitive_keys: Iterable[str] = SENSITIVE_KEYS,
    mask_value: str = "(MASKED)",
) -> dict[str, Any]:
    return MaskedKey(data, sensitive_keys=sensitive_keys, mask_value=mask_value).data
