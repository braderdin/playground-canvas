# typer — app command Option Argument callbacks cli

- Category: Python_Stdlib_Diagnostics_Data
- Library ID: /fastapi/typer
- Source: Context7 MCP

### Validate CLI option with callback in Typer

Source: https://github.com/fastapi/typer/blob/master/docs/tutorial/options/callback-and-context.md

Defines a callback function for a CLI option that validates the input value. The callback raises typer.BadParameter if the value is not 'Camila', and returns the value otherwise. The callback is passed to typer.Option() via the callback keyword argument.

```python
from typing import Annotated

import typer

app = typer.Typer()


def name_callback(value: str):
    if value != "Camila":
        raise typer.BadParameter("Only Camila is allowed")
    return value


@app.command()
def main(name: Annotated[str | None, typer.Option(callback=name_callback)] = None):
    print(f"Hello {name}")


if __name__ == "__main__":
    app()
```

--------------------------------

### CLI Option Callback and Context > Validate *CLI parameters*

Source: https://github.com/fastapi/typer/blob/master/docs/tutorial/options/callback-and-context.md

In some occasions you might want to have some custom logic for a specific *CLI parameter* (for a *CLI option*  or *CLI argument*) that is executed with the value received from the terminal.

In those cases you can use a *CLI parameter* callback function.

## Validate *CLI parameters*

For example, you could do some validation before the rest of the code is executed.

Here you pass a function to `typer.Option()` or `typer.Argument()` with the keyword argument `callback`.

The function receives the value from the command line. It can do anything with it, and then return the value.

In this case, if the `--name` is not `Camila` we raise a `typer.BadParameter()` exception.

The `BadParameter` exception is special, it shows the error with the parameter that generated it.

Check it:

--------------------------------

### Parameters > `typer.Argument`

Source: https://github.com/fastapi/typer/blob/master/docs/reference/parameters.md

Add a callback to this CLI Argument, to execute additional logic with the value received from the terminal.
See [the tutorial about callbacks](https://typer.tiangolo.com/tutorial/options/callback-and-context/) for more details.

**Example**

```python
def name_callback(value: str):
    if value != "Deadpool":
        raise typer.BadParameter("Only Deadpool is allowed")
    return value

@app.command()
def main(name: Annotated[str, typer.Argument(callback=name_callback)]):
    print(f"Hello {name}")
```

--------------------------------

### Callback with CallbackParam and Context

Source: https://github.com/fastapi/typer/blob/master/docs/tutorial/options/callback-and-context.md

Declares a callback that receives typer.Context and typer.CallbackParam to access the parameter name. Raises typer.BadParameter if the value is not 'Camila'. The callback is used in a CLI option and prints the parameter name during validation.

```python
from typing import Annotated

import typer

app = typer.Typer()


def name_callback(ctx: typer.Context, param: typer.CallbackParam, value: str):
    if ctx.resilient_parsing:
        return
    print(f"Validating param: {param.name}")
    if value != "Camila":
        raise typer.BadParameter("Only Camila is allowed")
    return value


@app.command()
def main(name: Annotated[str | None, typer.Option(callback=name_callback)] = None):
    print(f"Hello {name}")


if __name__ == "__main__":
    app()

```

--------------------------------

### typer.Argument callback example

Source: https://github.com/fastapi/typer/blob/master/docs/reference/parameters.md

Shows how to add a callback to a CLI argument to validate or transform the value. The callback raises typer.BadParameter if the value is not 'Deadpool'.

```python
def name_callback(value: str):
    if value != "Deadpool":
        raise typer.BadParameter("Only Deadpool is allowed")
    return value

@app.command()
def main(name: Annotated[str, typer.Argument(callback=name_callback)]):
    print(f"Hello {name}")
```
