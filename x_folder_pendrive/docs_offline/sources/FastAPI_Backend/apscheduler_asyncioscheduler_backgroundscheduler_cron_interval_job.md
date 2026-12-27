# apscheduler — AsyncIOScheduler BackgroundScheduler cron interval job

- Category: FastAPI_Backend
- Library ID: /agronholm/apscheduler
- Source: Context7 MCP

### Migrating from previous versions of APScheduler > From v3.x to v4.0 > Scheduler changes

Source: https://github.com/agronholm/apscheduler/blob/master/docs/migration.rst

The `add_job()` method is now `add_schedule()`. The scheduler still has
a method named `add_job()`, but this is meant for making one-off runs of
a task. Previously you would have had to call `add_job()` with a
`DateTrigger` using the current time as the run time.

The two most commonly used schedulers, `BlockingScheduler` and
`BackgroundScheduler`, have often caused confusion among users and have thus been
combined into `Scheduler`. This new unified scheduler class has two methods that
replace the `start()` method used previously: `run_until_stopped()` and
`start_in_background()`. The former should be used if you previously used
`BlockingScheduler`, and the latter if you used `BackgroundScheduler`.

The asyncio scheduler has been replaced with a more generic `AsyncScheduler`,
which is based on [AnyIO](https://pypi.org/project/anyio/) and thus also supports [Trio](https://pypi.org/project/trio/) in addition to `asyncio`.
The API of the async scheduler differs somewhat from its synchronous counterpart. In
particular, it **requires** itself to be used as an async context manager – whereas with
the synchronous scheduler, use as a context manager is recommended but not required.

All other scheduler implementations have been dropped because they were either too
burdensome to support, or did not seem necessary anymore. Some of the dropped
implementations (particularly Qt) are likely to be re-added before v4.0 final.

Schedulers no longer support multiple data stores. If you need this capability, you
should run multiple schedulers instead.

Configuring and running the scheduler has been radically simplified. The `configure()`
method is gone, and all configuration is now passed as keyword arguments to the
scheduler class.

--------------------------------

### FastAPI lifespan integration for the scheduler (start, interval job, shutdown)

Source: https://github.com/agronholm/apscheduler/blob/master/examples/web/asgi_fastapi.py

This repo (APScheduler v4) removed BackgroundScheduler, merging it into the unified Scheduler/AsyncScheduler classes, where start() became start_in_background(), add_job() for recurring jobs became add_schedule() with an IntervalTrigger, and shutdown is handled by exiting the 'async with scheduler:' context manager. This official example shows the complete pattern inside a FastAPI lifespan: create the scheduler, start it in the background, add an interval schedule, and have the context manager shut it down when the app stops.

```python
"""
Example demonstrating use with the FastAPI web framework.

Requires the "postgresql" service to be running.
To install prerequisites: pip install sqlalchemy asycnpg fastapi uvicorn
To run: uvicorn asgi_fastapi:app

It should print a line on the console on a one-second interval while running a
basic web app at http://localhost:8000.
"""

from __future__ import annotations

from collections.abc import AsyncGenerator
from contextlib import asynccontextmanager
from datetime import datetime

from fastapi import FastAPI
from fastapi.responses import PlainTextResponse, Response
from sqlalchemy.ext.asyncio import create_async_engine

from apscheduler import AsyncScheduler
from apscheduler.datastores.sqlalchemy import SQLAlchemyDataStore
from apscheduler.eventbrokers.asyncpg import AsyncpgEventBroker
from apscheduler.triggers.interval import IntervalTrigger


def tick():
    print("Hello, the time is", datetime.now())


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None]:
    engine = create_async_engine(
        "postgresql+asyncpg://postgres:secret@localhost/testdb"
    )
    data_store = SQLAlchemyDataStore(engine)
    event_broker = AsyncpgEventBroker.from_async_sqla_engine(engine)
    scheduler = AsyncScheduler(data_store, event_broker)

    async with scheduler:
        await scheduler.add_schedule(tick, IntervalTrigger(seconds=1), id="tick")
        await scheduler.start_in_background()
        yield


async def root() -> Response:
    return PlainTextResponse("Hello, world!")


app = FastAPI(lifespan=lifespan)
app.add_api_route("/", root)

```

--------------------------------

### Adding interval async jobs with coalesce (AsyncScheduler.add_schedule)

Source: https://github.com/agronholm/apscheduler/blob/master/src/apscheduler/_schedulers/async_.py

This repo is APScheduler 4.x, where AsyncIOScheduler became AsyncScheduler and interval-triggered jobs are registered with add_schedule(func, IntervalTrigger(...), coalesce=...) rather than add_job. The signature shows the trigger argument for interval scheduling and the schedule-level coalesce parameter (defaulting to CoalescePolicy.latest).

```python
    async def add_schedule(
        self,
        func_or_task_id: TaskType,
        trigger: Trigger,
        *,
        id: str | None = None,
        args: Iterable[Any] | None = None,
        kwargs: Mapping[str, Any] | None = None,
        paused: bool = False,
        coalesce: CoalescePolicy = CoalescePolicy.latest,
```

--------------------------------

### Running the scheduler

Source: https://github.com/agronholm/apscheduler/blob/master/docs/userguide.rst

The [scheduler]() comes in two flavors: synchronous and asynchronous. The synchronous
scheduler actually runs an asynchronous scheduler behind the scenes in a dedicated
thread, so if your app runs on `asyncio` or [Trio](https://trio.readthedocs.io/en/stable/), you should prefer the
asynchronous scheduler.

The scheduler can run either in the foreground, blocking on a call to
`run_until_stopped()`, or in the background where it does its work while
letting the rest of the program run.

If the only intent of your program is to run scheduled tasks, then you should start the
scheduler with `run_until_stopped()`. But if you need to do other things
too, then you should call `start_in_background()` before running the rest
of the program.

In almost all cases, the scheduler should be used as a context manager. This initializes
the underlying [data store]() and [event broker](), allowing you to use the scheduler for
manipulating [tasks](#task), [schedules](#schedule) and jobs prior to starting
the processing of schedules and jobs. Exiting the context manager will shut down the
scheduler and its underlying services. This mode of operation is mandatory for the
asynchronous scheduler when running it in the background, but it is preferred for the
synchronous scheduler too.

As a special consideration (for use with [WSGI](https://wsgi.readthedocs.io/en/latest/what.html) based web frameworks), the synchronous
scheduler can be run in the background without being used as a context manager. In this
scenario, the scheduler adds an `atexit` hook that will perform an orderly shutdown
of the scheduler before the process terminates.

#### WARNING
If you start the scheduler in the background and let the script finish
execution, the scheduler will automatically shut down as well.

--------------------------------

### Scheduling tasks

Source: https://github.com/agronholm/apscheduler/blob/master/docs/userguide.rst

To create a schedule for running a task, you need, at the minimum:

* A preconfigured [task](), OR a [callable]() to be run
* A [trigger]()

If you’ve configured a task (as per the previous section), you can pass the task object
or its ID to `Scheduler.add_schedule()`. As a shortcut, you can pass a [callable]()
instead, in which case a task will be automatically created for you if necessary.

If the callable you’re trying to schedule is either a lambda or a nested function, then
you need to explicitly create a task beforehand, as it is not possible to create a
reference (`package.module:varname`) to these types of callables.

The trigger determines the scheduling logic for your schedule. In other words, it is
used to calculate the datetimes on which the task will be run. APScheduler comes with a
number of built-in trigger classes:

* `DateTrigger`:
  use when you want to run the task just once at a certain point of time
* `IntervalTrigger`:
  use when you want to run the task at fixed intervals of time
* `CronTrigger`:
  use when you want to run the task periodically at certain time(s) of day
* `CalendarIntervalTrigger`:
  use when you want to run the task on calendar-based intervals, at a specific time of
  day
