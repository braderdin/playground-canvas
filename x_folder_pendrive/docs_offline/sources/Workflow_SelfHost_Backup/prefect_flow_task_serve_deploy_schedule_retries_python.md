# prefect — flow task serve deploy schedule retries python

- Category: Workflow_SelfHost_Backup
- Library ID: /prefecthq/prefect
- Source: Context7 MCP

### serve

Source: https://github.com/prefecthq/prefect/blob/main/docs/v3/api-ref/python/prefect-flows.mdx

Creates a deployment for the flow and starts a runner to monitor for scheduled work. Supports various scheduling options like interval, cron, rrule, and custom schedules.

```APIDOC
## serve

### Description
Creates a deployment for this flow and starts a runner to monitor for scheduled work.

### Method
serve

### Signature
```python
serve(self, name: Optional[str] = None, interval: Optional[Union[Iterable[Union[int, float, datetime.timedelta]], int, float, datetime.timedelta]] = None, cron: Optional[Union[Iterable[str], str]] = None, rrule: Optional[Union[Iterable[str], str]] = None, paused: Optional[bool] = None, schedule: Optional[Schedule] = None, schedules: Optional['FlexibleScheduleList'] = None, global_limit: Optional[Union[int, ConcurrencyLimitConfig, None]] = None, triggers: Optional[list[Union[DeploymentTriggerTypes, TriggerTypes]]] = None, parameters: Optional[dict[str, Any]] = None, description: Optional[str] = None, tags: Optional[list[str]] = None, version: Optional[str] = None, enforce_parameter_schema: bool = True, pause_on_shutdown: bool = True, print_starting_message: bool = True, limit: Optional[int] = None, webserver: bool = False, entrypoint_type: EntrypointType = EntrypointType.FILE_PATH) -> None
```

### Parameters
#### Request Body
- **name** (Optional[str]) - Optional - The name to give the created deployment. Defaults to the name of the flow.
- **interval** (Optional[Union[Iterable[Union[int, float, datetime.timedelta]], int, float, datetime.timedelta]]) - Optional - An interval on which to execute the deployment. Accepts a number or a timedelta object to create a single schedule. If a number is given, it will be interpreted as seconds. Also accepts an iterable of numbers or timedelta to create multiple schedules.
- **cron** (Optional[Union[Iterable[str], str]]) - Optional - A cron schedule string of when to execute runs of this deployment. Also accepts an iterable of cron schedule strings to create multiple schedules.
- **rrule** (Optional[Union[Iterable[str], str]]) - Optional - An rrule schedule string of when to execute runs of this deployment. Also accepts an iterable of rrule schedule strings to create multiple schedules.
- **triggers** (Optional[list[Union[DeploymentTriggerTypes, TriggerTypes]]]) - Optional - A list of triggers that will kick off runs of this deployment.
- **paused** (Optional[bool]) - Optional - Whether or not to set this deployment as paused.
- **schedule** (Optional[Schedule]) - Optional - A schedule object defining when to execute runs of this deployment. Used to provide additional scheduling options like `timezone` or `parameters`.
- **schedules** (Optional['FlexibleScheduleList']) - Optional - A list of schedule objects defining when to execute runs of this deployment. Used to define multiple schedules or additional scheduling options like `timezone`.
- **global_limit** (Optional[Union[int, ConcurrencyLimitConfig, None]]) - Optional - The maximum number of concurrent runs allowed across all served flow instances associated with the same deployment.
- **parameters** (Optional[dict[str, Any]]) - Optional - A dictionary of default parameter values to pass to runs of this deployment.
- **description** (Optional[str]) - Optional - A description for the created deployment. Defaults to the flow's description if not provided.
- **tags** (Optional[list[str]]) - Optional - A list of tags to associate with the created deployment for organizational purposes.
- **version** (Optional[str]) - Optional - A version for the created deployment. Defaults to the flow's version.
- **enforce_parameter_schema** (bool) - Optional - Whether or not the Prefect API should enforce the parameter schema for the created deployment.
- **pause_on_shutdown** (bool) - Optional - If True, provided schedule will be paused when the serve function is stopped. If False, the schedules will continue running.
- **print_starting_message** (bool) - Optional - Whether or not to print the starting message when flow is served.
- **limit** (Optional[int]) - Optional - The maximum number of runs that can be executed concurrently by the created runner; only applies to this served flow. To apply a limit across multiple served flows, use `global_limit`.
- **webserver** (bool) - Optional - Whether or not to start a monitoring webserver for this flow.
- **entrypoint_type** (EntrypointType) - Optional - Type of entrypoint to use for the deployment. When using a module path entrypoint, ensure that the module will be importable in the execution environment.

### Request Example
```python
from prefect import flow

@flow
def my_flow(name):
    print(f"hello {name}")

if __name__ == "__main__":
    my_flow.serve("example-deployment")
```

```python
from prefect import flow

@flow
def my_flow(name):
    print(f"hello {name}")

