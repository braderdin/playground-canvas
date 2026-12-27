# tenacity — retry stop_after_attempt wait_exponential before_sleep

- Category: Python_Stdlib_Diagnostics_Data
- Library ID: /jd/tenacity
- Source: Context7 MCP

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

### wait_exponential

Source: https://github.com/jd/tenacity

Wait exponentially with a multiplier, base, and minimum. Defaults are 1, MAX_WAIT, 2, and 0.

```APIDOC
## wait_exponential

### Description
Wait exponentially with a multiplier, base, and minimum.

### Constructor
`wait_exponential(multiplier, max, exp_base, min)`

### Parameters
- `multiplier` (time_unit_type) - Optional - Multiplier for exponential wait. Default: 1.
- `max` (time_unit_type) - Optional - Maximum wait time. Default: MAX_WAIT.
- `exp_base` (float) - Optional - Base for exponentiation. Default: 2.
- `min` (time_unit_type) - Optional - Minimum wait time. Default: 0.

```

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

### Strategy constructor options > Stop strategies (`tenacity/stop.py`)

Source: https://github.com/jd/tenacity

| Constructor | Options | Defaults |
|-------------|---------|----------|
| `stop_after_attempt(max_attempt_number: int)` | `max_attempt_number` (required) | — |
| `stop_after_delay(max_delay: time_unit_type)` | `max_delay` (required; over-run by the final wait) | — |
| `stop_before_delay(max_delay: time_unit_type)` | `max_delay` (required; stops one attempt early) | — |
| `stop_when_event_set(event: threading.Event)` | `event` (required) | — |
| `stop_any(*stops)` / `stop_all(*stops)` | `stops` (varargs) | — |
| `stop_never` | — | — (module singleton) |
