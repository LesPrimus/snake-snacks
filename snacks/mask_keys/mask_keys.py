from collections.abc import Mapping, Iterable
from typing import Any

SENSITIVE_KEYS: frozenset[str] = frozenset(
    {
        "api_key",
        "credentials",
        "password",
        "auth",
        "token",
        "secret",
    }
)


def mask_keys(
    mapping: Mapping[str, Any],
    secrets: Iterable[str] = SENSITIVE_KEYS,
    *,
    mask_value: str = "(MASKED)",
) -> dict[str, Any]:
    secrets = frozenset(secrets)
    return {
        key: (
            mask_value
            if key in secrets
            else mask_keys(value, secrets, mask_value=mask_value)
            if isinstance(value, Mapping)
            else value
        )
        for key, value in mapping.items()
    }


if __name__ == "__main__":
    user_info = {
        "inner": {
            "location": "San Diego",
        },
        "name": "Trey",
        "location": "San Diego",
        "secret": "I dislike nectarines",
    }
    keys_to_mask = ["secret"]
    masked_info = mask_keys(user_info, keys_to_mask)
    print(masked_info)
