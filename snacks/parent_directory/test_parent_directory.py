import os
from pathlib import Path

import pytest
from parent_directory import parent_directory

# Every test runs twice: once passing the path as a str, once as a Path.
as_str_and_path = pytest.mark.parametrize("path_type", [str, Path], ids=["str", "Path"])


def assert_path_equal(
    actual: str | os.PathLike[str], expected: str | os.PathLike[str]
) -> None:
    """Assert that two paths are equal, whether they are strings or Paths."""
    actual_str, expected_str = os.fspath(actual), os.fspath(expected)
    assert Path(actual_str) == Path(expected_str), (
        f"Expected path {expected_str!r} but got {actual_str!r}"
    )


@as_str_and_path
class TestBase:
    def test_absolute_path(self, path_type):
        assert_path_equal(
            parent_directory(path_type("/home/trey/stuff/script.py")),
            "/home/trey/stuff",
        )

    def test_deeply_nested_path(self, path_type):
        assert_path_equal(
            parent_directory(path_type("/a/b/c/d/e/file.txt")), "/a/b/c/d/e"
        )

    def test_root_directory(self, path_type):
        assert_path_equal(parent_directory(path_type("/file.txt")), "/")

    def test_relative_path(self, path_type):
        assert_path_equal(parent_directory(path_type("stuff/script.py")), "stuff")

    def test_current_directory(self, path_type):
        assert_path_equal(parent_directory(path_type("file.txt")), ".")


@as_str_and_path
class TestBonus1:
    def test_levels_one_explicit(self, path_type):
        assert_path_equal(
            parent_directory(path_type("/home/trey/stuff/script.py"), levels=1),
            "/home/trey/stuff",
        )

    def test_levels_two(self, path_type):
        assert_path_equal(
            parent_directory(path_type("/home/trey/stuff/script.py"), levels=2),
            "/home/trey",
        )

    def test_levels_three(self, path_type):
        assert_path_equal(
            parent_directory(path_type("/home/trey/stuff/script.py"), levels=3),
            "/home",
        )

    def test_levels_four(self, path_type):
        assert_path_equal(
            parent_directory(path_type("/home/trey/stuff/script.py"), levels=4),
            "/",
        )

    def test_levels_relative_path(self, path_type):
        path = path_type("a/b/c/d/file.txt")
        assert_path_equal(parent_directory(path, levels=2), "a/b/c")
        assert_path_equal(parent_directory(path, levels=3), "a/b")


@as_str_and_path
class TestBonus2:
    def test_max_valid_levels_absolute(self, path_type):
        assert_path_equal(
            parent_directory(path_type("/home/trey/stuff/script.py"), levels=4),
            "/",
        )

    def test_max_valid_levels_relative(self, path_type):
        assert_path_equal(
            parent_directory(path_type("trey/stuff/script.py"), levels=3), "."
        )

    @pytest.mark.parametrize(
        ("path", "levels"),
        [
            ("/home/trey/stuff/script.py", 5),
            ("/file.txt", 2),
            ("trey/stuff/script.py", 4),
            ("a/b/c.txt", 4),
            ("file.txt", 2),
        ],
    )
    def test_too_many_levels_raises_value_error(self, path_type, path, levels):
        with pytest.raises(ValueError):
            parent_directory(path_type(path), levels=levels)
