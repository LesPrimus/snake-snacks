from collections import UserDict

from auto_repr import auto_repr


def test_with_args():
    @auto_repr(args=["x", "y", "z"])
    class Point:
        def __init__(self, x, y, z):
            self.x, self.y, self.z = x, y, z

    assert str(Point(1, 2, 3)) == "Point(1, 2, 3)"
    assert repr(Point(x=3, y=4, z=5)) == "Point(3, 4, 5)"


def test_with_kwargs():
    @auto_repr(kwargs=["x", "y"])
    class Point:
        def __init__(self, x, y, color="purple"):
            self.x, self.y = x, y
            self.color = color

    assert str(Point(1, 2)) == "Point(x=1, y=2)"
    assert repr(Point(x=3, y=4)) == "Point(x=3, y=4)"


def test_with_inheritance():
    @auto_repr(kwargs=["x", "y", "data"])
    class Point(UserDict):
        def __init__(self, x, y, **data):
            self.x, self.y = x, y
            super().__init__(data)

    point = Point(1, 2, color="purple")
    assert str(point) == "Point(x=1, y=2, data={'color': 'purple'})"
    assert list(point) == ["color"]
