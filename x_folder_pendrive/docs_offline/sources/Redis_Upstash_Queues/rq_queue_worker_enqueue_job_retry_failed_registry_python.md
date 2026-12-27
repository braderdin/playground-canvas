# rq — queue worker enqueue job retry failed registry python

- Category: Redis_Upstash_Queues
- Library ID: /rq/rq
- Source: Context7 MCP

### Retry failed jobs with Retry(max) and Retry(max, interval)

Source: https://github.com/rq/rq/blob/master/README.md

Retries failed jobs up to a maximum number of times. The first example requeues immediately; the second uses configurable intervals between retries.

```python
from rq import Retry

# Retry up to 3 times, failed job will be requeued immediately
queue.enqueue(say_hello, retry=Retry(max=3))

# Retry up to 3 times, with configurable intervals between retries
queue.enqueue(say_hello, retry=Retry(max=3, interval=[10, 30, 60]))
```

--------------------------------

### Requeue failed jobs manually

Source: https://github.com/rq/rq/blob/master/docs/docs/jobs.md

Shows how to manually requeue failed jobs from the FailedJobRegistry using registry.get_job_ids() and registry.requeue(). After requeueing, the registry is empty.

```python
from redis import Redis
from rq import Queue

connection = Redis()
queue = Queue(connection=connection)
registry = queue.failed_job_registry

# This is how to get jobs from FailedJobRegistry
for job_id in registry.get_job_ids():
    registry.requeue(job_id)  # Puts job back in its original queue

assert len(registry) == 0  # Registry will be empty when job is requeued
```

--------------------------------

### Configure job retries with Retry object

Source: https://github.com/rq/rq/blob/master/docs/docs/exceptions.md

Configure retries for a job using the Retry object. The max argument sets the number of retries, and interval can be a number of seconds or a list of intervals. If interval is used, workers must be run with the --with-scheduler argument.

```python
from redis import Redis
from rq import Retry, Queue

from somewhere import my_func

queue = Queue(connection=redis)
# Retry up to 3 times, failed job will be requeued immediately
queue.enqueue(my_func, retry=Retry(max=3))

# Retry up to 3 times, with 60 seconds interval in between executions
queue.enqueue(my_func, retry=Retry(max=3, interval=60))

# Retry up to 3 times, with longer interval in between retries
queue.enqueue(my_func, retry=Retry(max=3, interval=[10, 30, 60]))
```

--------------------------------

### RQ: Exceptions & Retries > Retrying Failed Jobs

Source: https://github.com/rq/rq/blob/master/docs/docs/exceptions.md

```python
from redis import Redis
from rq import Retry, Queue

from somewhere import my_func

queue = Queue(connection=redis)
# Retry up to 3 times, failed job will be requeued immediately
queue.enqueue(my_func, retry=Retry(max=3))

# Retry up to 3 times, with 60 seconds interval in between executions
queue.enqueue(my_func, retry=Retry(max=3, interval=60))

# Retry up to 3 times, with longer interval in between retries
queue.enqueue(my_func, retry=Retry(max=3, interval=[10, 30, 60]))
```

--------------------------------

### FailedJobRegistry.requeue(job_id)

Source: https://github.com/rq/rq/blob/master/docs/docs/jobs.md

Requeues a failed job back to its original queue. After requeuing, the job is removed from the failed job registry.

```APIDOC
## FailedJobRegistry.requeue(job_id)

### Description
Requeues a failed job back to its original queue. After requeuing, the job is removed from the failed job registry.

### Method
N/A (Python method)

### Endpoint
N/A

### Parameters
- **job_id** (str) - Required - The ID of the job to requeue.

### Response
No return value.

### Request Example
```python
from redis import Redis
from rq import Queue

connection = Redis()
queue = Queue(connection=connection)
registry = queue.failed_job_registry

# This is how to get jobs from FailedJobRegistry
for job_id in registry.get_job_ids():
    registry.requeue(job_id)  # Puts job back in its original queue

assert len(registry) == 0  # Registry will be empty when job is requeued
```
```
