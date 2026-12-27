# jinja2 — Environment FileSystemLoader Template filters macros

- Category: Agent_Frameworks_AI
- Library ID: /pallets/jinja
- Source: Context7 MCP

### FileSystemLoader loads templates from a directory

Source: https://github.com/pallets/jinja/blob/main/src/jinja2/loaders.py

The FileSystemLoader class with its constructor and docstring examples showing how to point a Jinja Environment at one or more template directories on disk, searching them in order.

```python
class FileSystemLoader(BaseLoader):
    """Load templates from a directory in the file system.

    The path can be relative or absolute. Relative paths are relative to
    the current working directory.

    .. code-block:: python

        loader = FileSystemLoader("templates")

    A list of paths can be given. The directories will be searched in
    order, stopping at the first matching template.

    .. code-block:: python

        loader = FileSystemLoader(["/override/templates", "/default/templates"])

    :param searchpath: A path, or list of paths, to the directory that
        contains the templates.
    :param encoding: Use this encoding to read the text from template
        files.
    :param followlinks: Follow symbolic links in the path.

    .. versionchanged:: 2.8
        Added the ``followlinks`` parameter.
    """

    def __init__(
        self,
        searchpath: t.Union[
            str, "os.PathLike[str]", t.Sequence[t.Union[str, "os.PathLike[str]"]]
        ],
        encoding: str = "utf-8",
        followlinks: bool = False,
    ) -> None:
        if not isinstance(searchpath, abc.Iterable) or isinstance(searchpath, str):
            searchpath = [searchpath]

        self.searchpath = [os.fspath(p) for p in searchpath]
        self.encoding = encoding
        self.followlinks = followlinks
```

--------------------------------

### Environment constructor accepts loader and undefined

Source: https://github.com/pallets/jinja/blob/main/src/jinja2/environment.py

Shows the Environment.__init__ signature: the `loader` parameter accepts a loader such as FileSystemLoader, and the `undefined` parameter accepts a class such as StrictUndefined, which together configure how templates are loaded and how undefined variables behave.

```python
    def __init__(
        self,
        block_start_string: str = BLOCK_START_STRING,
        block_end_string: str = BLOCK_END_STRING,
        variable_start_string: str = VARIABLE_START_STRING,
        variable_end_string: str = VARIABLE_END_STRING,
        comment_start_string: str = COMMENT_START_STRING,
        comment_end_string: str = COMMENT_END_STRING,
        line_statement_prefix: str | None = LINE_STATEMENT_PREFIX,
        line_comment_prefix: str | None = LINE_COMMENT_PREFIX,
        trim_blocks: bool = TRIM_BLOCKS,
        lstrip_blocks: bool = LSTRIP_BLOCKS,
        newline_sequence: "te.Literal['\\n', '\\r\\n', '\\r']" = NEWLINE_SEQUENCE,
        keep_trailing_newline: bool = KEEP_TRAILING_NEWLINE,
        extensions: t.Sequence[str | type["Extension"]] = (),
        optimized: bool = True,
        undefined: type[Undefined] = Undefined,
        finalize: t.Callable[..., t.Any] | None = None,
        autoescape: bool | t.Callable[[str | None], bool] = False,
        loader: t.Optional["BaseLoader"] = None,
        cache_size: int = 400,
        auto_reload: bool = True,
        bytecode_cache: t.Optional["BytecodeCache"] = None,
        enable_async: bool = False,
    ):
```

--------------------------------

### Custom datetime filter for Jinja

Source: https://github.com/pallets/jinja/blob/main/docs/api.rst

Defines a filter that formats datetime objects using strftime. Register it in Environment.filters to use in templates. The filter accepts an optional format string.

```python
def datetime_format(value, format="%H:%M %d-%m-%y"):
    return value.strftime(format)

environment.filters["datetime_format"] = datetime_format
```

--------------------------------

### Template Designer Documentation > Macros

Source: https://github.com/pallets/jinja/blob/main/docs/templates.rst

Macros are comparable with functions in regular programming languages.  They
are useful to put often used idioms into reusable functions to not repeat
yourself (“DRY”).

Here’s a small example of a macro that renders a form element:

```html+jinja
{% macro input(name, value='', type='text', size=20) -%}
    <input type="{{ type }}" name="{{ name }}" value="{{
        value|e }}" size="{{ size }}">
{%- endmacro %}
```

The macro can then be called like a function in the namespace:

```html+jinja
<p>{{ input('username') }}</p>
<p>{{ input('password', type='password') }}</p>
```

If the macro was defined in a different template, you have to
[import](#import) it first.

Inside macros, you have access to three special variables:

`varargs`
: If more positional arguments are passed to the macro than accepted by the
  macro, they end up in the special `varargs` variable as a list of values.

`kwargs`
: Like `varargs` but for keyword arguments.  All unconsumed keyword
  arguments are stored in this special variable.

`caller`
: If the macro was called from a [call](#call) tag, the caller is stored
  in this variable as a callable macro.

Macros also expose some of their internal details.  The following attributes
are available on a macro object:

`name`
: The name of the macro.  `{{ input.name }}` will print `input`.

`arguments`
: A tuple of the names of arguments the macro accepts.

`catch_kwargs`
: This is `true` if the macro accepts extra keyword arguments (i.e.: accesses
  the special `kwargs` variable).

`catch_varargs`
: This is `true` if the macro accepts extra positional arguments (i.e.:
  accesses the special `varargs` variable).

`caller`
: This is `true` if the macro accesses the special `caller` variable and may
  be called from a [call](#call) tag.

If a macro name starts with an underscore, it’s not exported and can’t
be imported.

Due to how scopes work in Jinja, a macro in a child template does not
override a macro in a parent template. The following will output
“LAYOUT”, not “CHILD”.

```jinja
{% macro foo() %}LAYOUT{% endmacro %}
{% block body %}{% endblock %}
```

```jinja
{% extends 'layout.txt' %}
{% macro foo() %}CHILD{% endmacro %}
{% block body %}{{ foo() }}{% endblock %}
```

--------------------------------

### Load Template with get_template

Source: https://github.com/pallets/jinja/blob/main/docs/api.rst

Loads a template from the environment using the get_template() method.

```python
template = env.get_template("mytemplate.html")
```
