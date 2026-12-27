# click — group command option argument prompt confirm

- Category: FastAPI_Backend
- Library ID: /pallets/click
- Source: Context7 MCP

### User Input Prompts > Option Prompts

Source: https://github.com/pallets/click/blob/main/docs/prompts.md

Option prompts are integrated into the option interface. Internally, it automatically calls either `prompt()` or `confirm()` as necessary.

In some cases, you want parameters that can be provided from the command line, but if not provided, ask for user input instead. This can be implemented with Click by defining a prompt string.

Example:

```python
@click.command()
@click.option('--name', prompt=True)
def hello(name):
    click.echo(f"Hello {name}!")
```

And what it looks like:

```shell-session
$ hello --name=John
Hello John!
$ hello
Name: John
Hello John!
```

If you are not happy with the default prompt string, you can ask for a different one:

```python
@click.command()
@click.option('--name', prompt='Your name please')
def hello(name):
    click.echo(f"Hello {name}!")
```

What it looks like:

```shell-session
$ hello
Your name please: John
Hello John!
```

It is advised that prompt not be used in conjunction with the multiple flag set to True. Instead, prompt in the function interactively.

By default, the user will be prompted for an input if one was not passed through the command line. To turn this behavior off, see [Optional Value](options.md#optional-value).

--------------------------------

### User Input Prompts > Confirmation Prompts

Source: https://github.com/pallets/click/blob/main/docs/prompts.md

To ask if a user wants to continue with an action, the `confirm()` function comes in handy. By default, it returns the result of the prompt as a boolean value:

```python
if click.confirm('Do you want to continue?'):
    click.echo('Well done!')
```

There is also the option to make the function automatically abort the execution of the program if it does not return `True`:

```python
click.confirm('Do you want to continue?', abort=True)
```

--------------------------------

### Confirmation prompt with @click.option and shell-session output

Source: https://github.com/pallets/click/blob/main/docs/option-decorators.md

Shows the manual way to add a confirmation prompt for a dangerous operation using a boolean --yes flag and a callback that aborts when the flag is not provided. The shell-session output demonstrates both the abort path and the success path with --yes.

```python
def abort_if_false(ctx, param, value):
    if not value:
        ctx.abort()

@click.command()
@click.option('--yes', is_flag=True, callback=abort_if_false,
              expose_value=False,
              prompt='Are you sure you want to drop the db?')
def dropdb():
    click.echo('Dropped all tables!')

```

```shell-session
$ dropdb
Are you sure you want to drop the db? [y/N]: n
Aborted!
$ dropdb --yes
Dropped all tables!

```

--------------------------------

### Password prompt with @click.option and shell-session output

Source: https://github.com/pallets/click/blob/main/docs/option-decorators.md

Shows the manual way to create a password prompt with hidden input and confirmation using @click.option. The command asks for a password, repeats for confirmation, then prints the ROT13-encoded value. The shell-session output shows the expected prompts and result.

```python
import codecs

@click.command()
@click.option(
    "--password", prompt=True, hide_input=True,
    confirmation_prompt=True
)
def encode(password):
    click.echo(f"encoded: {codecs.encode(password, 'rot13')}")

```

```shell-session
$ encode
Password: 
Repeat for confirmation: 
encoded: frperg

```

--------------------------------

### Option Prompt with prompt=True

Source: https://github.com/pallets/click/blob/main/docs/prompts.md

Defines an option that prompts for input when not provided on the command line. The prompt string defaults to the option name.

```python
@click.command()
@click.option('--name', prompt=True)
def hello(name):
    click.echo(f"Hello {name}!")

```