if __name__ == "__main__":
    my_flow.serve("example-deployment", interval=3600)
```
```

--------------------------------

### Configure retries for individual tasks

Source: https://github.com/prefecthq/prefect/blob/main/docs/v3/how-to-guides/workflows/retries.mdx

Limit retry scope to specific tasks in a workflow. The mercurial_task retries up to 4 times with a 5-second delay, while consistent_task does not retry.

```python
import random

import httpx
from prefect import flow, task


@task
def consistent_task() -> dict:
    print("I won't rerun even if the task after me fails")


@task(retries=4, retry_delay_seconds=5)
def mercurial_task() -> dict:
    # Will fail half of the time
    url = f"https://httpbin.org/status/{random.choice([200, 500])}"

    response = httpx.get(url)
    response.raise_for_status()
    

@flow
def my_workflow():
    consistent_task()
    mercurial_task()
```

--------------------------------

### Retries and error handling

Source: https://github.com/prefecthq/prefect/blob/main/docs/v3/how-to-guides/migrate/airflow.mdx

### Retries and error handling
Airflow DAGs often have retry settings either at the DAG level (`default_args`) or per task (e.g., `retries=3`). In Prefect, you can specify [retries](/v3/develop/write-flows#retries) for any task or flow.

Use `@task(retries=2, retry_delay_seconds=60)` to retry a task twice on failure, or `@flow(retries=1)` to retry the entire flow once. Prefect **distinguishes flow and task retries**—flow retries rerun all tasks, while task retries rerun only the failed task. Replace Airflow-specific error handling (`on_failure_callback`, sensors) with Prefect's **Retry**, **State Handlers**, or built-in failure notifications.

--------------------------------

### Migrate schedule argument to schedules in Flow.serve

Source: https://github.com/prefecthq/prefect/blob/main/docs/v3/how-to-guides/migrate/upgrade-to-prefect-3.mdx

Shows the Prefect 2.0 and Prefect 3.0 syntax for scheduling a flow with `serve`. In Prefect 3.0, the `schedule` argument is replaced by `schedules`, and the `IntervalSchedule` class is replaced by `Interval` from `prefect.schedules`.

```python
from datetime import timedelta
from prefect import flow
from prefect.client.schemas.schedules import IntervalSchedule

@flow
def my_flow():
    pass

my_flow.serve(
    name="my-flow",
    schedule=IntervalSchedule(interval=timedelta(minutes=1))
)
```

```python
from datetime import timedelta
from prefect import flow
from prefect.schedules import Interval

@flow
def my_flow():
    pass

my_flow.serve(
    name="my-flow",
    schedules=[Interval(timedelta(minutes=1))]
)
```

--------------------------------

### serve

Source: https://github.com/prefecthq/prefect/blob/main/docs/v3/api-ref/python/prefect-flows.mdx

Creates a deployment for this flow and starts a runner to monitor for scheduled work.

**Args:**
- `name`: The name to give the created deployment. Defaults to the name of the flow.
- `interval`: An interval on which to execute the deployment. Accepts a number or a
timedelta object to create a single schedule. If a number is given, it will be
interpreted as seconds. Also accepts an iterable of numbers or timedelta to create
multiple schedules.
- `cron`: A cron schedule string of when to execute runs of this deployment.
Also accepts an iterable of cron schedule strings to create multiple schedules.
- `rrule`: An rrule schedule string of when to execute runs of this deployment.
Also accepts an iterable of rrule schedule strings to create multiple schedules.
- `triggers`: A list of triggers that will kick off runs of this deployment.
- `paused`: Whether or not to set this deployment as paused.
- `schedule`: A schedule object defining when to execute runs of this deployment.
Used to provide additional scheduling options like `timezone` or `parameters`.
- `schedules`: A list of schedule objects defining when to execute runs of this deployment.
Used to define multiple schedules or additional scheduling options like `timezone`.
- `global_limit`: The maximum number of concurrent runs allowed across all served flow instances associated with the same deployment.
- `parameters`: A dictionary of default parameter values to pass to runs of this deployment.
- `description`: A description for the created deployment. Defaults to the flow's
description if not provided.
- `tags`: A list of tags to associate with the created deployment for organizational
purposes.
- `version`: A version for the created deployment. Defaults to the flow's version.
- `enforce_parameter_schema`: Whether or not the Prefect API should enforce the
parameter schema for the created deployment.
- `pause_on_shutdown`: If True, provided schedule will be paused when the serve function is stopped.
If False, the schedules will continue running.
- `print_starting_message`: Whether or not to print the starting message when flow is served.
- `limit`: The maximum number of runs that can be executed concurrently by the created runner; only applies to this served flow. To apply a limit across multiple served flows, use `global_limit`.
- `webserver`: Whether or not to start a monitoring webserver for this flow.
- `entrypoint_type`: Type of entrypoint to use for the deployment. When using a module path
entrypoint, ensure that the module will be importable in the execution environment.
