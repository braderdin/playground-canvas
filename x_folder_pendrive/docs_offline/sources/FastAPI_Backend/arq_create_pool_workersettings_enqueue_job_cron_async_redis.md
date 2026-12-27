# arq — create_pool WorkerSettings enqueue_job cron async redis

- Category: FastAPI_Backend
- Library ID: /python-arq/arq
- Source: Context7 MCP

### Configure arq WorkerSettings with functions, cron, and Redis

Source: https://github.com/python-arq/arq/blob/main/_autodocs/configuration.md

Full worker configuration for arq, defining functions, cron jobs, Redis settings, queue name, and various worker options. Run with `arq myapp.worker:WorkerSettings` (plus `-v`, `--burst`, `--check`, `--watch`).

```python
from arq import cron, func
from arq.connections import RedisSettings

async def job(ctx, url: str): ...
async def scheduled(ctx): ...

class WorkerSettings:
    functions = [func(job, timeout=120, keep_result=600, max_tries=3)]
    cron_jobs = [cron(scheduled, hour={9, 17}, minute=0)]
    redis_settings = RedisSettings(host='redis.internal', port=6379, database=1)
    queue_name = 'myapp:queue'
    max_jobs = 20
    poll_delay = 0.2
    allow_abort_jobs = True
    job_completion_wait = 25          # Kubernetes graceful shutdown
    timezone = None                   # system timezone for cron
```

--------------------------------

### Simple arq usage with WorkerSettings

Source: https://github.com/python-arq/arq/blob/main/docs/index.rst

Complete example showing how to define a worker with startup/shutdown coroutines and enqueue jobs. It connects to Redis using default settings (localhost:6379, no password) and enqueues three URLs. The WorkerSettings class is used by the arq CLI.

```default
import asyncio
from httpx import AsyncClient
from arq import create_pool
from arq.connections import RedisSettings

# Here you can configure the Redis connection.
# The default is to connect to localhost:6379, no password.
REDIS_SETTINGS = RedisSettings()

async def download_content(ctx, url):
    session: AsyncClient = ctx['session']
    response = await session.get(url)
    print(f'{url}: {response.text:.80}...')
    return len(response.text)

async def startup(ctx):
    ctx['session'] = AsyncClient()

async def shutdown(ctx):
    await ctx['session'].aclose()

async def main():
    redis = await create_pool(REDIS_SETTINGS)
    for url in ('https://facebook.com', 'https://microsoft.com', 'https://github.com'):
        await redis.enqueue_job('download_content', url)

# WorkerSettings defines the settings to use when creating the work,
# It's used by the arq CLI.
# redis_settings might be omitted here if using the default settings
# For a list of all available settings, see https://arq-docs.helpmanual.io/#arq.worker.Worker
class WorkerSettings:
    functions = [download_content]
    on_startup = startup
    on_shutdown = shutdown
    redis_settings = REDIS_SETTINGS

if __name__ == '__main__':
    asyncio.run(main())
```

--------------------------------

### ArqRedis.enqueue_job

Source: https://github.com/python-arq/arq/blob/main/_autodocs/api-reference/connections.md

The primary API for adding jobs to the queue. It serializes the job payload, stores it in Redis, and adds it to the queue sorted set within a transaction.

```APIDOC
## enqueue_job

### Description
The primary API for adding jobs to the queue. Writes the serialized payload to `arq:job:<job_id>` with `psetex` and adds `{job_id: score}` to the queue sorted set inside a WATCH/MULTI/EXEC transaction.

### Method
async

### Signature

```python
async def enqueue_job(
    self,
    function: str,
    *args: Any,
    _job_id: Optional[str] = None,
    _queue_name: Optional[str] = None,
    _defer_until: Optional[datetime] = None,
    _defer_by: Union[None, int, float, timedelta] = None,
    _expires: Union[None, int, float, timedelta] = None,
    _job_try: Optional[int] = None,
    **kwargs: Any,
) -> Optional[Job]:
```

### Parameters
- `function` (str) - Required - Name of the function to call (matches the name registered on the worker)
- `*args` (Any) - Optional - Positional arguments passed to the job coroutine
- `_job_id` (Optional[str]) - Optional - Custom job id; also enforces uniqueness — enqueueing an existing id returns `None`
- `_queue_name` (Optional[str]) - Optional - Queue name; defaults to `self.default_queue_name`
- `_defer_until` (Optional[datetime]) - Optional - Run the job at this datetime (sets the sorted-set score)
- `_defer_by` (Union[None, int, float, timedelta]) - Optional - Run the job after this delay (seconds or `timedelta`)
- `_expires` (Union[None, int, float, timedelta]) - Optional - Do not start/retry the job after this duration; defaults to deferring time + `expires_extra_ms`
- `_job_try` (Optional[int]) - Optional - Retry count to record; useful when re-enqueueing jobs within a job
- `**kwargs` (Any) - Optional - Keyword arguments passed to the job coroutine

### Returns
- `Optional[Job]` - a `Job` handle, or `None` when a job with the same `_job_id` already exists (the transaction catches `WatchError`).

### Raises
- `RuntimeError("use either 'defer_until' or 'defer_by' or neither, not both")` if both `_defer_until` and `_defer_by` are given.

### Example

```python
import asyncio
from arq import create_pool
from arq.connections import RedisSettings
from datetime import timedelta

