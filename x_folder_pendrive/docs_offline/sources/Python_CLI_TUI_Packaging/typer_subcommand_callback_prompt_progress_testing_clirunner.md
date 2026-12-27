# typer — subcommand callback prompt progress testing CliRunner

- Category: Python_CLI_TUI_Packaging
- Library ID: /fastapi/typer
- Source: Context7 MCP

### Test CLI with input simulation

Source: https://github.com/fastapi/typer/blob/master/docs/tutorial/testing.md

Uses CliRunner to invoke the app with the name argument and simulates typing the email followed by ENTER using input='camila@example.com\n'. Asserts exit code 0 and that the output contains the expected greeting.

```python
from typer.testing import CliRunner

from .main import app

runner = CliRunner()


def test_app():
    result = runner.invoke(app, ["Camila"], input="camila@example.com\n")
    assert result.exit_code == 0
    assert "Hello Camila, your email is: camila@example.com" in result.output
```

--------------------------------

### Write pytest test using CliRunner

Source: https://github.com/fastapi/typer/blob/master/docs/tutorial/testing.md

Creates a test file that imports CliRunner, creates a runner, and invokes the app with arguments. Asserts exit code and output.

```python
from typer.testing import CliRunner

from .main import app

runner = CliRunner()


def test_app():
    result = runner.invoke(app, ["Camila", "--city", "Berlin"])
    assert result.exit_code == 0
    assert "Hello Camila" in result.output
    assert "Let's have a coffee in Berlin" in result.output
```

--------------------------------

### Testing > Test the app > Import and create a `CliRunner`

Source: https://github.com/fastapi/typer/blob/master/docs/tutorial/testing.md

### Import and create a `CliRunner`

Create another file/module `app/test_main.py`.

Import `CliRunner` and create a `runner` object.

This runner is what will "invoke" or "call" your command line application.

```python
from typer.testing import CliRunner

from .main import app

runner = CliRunner()


def test_app():
    result = runner.invoke(app, ["Camila", "--city", "Berlin"])
    assert result.exit_code == 0
    assert "Hello Camila" in result.output
    assert "Let's have a coffee in Berlin" in result.output
```

/// tip

It's important that the name of the file starts with `test_`, that way pytest will be able to detect it and use it automatically.

///

--------------------------------

### Testing > Test the app > Check the result

Source: https://github.com/fastapi/typer/blob/master/docs/tutorial/testing.md

### Check the result

Then, inside of the test function, add `assert` statements to ensure that everything in the result of the call is as it should be.

```python
from typer.testing import CliRunner

from .main import app

runner = CliRunner()


def test_app():
    result = runner.invoke(app, ["Camila", "--city", "Berlin"])
    assert result.exit_code == 0
    assert "Hello Camila" in result.output
    assert "Let's have a coffee in Berlin" in result.output
```

Here we are checking that the exit code is 0, as it is for programs that exit without errors.

Then we check that the text printed to "standard output" contains the text that our CLI program prints.

/// tip

You could also check the output sent to "standard error" (`stderr`) or "standard output" (`stdout`) independently by accessing `result.stdout` and `result.stderr` in your tests.

///

/// note

If you need a refresher about what is "standard output" and "standard error" check the section in [Printing and Colors: "Standard Output" and "Standard Error"](printing.md#standard-output-and-standard-error).

///

--------------------------------

### Testing > Test the app > Call the app

Source: https://github.com/fastapi/typer/blob/master/docs/tutorial/testing.md

### Call the app

Then create a function `test_app()`.

And inside of the function, use the `runner` to `invoke` the application.

The first parameter to `runner.invoke()` is a `Typer` app.

The second parameter is a `list` of `str`, with all the text you would pass in the command line, right as you would pass it:

```python
from typer.testing import CliRunner

from .main import app

runner = CliRunner()


def test_app():
    result = runner.invoke(app, ["Camila", "--city", "Berlin"])
    assert result.exit_code == 0
    assert "Hello Camila" in result.output
    assert "Let's have a coffee in Berlin" in result.output
```

/// tip

The name of the function has to start with `test_`, that way pytest can detect it and use it automatically.

///
