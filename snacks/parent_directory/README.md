# parent_directory

Write a `parent_directory` function that accepts a file path (a string or a
`pathlib.Path`) and returns its parent directory. It may return either a `Path`
or a string.

```pycon
>>> from pathlib import Path
>>> parent_directory(Path("/home/trey/stuff/script.py"))
PosixPath('/home/trey/stuff')
>>> parent_directory("/home/trey/stuff/script.py")
PosixPath('/home/trey/stuff')
```

Relative paths work too:

```pycon
>>> parent_directory("stuff/script.py")
PosixPath('stuff')
>>> parent_directory("trey/stuff/script.py")
PosixPath('trey/stuff')
```

The function must **not** check whether the path exists: paths that don't exist
yet still have parent directories.

## Bonus 1: `levels`

Accept an optional `levels` argument (default `1`) to go up several directories:

```pycon
>>> parent_directory("/home/trey/stuff/script.py", levels=2)
PosixPath('/home/trey')
>>> parent_directory("/home/trey/stuff/script.py", levels=3)
PosixPath('/home')
>>> parent_directory("trey/stuff/script.py", levels=2)
PosixPath('trey')
```

## Bonus 2: too many levels

Raise `ValueError` when `levels` goes past the top of the path, which is `/` for
absolute paths and `.` for relative ones:

```pycon
>>> parent_directory("/home/trey/stuff/script.py", levels=4)
PosixPath('/')
>>> parent_directory("/home/trey/stuff/script.py", levels=5)
Traceback (most recent call last):
  ...
ValueError: ...
>>> parent_directory("trey/stuff/script.py", levels=3)
PosixPath('.')
>>> parent_directory("trey/stuff/script.py", levels=4)
Traceback (most recent call last):
  ...
ValueError: ...
```

## Running the tests

```bash
uv run pytest snacks/parent_directory                 # everything
uv run pytest snacks/parent_directory -k TestBase     # base problem only
uv run pytest snacks/parent_directory -k TestBonus1   # bonus 1 only
```
