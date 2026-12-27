# tenacity — retry stop_after_attempt wait_exponential retry_if_exception_type

- Category: Python_Stdlib_Diagnostics_Data
- Library ID: /jd/tenacity
- Source: Context7 MCP

### retry_if_exception_type

Source: https://github.com/jd/tenacity

Retry if the exception is of the given type(s). Defaults to Exception.

```APIDOC
## retry_if_exception_type

### Description
Retry if the exception is of the given type(s).

### Constructor
`retry_if_exception_type(exception_types)`

### Parameters
- `exception_types` (type[BaseException] | tuple[...]) - Optional - Exception types to match. Default: Exception.

```

--------------------------------

### stop_after_attempt

Source: https://github.com/jd/tenacity

Stop retrying after a maximum number of attempts. The max_attempt_number parameter is required.

```APIDOC
## stop_after_attempt

### Description
Stop retrying after a maximum number of attempts.

### Constructor
`stop_after_attempt(max_attempt_number: int)`

### Parameters
- `max_attempt_number` (int) - Required - Maximum number of attempts before stopping.

```

--------------------------------

### Strategy constructor options > Wait strategies (`tenacity/wait.py`)

Source: https://github.com/jd/tenacity

| Constructor | Options | Defaults |
|-------------|---------|----------|
| `wait_fixed(wait)` | `wait` (required) | — |
| `wait_none()` | — | — |
| `wait_random(min, max)` | `min`, `max` | `0`, `1` |
| `wait_combine(*strategies)` | `strategies` (varargs, summed) | — |
| `wait_chain(*strategies)` | `strategies` (varargs, at least 1) | — |
| `wait_exception(predicate)` | `predicate: Callable[[BaseException], float]` (required) | — |
| `wait_incrementing(start, increment, max)` | `start`, `increment`, `max` | `0`, `100`, `_utils.MAX_WAIT` (`sys.maxsize / 2`) |
| `wait_exponential(multiplier, max, exp_base, min)` | `multiplier`, `max`, `exp_base`, `min` | `1`, `MAX_WAIT`, `2`, `0` |
| `wait_random_exponential(...)` | inherits `wait_exponential` | same as `wait_exponential` |
| `wait_full_jitter` | alias of `wait_random_exponential` | — |
| `wait_exponential_jitter(initial, max, exp_base, jitter, min, multiplier)` | all listed | `1`, `MAX_WAIT`, `2`, `1`, `0`, `1` (`initial` deprecated) |

--------------------------------

### Retrying class constructor parameters

Source: https://github.com/jd/tenacity/blob/main/tenacity/__init__.py

BaseRetrying.__init__ (inherited by the Retrying class) defines the constructor keywords: sleep (custom sleep function), stop (e.g. stop_after_attempt), wait (e.g. wait_incrementing), retry (defaults to retry_if_exception_type()) and reraise. This shows exactly how a Retrying object is configured with those options.

```python
class BaseRetrying(ABC):
    def __init__(
        self,
        sleep: t.Callable[[int | float], None] = sleep,
        stop: "StopBaseT" = stop_never,
        wait: "WaitBaseT" = wait_none(),
        retry: "RetryBaseT" = retry_if_exception_type(),
        before: t.Callable[["RetryCallState"], None] = before_nothing,
        after: t.Callable[["RetryCallState"], None] = after_nothing,
        before_sleep: t.Callable[["RetryCallState"], None] | None = None,
        reraise: bool = False,
        retry_error_cls: type[RetryError] = RetryError,
        retry_error_callback: t.Callable[["RetryCallState"], t.Any] | None = None,
        name: str | None = None,
        enabled: bool = True,
    ) -> None:
        self.sleep = sleep
        self.stop = stop
        self.wait = wait_none() if _is_no_wait(wait) else wait
        self.retry = retry
        self.before = before
        self.after = after
        self.before_sleep = before_sleep
        self.reraise = reraise
        self._local = threading.local()
        self.retry_error_cls = retry_error_cls
        self.retry_error_callback = retry_error_callback
        self._name = name
        self.enabled = enabled
```

--------------------------------

### Strategy constructor options > Retry strategies (`tenacity/retry.py`, `tenacity/asyncio/retry.py`)

Source: https://github.com/jd/tenacity

| Constructor | Options | Defaults |
|-------------|---------|----------|
| `retry_if_exception_type(exception_types)` | `exception_types: type[BaseException] \| tuple[...]` | `Exception` |
| `retry_if_not_exception_type(exception_types)` | same | `Exception` |
| `retry_unless_exception_type(exception_types)` | same | `Exception` |
| `retry_if_exception_cause_type(exception_types)` | same | `Exception` |
| `retry_if_exception(predicate)` | `predicate: Callable[[BaseException], bool]` (required) | — |
| `retry_if_result(predicate)` | `predicate: Callable[[Any], bool]` (required) | — |
| `retry_if_not_result(predicate)` | `predicate` (required) | — |
| `retry_if_exception_message(message, match)` | `message: str \| None`, `match: str \| re.Pattern \| None` | exactly one required |
| `retry_if_not_exception_message(message, match)` | same | exactly one required |
| `retry_any(*retries)` / `retry_all(*retries)` | `retries` (varargs) | — |
| `retry_always` / `retry_never` | — | module singletons |
| async: `async_retry_base`, `retry_if_exception(predicate: Callable[[BaseException], Awaitable[bool]])`, `retry_if_result(predicate: Callable[[Any], Awaitable[bool]])`, `retry_any(*retries)`, `retry_all(*retries)` | predicates awaitable | — |
