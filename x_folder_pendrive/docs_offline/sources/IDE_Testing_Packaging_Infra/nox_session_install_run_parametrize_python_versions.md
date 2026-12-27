# nox — session install run parametrize python versions

- Category: IDE_Testing_Packaging_Infra
- Library ID: /wntrblm/nox
- Source: Context7 MCP

### Parametrizing the session Python

Source: https://github.com/wntrblm/nox/blob/main/docs/config.rst

You can use parametrization to select the Python interpreter for a session.
These two examples are equivalent:

```python
@nox.session
@nox.parametrize("python", ["3.10", "3.11", "3.12"])
def tests(session):
    ...

@nox.session(python=["3.10", "3.11", "3.12"])
def tests(session):
    ...
```

The first form can be useful if you need to exclude some combinations of Python
versions with other parameters. For example, you may want to test against
multiple versions of a dependency, but the latest version doesn’t run on older
Pythons:

```python
@nox.session
@nox.parametrize(
    "python,dependency",
    [
        (python, dependency)
        for python in ("3.10", "3.11", "3.12")
        for dependency in ("1.0", "2.0")
        if (python, dependency) != ("3.10", "2.0")
    ],
)
def tests(session, dependency):
    ...
```

--------------------------------

### Parametrize Python interpreter

Source: https://github.com/wntrblm/nox/blob/main/docs/config.rst

Uses parametrization to select the Python interpreter for a session. Equivalent to using the session decorator's python parameter.

```python
@nox.session
@nox.parametrize("python", ["3.10", "3.11", "3.12"])
def tests(session):
    ...
```

--------------------------------

### Require parametrized sessions with {python}

Source: https://github.com/wntrblm/nox/blob/main/docs/tutorial.rst

Use {python} in the requires list to reference the current Python version. Arbitrary parametrizations are not supported.

```python
@nox.session(python=["3.10", "3.13"])
def tests(session):
    session.install("pytest")
    session.run("pytest")

@nox.session(python=["3.10", "3.13"], requires=["tests-{python}"])
def coverage(session):
    session.install("coverage")
    session.run("coverage")
```

--------------------------------

### Session decorator python parameter

Source: https://github.com/wntrblm/nox/blob/main/docs/config.rst

Alternative way to specify Python versions using the session decorator's python parameter. Equivalent to the parametrize approach.

```python
@nox.session(python=["3.10", "3.11", "3.12"])
def tests(session):
    ...
```

--------------------------------

### Parametrize Python and dependency with exclusion

Source: https://github.com/wntrblm/nox/blob/main/docs/config.rst

Parametrizes both Python and dependency versions, excluding a specific combination. Useful when the latest dependency doesn't run on older Pythons.

```python
@nox.session
@nox.parametrize(
    "python,dependency",
    [
        (python, dependency)
        for python in ("3.10", "3.11", "3.12")
        for dependency in ("1.0", "2.0")
        if (python, dependency) != ("3.10", "2.0")
    ],
)
def tests(session, dependency):
    ...
```
