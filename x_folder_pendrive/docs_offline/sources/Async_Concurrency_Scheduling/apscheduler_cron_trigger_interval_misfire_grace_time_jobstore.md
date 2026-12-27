# apscheduler — cron trigger interval misfire_grace_time jobstore

- Category: Async_Concurrency_Scheduling
- Library ID: /agronholm/apscheduler
- Source: Context7 MCP

### Configuring tasks > Controlling how much a job can be started late

Source: https://github.com/agronholm/apscheduler/blob/master/docs/userguide.rst

**Option**: `misfire_grace_time`

This option applies to scheduled jobs. Some tasks are time sensitive, and should not be run at all if they fail to be started on time (like, for example, if the scheduler(s) were down while they were supposed to be running the scheduled jobs). When a scheduler acquires jobs, the data store discards any jobs that have passed their start deadlines (scheduled time + `misfire_grace_time`). Such jobs are released with the outcome of `missed_start_deadline`.

--------------------------------

### From v2.x to v3.0 > Scheduler changes

Source: https://github.com/agronholm/apscheduler/blob/master/docs/migration.rst

### Scheduler changes

* The concept of “standalone mode” is gone. For `standalone=True`, use
  `BlockingScheduler` instead, and for `standalone=False`, use
  `BackgroundScheduler`. BackgroundScheduler matches the old default semantics.
* Job defaults (like `misfire_grace_time` and `coalesce`) must now be passed in a
  dictionary as the `job_defaults` option to `BaseScheduler.configure()`. When
  supplying an ini-style configuration as the first argument, they will need a
  corresponding `job_defaults.` prefix.
* The configuration key prefix for job stores was changed from `jobstore.` to
  `jobstores.` to match the dict-style configuration better.
* The `max_runs` option has been dropped since the run counter could not be reliably
  preserved when replacing a job with another one with the same ID. To make up for this,
  the `end_date` option was added to cron and interval triggers.
* The old thread pool is gone, replaced by `ThreadPoolExecutor`.
  This means that the old `threadpool` options are no longer valid.
* The trigger-specific scheduling methods have been removed entirely from the scheduler.
  Use the generic `BaseScheduler.add_job()` method or the
  `@BaseScheduler.scheduled_job` decorator instead. The signatures of these methods
  were changed significantly.
* The `shutdown_threadpool` and `close_jobstores` options have been removed from the
  `BaseScheduler.shutdown()` method.
  Executors and job stores are now always shut down on scheduler shutdown.
* `Scheduler.unschedule_job()` and `Scheduler.unschedule_func()` have been replaced
  by `BaseScheduler.remove_job()`. You can also unschedule a job by using the job
  handle returned from `BaseScheduler.add_job()`.

--------------------------------

### Coalescing missed fire times and misfire grace time handling

Source: https://github.com/agronholm/apscheduler/blob/master/src/apscheduler/_schedulers/async_.py

The scheduler's acquisition loop computes all due fire times for a schedule, keeping only the latest (or all, depending on the CoalescePolicy) when multiple fire times were missed since the last processing, and derives a start deadline by adding misfire_grace_time to each fire time, which is later used to reject jobs that are too late.

```python
                            # Only keep all the fire times if coalesce policy = "all"
                            if schedule.coalesce is CoalescePolicy.all:
                                fire_times.append(fire_time)
                            elif schedule.coalesce is CoalescePolicy.latest:
                                fire_times[0] = fire_time

                        # Add one or more jobs to the job queue
                        # ...
                            if schedule.misfire_grace_time is None:
                                start_deadline: datetime | None = None
                            else:
                                start_deadline = fire_time + schedule.misfire_grace_time
```

--------------------------------

### TaskDefaults (job_defaults) with max_running_jobs, misfire_grace_time defaults; Schedule coalesce default

Source: https://github.com/agronholm/apscheduler/blob/master/src/apscheduler/_structures.py

TaskDefaults.max_running_jobs defaults to 1 and TaskDefaults.misfire_grace_time defaults to None. Schedule.coalesce defaults to CoalescePolicy.latest. These replace the 2.x job_defaults mechanism.

```python
@attrs.define(kw_only=True)
class TaskDefaults:
    job_executor: str | UnsetValue = attrs.field(
        validator=if_not_unset(instance_of(str)), default=unset
    )
    max_running_jobs: int | None | UnsetValue = attrs.field(
        validator=optional(instance_of(int)), default=1
    )
    misfire_grace_time: timedelta | None = attrs.field(
        converter=as_timedelta,
        validator=optional(instance_of(timedelta)),
        default=None,
    )
    metadata: MetadataType = attrs.field(validator=valid_metadata, factory=dict)


@attrs.define(kw_only=True, order=False)
class Schedule:
    coalesce: CoalescePolicy = attrs.field(
        default=CoalescePolicy.latest,
        converter=as_enum(CoalescePolicy),
        validator=instance_of(CoalescePolicy),
        on_setattr=frozen,
    )
```

--------------------------------

### Per-task concurrency limit and misfire grace time (closest equivalent to v3's max_instances)

Source: https://github.com/agronholm/apscheduler/blob/master/src/apscheduler/_structures.py

The v3 per-job ``max_instances`` option was removed in the APScheduler 4 rewrite; the code that now limits how many instances may run concurrently is Task.max_running_jobs ("maximum number of instances of this task that are allowed to run concurrently"). Task.misfire_grace_time carries over the v3 misfire concept of how late jobs created for the task may start relative to the scheduled run time.

```python
    :var int | None max_running_jobs: maximum number of instances of this task that are
        allowed to run concurrently
    :var ~datetime.timedelta | None misfire_grace_time: maximum number of seconds the
        run time of jobs created for this task are allowed to be late, compared to the
        scheduled run time
    :var metadata: key-value pairs for storing JSON compatible custom information
    """

    id: str = attrs.field(validator=[instance_of(str), min_len(1)], on_setattr=frozen)
    func: str | None = attrs.field(
        validator=optional(and_(instance_of(str), matches_re(r".+:.+"))),
        on_setattr=frozen,
    )
    job_executor: str = attrs.field(validator=instance_of(str), on_setattr=frozen)
    max_running_jobs: int | None = attrs.field(
        default=None,
        validator=optional(and_(instance_of(int), gt(0))),
        on_setattr=frozen,
    )
    misfire_grace_time: timedelta | None = attrs.field(
        default=None,
        converter=as_timedelta,
        validator=optional(instance_of(timedelta)),
        on_setattr=frozen,
    )
```
