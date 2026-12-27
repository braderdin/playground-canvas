# click — group command option argument echo CliRunner

- Category: Python_Stdlib_Diagnostics_Data
- Library ID: /pallets/click
- Source: Context7 MCP

### Test the sync subcommand with CliRunner

Source: https://github.com/pallets/click/blob/main/docs/testing.md

Invokes the `cli` group with `['--debug', 'sync']` and asserts the exit code and that both the debug message and 'Syncing' appear in the output. Requires the `cli` group from the previous snippet.

```python
from click.testing import CliRunner
from sync import cli

def test_sync():
  runner = CliRunner()
  result = runner.invoke(cli, ['--debug', 'sync'])
  assert result.exit_code == 0
  assert 'Debug mode is on' in result.output
  assert 'Syncing' in result.output
```

--------------------------------

### Define a Click group with subcommand and option

Source: https://github.com/pallets/click/blob/main/docs/testing.md

Defines a Click group `cli` with a `--debug/--no-debug` option and a `sync` subcommand. Used to demonstrate testing subcommands.

```python
import click

@click.group()
@click.option('--debug/--no-debug', default=False)
def cli(debug):
   click.echo(f"Debug mode is {'on' if debug else 'off'}")

@cli.command()
def sync():
   click.echo('Syncing')
```

--------------------------------

### Click group with command and option

Source: https://github.com/pallets/click/blob/main/docs/exceptions.md

Defines a Click group named 'printer_group' with a command 'printer' that has an option '--this'. When '--this' is provided, it echoes the value.

```python
@click.group('printer_group')
def printer_group():
    pass

@printer_group.command('printer')
@click.option('--this')
def printer(this):
    if this:
        click.echo(this)
```

--------------------------------

### Test the hello command with CliRunner

Source: https://github.com/pallets/click/blob/main/docs/testing.md

Uses `CliRunner.invoke()` to run the `hello` command with argument `['Peter']` and asserts the exit code and output. Requires the `hello` command from the previous snippet.

```python
from click.testing import CliRunner
from hello import hello

def test_hello_world():
  runner = CliRunner()
  result = runner.invoke(hello, ['Peter'])
  assert result.exit_code == 0
  assert result.output == 'Hello Peter!\n'
```

--------------------------------

### Group help with epilog and subcommands

Source: https://github.com/pallets/click/blob/main/docs/documentation.md

Defines a Click group with help text, an epilog showing an example usage, and a subcommand with options and an argument. The group help page prints the epilog after the commands list.

```python
import click

@click.group(
    help="Example Click app with subcommands, options, and positional arguments.",
    epilog=("Examples:\n\n\b\n  python hello.py greet Alice --count 2\n"),
)
def cli() -> None:
    """Run the example CLI."""

@cli.command()
@click.argument("name")
@click.option(
    "--count",
    default=1,
    show_default=True,
    type=click.IntRange(1, None),
    help="Number of greetings to print.",
)
@click.option(
    "--greeting",
    default="Hello",
    show_default=True,
    help="Greeting prefix to use.",
)
def greet(name: str, count: int, greeting: str) -> None:
    """Greet NAME one or more times."""
    for _ in range(count):
        click.echo(f"{greeting} {name}!")

```

```shell-session
$ cli --help
Usage: cli [OPTIONS] COMMAND [ARGS]...

  Example Click app with subcommands, options, and positional arguments.

Options:
  --help  Show this message and exit.

Commands:
  greet  Greet NAME one or more times.

  Examples:

    python hello.py greet Alice --count 2

```