async def main():
    redis = await create_pool(RedisSettings())
    job = await redis.enqueue_job('download_content', 'https://github.com')
    result = await job.result(timeout=30)
    print(result)

asyncio.run(main())
```

```python
# unique job / deferred execution / error handling
job = await redis.enqueue_job('cleanup', _job_id='cleanup-daily', _defer_by=timedelta(hours=1))
if job is None:
    print('job with this id already queued')
```
```

--------------------------------

### cron

Source: https://github.com/python-arq/arq/blob/main/_autodocs/api-reference/cron.md

Factory function that creates a CronJob from a coroutine and schedule parameters. It is used to define scheduled jobs in the arq worker settings.

```APIDOC
## `cron`

### Description
Factory that builds a `CronJob` from a coroutine (or import string) and schedule parameters.

### Signature
```python
def cron(
    coroutine: Union[str, WorkerCoroutine],
    *,
    name: Optional[str] = None,
    month: OptionType = None,
    day: OptionType = None,
    weekday: WeekdayOptionType = None,
    hour: OptionType = None,
    minute: OptionType = None,
    second: OptionType = 0,
    microsecond: int = 123_456,
    run_at_startup: bool = False,
    unique: bool = True,
    job_id: Optional[str] = None,
    timeout: Optional[SecondsTimedelta] = None,
    keep_result: Optional[float] = 0,
    keep_result_forever: Optional[bool] = False,
    max_tries: Optional[int] = 1,
) -> CronJob:
```

### Parameters
- `coroutine` (Union[str, WorkerCoroutine]) - Required - Coroutine to run; a `str` is imported and the default name becomes `'cron:' + coroutine`
- `name` (Optional[str]) - Optional - Job name; default `'cron:' + coroutine.__qualname__`
- `month` (OptionType) - Optional - Month(s) to run, 1–12
- `day` (OptionType) - Optional - Day(s) of month, 1–31
- `weekday` (WeekdayOptionType) - Optional - Weekday(s), 0–6 or `mon`–`sun`
- `hour` (OptionType) - Optional - Hour(s), 0–23
- `minute` (OptionType) - Optional - Minute(s), 0–59
- `second` (OptionType) - Optional - Second(s), 0–59
- `microsecond` (int) - Optional - Microsecond(s); avoids the busy top of each second
- `run_at_startup` (bool) - Optional - Also run when the worker starts
- `unique` (bool) - Optional - Only run once per scheduled time even with multiple workers
- `job_id` (Optional[str]) - Optional - Fixed job id, e.g. to span multiple schedules
- `timeout` (Optional[SecondsTimedelta]) - Optional - Job timeout
- `keep_result` (Optional[float]) - Optional - Duration to keep the result for (default: results not kept)
- `keep_result_forever` (Optional[bool]) - Optional - Keep results forever
- `max_tries` (Optional[int]) - Optional - Maximum number of tries

### Raises
- `RuntimeError(f'{coroutine_} is not a coroutine function')` when `inspect.iscoroutinefunction` fails.

### Usage

The standard pattern is a list of `cron(...)` jobs on `WorkerSettings.cron_jobs`:

```python
from arq import cron

async def run_regularly(ctx):
    print('running the scheduled job')

class WorkerSettings:
    cron_jobs = [
        cron(run_regularly, hour={9, 12, 18}, minute=12),
        cron(run_regularly, weekday='mon', hour=0, minute=0, run_at_startup=True),
        cron(run_regularly, hour=0, minute=0, keep_result=3600, max_tries=3),
    ]
```

The worker enqueues the cron job at (or just after) each matching instant via `Worker.run_cron()`; with `unique=True` multiple workers will only enqueue one job per scheduled time.
```

--------------------------------

### Usage example: defining cron jobs in WorkerSettings

Source: https://github.com/python-arq/arq/blob/main/_autodocs/api-reference/cron.md

Shows the standard pattern of defining a list of `cron(...)` jobs on `WorkerSettings.cron_jobs`. The worker enqueues each job at its scheduled time; with `unique=True` only one job is enqueued per time even with multiple workers.

```python
from arq import cron

async def run_regularly(ctx):
    print('running the scheduled job')

class WorkerSettings:
    cron_jobs = [
        cron(run_regularly, hour={9, 12, 18}, minute=12),
        cron(run_regularly, weekday='mon', hour=0, minute=0, run_at_startup=True),
        cron(run_regularly, hour=0, minute=0, keep_result=3600, max_tries=3),
    ]
```
