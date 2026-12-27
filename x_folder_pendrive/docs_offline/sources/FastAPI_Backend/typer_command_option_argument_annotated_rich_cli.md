# typer — command option argument annotated rich cli

- Category: FastAPI_Backend
- Library ID: /fastapi/typer
- Source: Context7 MCP

### Define CLI parameters with rich_help_panel in Typer

Source: https://github.com/fastapi/typer/blob/master/docs/tutorial/commands/help.md

Creates a Typer app with rich markup mode and uses rich_help_panel to group CLI arguments and options into custom help panels. The create command shows default panels 'Arguments' and 'Options' for parameters without a panel, and custom panels 'Secondary Arguments' and 'Additional Data' for those with one. The config command uses rich_help_panel on the command itself to place it under 'Utils and Configs'.

```python
from typing import Annotated

import typer

app = typer.Typer(rich_markup_mode="rich")


@app.command()
def create(
    username: Annotated[str, typer.Argument(help="The username to create")],
    lastname: Annotated[
        str,
        typer.Argument(
            help="The last name of the new user", rich_help_panel="Secondary Arguments"
        ),
    ] = "",
    force: Annotated[bool, typer.Option(help="Force the creation of the user")] = False,
    age: Annotated[
        int | None,
        typer.Option(help="The age of the new user", rich_help_panel="Additional Data"),
    ] = None,
    favorite_color: Annotated[
        str | None,
        typer.Option(
            help="The favorite color of the new user",
            rich_help_panel="Additional Data",
        ),
    ] = None,
):
    """
    [green]Create[/green] a new user. :sparkles:
    """
    print(f"Creating user: {username}")


@app.command(rich_help_panel="Utils and Configs")
def config(configuration: str):
    """
    [blue]Configure[/blue] the system. :gear:
    """
    print(f"Configuring the system with: {configuration}")


if __name__ == "__main__":
    app()
```

--------------------------------

### Typer app with rich_markup_mode='rich'

Source: https://github.com/fastapi/typer/blob/master/docs/tutorial/commands/help.md

Creates a Typer app with rich markup enabled, demonstrating Rich Console Markup in docstrings and help text for commands, arguments, and options. The create command uses markup in its docstring and argument help, while the delete command uses markup in its help and option help. Run with `uv run python main.py create --help` or `uv run python main.py delete --help` to see the formatted output.

```python
from typing import Annotated

import typer

app = typer.Typer(rich_markup_mode="rich")


@app.command()
def create(
    username: Annotated[
        str, typer.Argument(help="The username to be [green]created[/green]")
    ],
):
    """
    [bold green]Create[/bold green] a new [italic]shiny[/italic] user. :sparkles:

    This requires a [underline]username[/underline].
    """
    print(f"Creating user: {username}")


@app.command(help="[bold red]Delete[/bold red] a user with [italic]username[/italic].")
def delete(
    username: Annotated[
        str, typer.Argument(help="The username to be [red]deleted[/red]")
    ],
    force: Annotated[
        bool, typer.Option(help="Force the [bold red]deletion[/bold red] :boom:")
    ] = False,
):
    """
    Some internal utility function to delete.
    """
    print(f"Deleting user: {username}")


if __name__ == "__main__":
    app()
```

--------------------------------

### Help Panels for CLI Parameters

Source: https://github.com/fastapi/typer/blob/master/docs/tutorial/commands/help.md

### Help Panels for CLI Parameters

```python
from typing import Annotated

import typer

app = typer.Typer(rich_markup_mode="rich")


@app.command()
def create(
    username: Annotated[str, typer.Argument(help="The username to create")],
    lastname: Annotated[
        str,
        typer.Argument(
            help="The last name of the new user", rich_help_panel="Secondary Arguments"
        ),
    ] = "",
    force: Annotated[bool, typer.Option(help="Force the creation of the user")] = False,
    age: Annotated[
        int | None,
        typer.Option(help="The age of the new user", rich_help_panel="Additional Data"),
    ] = None,
    favorite_color: Annotated[
        str | None,
        typer.Option(
            help="The favorite color of the new user",
            rich_help_panel="Additional Data",
        ),
    ] = None,
):
    """
    [green]Create[/green] a new user. :sparkles:
    """
    print(f"Creating user: {username}")


@app.command(rich_help_panel="Utils and Configs")
def config(configuration: str):
    """
    [blue]Configure[/blue] the system. :gear:
    """
    print(f"Configuring the system with: {configuration}")


if __name__ == "__main__":
    app()
```

Then if you run the application you will see all the *CLI parameters* in their respective panels.

