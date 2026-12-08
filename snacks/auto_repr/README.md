# auto_repr

Make a class decorator, `auto_repr`, which accepts `args` and `kwargs`
arguments and adds an appropriate `__repr__` method to the decorated class with
the given positional arguments (`args`) and keyword arguments (`kwargs`).

For example, using the `auto_repr` decorator on this `Point` class:

```python
@auto_repr(args=["x", "y"], kwargs=["color"])
class Point:
    def __init__(self, x, y, color="purple"):
        self.x, self.y = x, y
        self.color = color
```

Would create a `Point` class whose objects have a string representation like
this:

```pycon
>>> Point(1, 2)
Point(1, 2, color='purple')
>>> Point(x=3, y=4, color="green")
Point(3, 4, color='green')
```

Note that `x` and `y` are shown as positional arguments in the string
representation for `Point` and `color` is shown as a keyword argument.

You can use the included `make_repr` helper function (and `format_arguments`,
which `make_repr` relies on). `make_repr` accepts `args` and `kwargs` arguments
and returns an appropriate `__repr__` method for whatever class it is attached
to.
