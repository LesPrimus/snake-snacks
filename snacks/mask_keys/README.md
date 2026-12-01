# mask_keys

Write a `mask_keys` function that takes a dictionary and an iterable of keys, and
returns a **new** dictionary where every matching key has its value replaced with
`'(MASKED)'`. The original dictionary must not change.

```pycon
>>> user_info = {"name": "Trey", "location": "San Diego", "secret": "I dislike nectarines"}
>>> mask_keys(user_info, ["secret", "location"])
{'name': 'Trey', 'location': '(MASKED)', 'secret': '(MASKED)'}
>>> user_info
{'name': 'Trey', 'location': 'San Diego', 'secret': 'I dislike nectarines'}
```

The mask can be customized with `mask_value`. Keys that aren't in the dictionary
are ignored:

```pycon
>>> mask_keys(
...     {"name": "Trey", "location": "San Diego"}, ["location", "secret"], mask_value="****"
... )
{'name': 'Trey', 'location': '****'}
```

Use case: scrubbing sensitive fields from JSON data before sending it to a logging
service.

## Bonus 1: nested dictionaries

Mask keys at any level of nesting:

```pycon
>>> mask_keys({"result": {"user": "trey", "location": "San Diego"}}, ["location"])
{'result': {'user': 'trey', 'location': '(MASKED)'}}
>>> payload = {"nonce": 486, "updates": {"trey": {"password": "puerh"}}}
>>> mask_keys(payload, ["password", "nonce"], mask_value="***")
{'nonce': '***', 'updates': {'trey': {'password': '***'}}}
```

## Bonus 2: default sensitive keys

The module should expose a `SENSITIVE_KEYS` set containing `api_key`,
`credentials`, `password`, `auth`, `token` and `secret`. The keys argument of
`mask_keys` becomes optional and defaults to these keys:

```pycon
>>> from mask_keys import SENSITIVE_KEYS, mask_keys
>>> SENSITIVE_KEYS
{'api_key', 'credentials', 'password', 'auth', 'token', 'secret'}
>>> mask_keys({"username": "adunlow", "password": "chary nanobe eclectic jounces"})
{'username': 'adunlow', 'password': '(MASKED)'}
```

## Running the tests

```bash
uv run pytest snacks/mask_keys                 # everything
uv run pytest snacks/mask_keys -k TestBase     # base problem only
uv run pytest snacks/mask_keys -k TestBonus1   # bonus 1 only
```
