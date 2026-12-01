import copy

from mask_keys import SENSITIVE_KEYS, mask_keys


class TestBase:
    def test_masks_given_keys(self):
        user_info = {
            "name": "Trey",
            "location": "San Diego",
            "secret": "I dislike nectarines",
        }
        assert mask_keys(user_info, ["secret", "location"]) == {
            "name": "Trey",
            "location": "(MASKED)",
            "secret": "(MASKED)",
        }

    def test_original_is_unchanged(self):
        user_info = {"name": "Trey", "secret": "I dislike nectarines"}
        masked = mask_keys(user_info, ["secret"])
        assert user_info == {"name": "Trey", "secret": "I dislike nectarines"}
        assert masked is not user_info

    def test_custom_mask_value_and_missing_keys_ignored(self):
        user_info = {"name": "Trey", "location": "San Diego"}
        masked = mask_keys(user_info, ["location", "secret"], mask_value="****")
        assert masked == {"name": "Trey", "location": "****"}

    def test_no_keys_returns_equal_copy(self):
        user_info = {"name": "Trey", "age": 40}
        masked = mask_keys(user_info, [])
        assert masked == user_info
        assert masked is not user_info

    def test_preserves_key_order(self):
        data = {"c": 1, "a": 2, "b": 3}
        assert list(mask_keys(data, ["a"])) == ["c", "a", "b"]

    def test_accepts_any_iterable_of_keys(self):
        data = {"a": 1, "b": 2, "c": 3}
        expected = {"a": "(MASKED)", "b": 2, "c": "(MASKED)"}
        assert mask_keys(data, ("a", "c")) == expected
        assert mask_keys(data, {"a", "c"}) == expected
        assert mask_keys(data, (key for key in ["a", "c"])) == expected


class TestBonus1:
    def test_masks_inside_nested_dict(self):
        response = {"result": {"user": "trey", "location": "San Diego"}}
        assert mask_keys(response, ["location"]) == {
            "result": {"user": "trey", "location": "(MASKED)"},
        }

    def test_masks_three_levels_deep(self):
        payload = {"nonce": 486, "updates": {"trey": {"password": "puerh"}}}
        masked = mask_keys(payload, ["password", "nonce"], mask_value="***")
        assert masked == {"nonce": "***", "updates": {"trey": {"password": "***"}}}

    def test_nested_original_is_unchanged(self):
        payload = {"updates": {"trey": {"password": "puerh"}}}
        original = copy.deepcopy(payload)
        mask_keys(payload, ["password"])
        assert payload == original

    def test_masking_a_dict_value_replaces_it_entirely(self):
        data = {"user": "trey", "auth": {"token": "abc", "expires": 3600}}
        assert mask_keys(data, ["auth"]) == {"user": "trey", "auth": "(MASKED)"}


class TestBonus2:
    def test_sensitive_keys(self):
        assert {
            "api_key",
            "credentials",
            "password",
            "auth",
            "token",
            "secret",
        } == SENSITIVE_KEYS

    def test_defaults_to_sensitive_keys(self):
        data = {"username": "adunlow", "password": "chary nanobe eclectic jounces"}
        assert mask_keys(data) == {"username": "adunlow", "password": "(MASKED)"}

    def test_defaults_work_when_nested(self):
        data = {"service": "github", "config": {"token": "ghp_123", "retries": 3}}
        assert mask_keys(data) == {
            "service": "github",
            "config": {"token": "(MASKED)", "retries": 3},
        }
