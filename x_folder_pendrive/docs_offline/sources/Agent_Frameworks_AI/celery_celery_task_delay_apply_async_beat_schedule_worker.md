# celery — Celery task delay apply_async beat schedule worker

- Category: Agent_Frameworks_AI
- Library ID: /celery/celery
- Source: Context7 MCP

### Calling Tasks

Source: https://github.com/celery/celery/blob/main/docs/getting-started/next-steps.rst

You can call a task using the `delay()` method:

```pycon
>>> from proj.tasks import add

>>> add.delay(2, 2)
```

This method is actually a star-argument shortcut to another method called
`apply_async()`:

```pycon
>>> add.apply_async((2, 2))
```

The latter enables you to specify execution options like the time to run
(countdown), the queue it should be sent to, and so on:

```pycon
>>> add.apply_async((2, 2), queue='lopri', countdown=10)
```

In the above example the task will be sent to a queue named `lopri` and the
task will execute, at the earliest, 10 seconds after the message was sent.

Applying the task directly will execute the task in the current process,
so that no message is sent:

```pycon
>>> add(2, 2)
4
```

These three methods - `delay()`, `apply_async()`, and applying
(`__call__`), make up the Celery calling API, which is also used for
signatures.

A more detailed overview of the Calling API can be found in the
[Calling User Guide](../userguide/calling.md#guide-calling).

--------------------------------

### Call a task with delay()

Source: https://github.com/celery/celery/blob/main/docs/getting-started/next-steps.rst

Use the delay() method to call a task asynchronously. It is a star-argument shortcut to apply_async().

```pycon
>>> from proj.tasks import add

>>> add.delay(2, 2)
```

--------------------------------

### Schedule a group workflow with add_periodic_task

Source: https://github.com/celery/celery/blob/main/docs/userguide/periodic-tasks.rst

Wrap a group workflow in a regular task to schedule it periodically, because beat schedules a single task by name and cannot accept a group signature directly. The wrapper dispatches the workflow with apply_async() and returns immediately; do not call get() inside the task to avoid blocking a worker.

```python
from celery import Celery, group

app = Celery()

@app.task
def add(x, y):
    return x + y

@app.task
def run_add_group():
    group(add.s(i, i) for i in range(10)).apply_async()

@app.on_after_configure.connect
def setup_periodic_tasks(sender: Celery, **kwargs):
    sender.add_periodic_task(30.0, run_add_group.s(), name='add group every 30')
```

--------------------------------

### Call a task with apply_async()

Source: https://github.com/celery/celery/blob/main/docs/getting-started/next-steps.rst

Use apply_async() to call a task with execution options. It accepts positional arguments as a tuple.

```pycon
>>> add.apply_async((2, 2))
```

--------------------------------

### Configure crontab schedule for a task

Source: https://github.com/celery/celery/blob/main/docs/userguide/periodic-tasks.rst

Use the crontab schedule type to execute a task at a specific time of day or day of the week. This example runs the 'tasks.add' task every Monday morning at 7:30 a.m. with arguments (16, 16).

```python
from celery.schedules import crontab

app.conf.beat_schedule = {
    # Executes every Monday morning at 7:30 a.m.
    'add-every-monday-morning': {
        'task': 'tasks.add',
        'schedule': crontab(hour=7, minute=30, day_of_week=1),
        'args': (16, 16),
    },
}
```
