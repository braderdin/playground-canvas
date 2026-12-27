# structlog — contextvars ProcessorFormatter stdlib integration json

- Category: Observability_Logging_Tracing
- Library ID: /hynek/structlog
- Source: Context7 MCP

### Rendering using *structlog*-based formatters within `logging`

Source: https://github.com/hynek/structlog/blob/main/docs/standard-library.md

{class}`~structlog.stdlib.ProcessorFormatter` has two parts to its API:

1. On the *structlog* side, the {doc}`processor chain <processors>` must be configured to end with {func}`structlog.stdlib.ProcessorFormatter.wrap_for_formatter` as the renderer.
   It converts the processed event dictionary into something that `ProcessorFormatter` understands.

2. On the `logging` side, you must configure `ProcessorFormatter` as your formatter of choice.
   `logging` then calls `ProcessorFormatter`'s `format()` method.

   For that, `ProcessorFormatter` wraps a processor chain that is responsible for rendering your log entries to strings.

--------------------------------

### ProcessorFormatter

Source: https://github.com/hynek/structlog/blob/main/docs/api.rst

A `logging.Formatter` implementation that calls *structlog* processors on `logging.LogRecord`s. It can format log entries from both *structlog* and `logging`.

```APIDOC
## ProcessorFormatter

### Description
Call *structlog* processors on `logging.LogRecord`s. This is an implementation of a `logging.Formatter` that can be used to format log entries from both *structlog* and `logging`. Its static method `wrap_for_formatter` must be the final processor in *structlog*'s processor chain.

### Class
`class ProcessorFormatter(logging.Formatter)`

### Constructor
`__init__(self, processor: Processor | None=None, processors: Sequence[Processor] | None=(), foreign_pre_chain: Sequence[Processor] | None=None, keep_exc_info: bool=False, keep_stack_info: bool=False, logger: logging.Logger | None=None, pass_foreign_args: bool=False, use_get_message: bool=True, *args: Any, **kwargs: Any)`

### Parameters
- **processor** (Processor | None) - Optional - A single processor to use (alternative to `processors`).
- **processors** (Sequence[Processor] | None) - Optional - A chain of *structlog* processors used to process all log entries. The last one must render to a `str` which then gets passed on to `logging` for output.
- **foreign_pre_chain** (Sequence[Processor] | None) - Optional - If not `None`, it is used as a processor chain applied to **non**-*structlog* log entries before the event dictionary is passed to `processors`.
- **keep_exc_info** (bool) - Optional - Whether to keep exception info.
- **keep_stack_info** (bool) - Optional - Whether to keep stack info.
- **logger** (logging.Logger | None) - Optional - A logger instance.
- **pass_foreign_args** (bool) - Optional - Whether to pass foreign arguments.
- **use_get_message** (bool) - Optional - Whether to use `getMessage`.
- **args** (Any) - Optional - Additional positional arguments.
- **kwargs** (Any) - Optional - Additional keyword arguments.

### Notes
- The event dictionary contains two additional keys: `_record` (a `logging.LogRecord`) and `_from_structlog` (a `bool`).
- The static method `remove_processors_meta` can be added just before the renderer to remove these keys.
- Refer to :ref:`processor-formatter` for examples.
```

--------------------------------

### structlog.contextvars.merge_contextvars

Source: https://github.com/hynek/structlog/blob/main/docs/api.rst

A processor that merges in a global (context-local) context. Use as the first processor in structlog.configure.

```APIDOC
## structlog.contextvars.merge_contextvars

### Description
A processor that merges in a global (context-local) context. Use this as your first processor in `structlog.configure` to ensure context-local context is included in all log calls.

### Method
`def merge_contextvars(logger: WrappedLogger, method_name: str, event_dict: EventDict) -> EventDict`

```

--------------------------------

### Suggested configurations > Don't integrate

Source: https://github.com/hynek/structlog/blob/main/docs/standard-library.md

### Don't integrate

The most straight-forward option is to configure standard library `logging` close enough to what *structlog* is logging and leaving it at that.

Since these are usually log entries from third parties that don't take advantage of *structlog*'s features, this is surprisingly often a perfectly adequate approach.

For instance, if you log JSON in production, configure `logging` to use [*python-json-logger*] to make it print JSON too, and then tweak the configuration to match their outputs.
You can also use {class}`~structlog.stdlib.ProcessorFormatter` as a formatter for `logging` to get the same output for both *structlog* and `logging` log entries -- see [below](processor-formatter) for an example.

--------------------------------

### structlog.stdlib.ProcessorFormatter.wrap_for_formatter

Source: https://github.com/hynek/structlog/blob/main/docs/api.rst

Static method to wrap logger, name, and event_dict for formatter use.

```APIDOC
## `structlog.stdlib.ProcessorFormatter.wrap_for_formatter`

### Description
Wrap *logger*, *name*, and *event_dict*.

### Method
Static method

### Signature
```python
@staticmethod
def ProcessorFormatter.wrap_for_formatter(logger: logging.Logger, name: str, event_dict: EventDict) -> tuple[tuple[EventDict], dict[str, dict[str, Any]]]
```

### Parameters
- **logger** (logging.Logger) - Required - Logger to wrap.
- **name** (str) - Required - Name to wrap.
- **event_dict** (EventDict) - Required - Event dictionary to wrap.

### Returns
- tuple[tuple[EventDict], dict[str, dict[str, Any]]] - Wrapped data.
```