* First the ***CLI arguments*** that don't have a panel name set in a **default** one named "`Arguments`".
* Next the ***CLI arguments*** with a **custom panel**. In this example named "`Secondary Arguments`".
* After that, the ***CLI options*** that don't have a panel in a **default** one named "`Options`".
* And finally, the ***CLI options*** with a **custom panel** set. In this example named "`Additional Data`".

You can check the `--help` option for the command `create`:

<div class="termy">

```console
$ uv run python main.py create --help

<b> </b><font color="#F4BF75"><b>Usage: </b></font><b>main.py create [OPTIONS] {username} [lastname]          </b>
<b>                                                                     </b>
 <font color="#A6E22E">Create</font> a new user. ✨

<font color="#A5A5A1">╭─ Arguments ───────────────────────────────────────────────────────╮</font>
<font color="#A5A5A1">│ </font><font color="#F92672">*</font>    username      <font color="#F4BF75"><b>&lt;str&gt;</b></font>  The username to create                  │
<font color="#A5A5A1">│                          </font><font color="#A6194C">[required]            </font>                   │
<font color="#A5A5A1">╰───────────────────────────────────────────────────────────────────╯</font>
<font color="#A5A5A1">╭─ Secondary Arguments ─────────────────────────────────────────────╮</font>
<font color="#A5A5A1">│   lastname      </font><font color="#A37F4E"><b>lastname</b></font>  The last name of the new user           │
<font color="#A5A5A1">╰───────────────────────────────────────────────────────────────────╯</font>
<font color="#A5A5A1">╭─ Options ─────────────────────────────────────────────────────────╮</font>
<font color="#A5A5A1">│ </font><font color="#A1EFE4"><b>--force</b></font>    <font color="#AE81FF"><b>--no-force</b></font>      Force the creation of the user         │
<font color="#A5A5A1">│                            [default: no-force]                    │
<font color="#A5A5A1">│ </font><font color="#A1EFE4"><b>--help</b></font>                     Show this message and exit.            │
<font color="#A5A5A1">╰───────────────────────────────────────────────────────────────────╯</font>
<font color="#A5A5A1">╭─ Additional Data ─────────────────────────────────────────────────╮</font>
<font color="#A5A5A1">│ </font><font color="#A1EFE4"><b>--age</b></font>                   <font color="#F4BF75"><b>&lt;int&gt;   </b></font>  The age of the new user         │
<font color="#A5A5A1">│ </font><font color="#A1EFE4"><b>--favorite-color</b></font>        <font color="#F4BF75"><b>&lt;str&gt;   </b></font>  The favorite color of the new   │
<font color="#A5A5A1">│                                  user                             │
<font color="#A5A5A1">╰───────────────────────────────────────────────────────────────────╯</font>
```

</div>

And of course, the `rich_help_panel` can be used in the same way for commands in the same application.

And those panels will be shown when you use the main `--help` option.

--------------------------------

### Define CLI options and arguments with Annotated

Source: https://github.com/fastapi/typer/blob/master/docs/reference/parameters.md

Shows how to declare a CLI argument and two CLI options using Annotated with typer.Argument and typer.Option, including min/max constraints. The command prints the received values.

```python
from typing import Annotated
import typer

app = typer.Typer()


@app.command()
def register(
    user: Annotated[str, typer.Argument()],
    age: Annotated[int, typer.Option(min=18)],
    score: Annotated[float, typer.Option(max=100)] = 0,
):
    print(f"User is {user}")
    print(f"--age is {age}")
    print(f"--score is {score}")


if __name__ == "__main__":
    app()
```

--------------------------------

### typer.Argument

Source: https://github.com/fastapi/typer/blob/master/docs/reference/parameters.md

Defines a CLI argument for a Typer command. It can be used with Annotated to specify argument behavior such as default values, callbacks, metavar, and environment variables.

```APIDOC
## typer.Argument

### Description
Defines a CLI argument for a Typer command. It can be used with Annotated to specify argument behavior such as default values, callbacks, metavar, and environment variables.

### Parameters
- **default** (Any | None) - Optional - Default value for the argument. If not provided, the argument is required.
- **callback** (Callable[..., Any] | None) - Optional - Callback function to execute additional logic with the value received from the terminal.
- **metavar** (str | None) - Optional - Custom name displayed in help text for this argument.
- **expose_value** (bool) - Optional - If True, the value is passed to the command callback and stored on the context; otherwise skipped.
- **is_eager** (bool) - Optional - If True, the argument is processed before other CLI parameters.
- **envvar** (str | list[str] | None) - Optional - Environment variable(s) to read the value from if not provided in the command line.

### Example
```python
from typing import Annotated
import typer

app = typer.Typer()

@app.command()
def main(name: Annotated[str, typer.Argument()] = "World"):
    print(f"Hello {name}!")
```
```
