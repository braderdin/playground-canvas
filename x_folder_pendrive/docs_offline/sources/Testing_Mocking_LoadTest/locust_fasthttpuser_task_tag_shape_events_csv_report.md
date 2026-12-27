# locust — FastHttpUser task tag shape events csv report

- Category: Testing_Mocking_LoadTest
- Library ID: /locustio/locust
- Source: Context7 MCP

### Command Line Options > Request statistics options

Source: https://github.com/locustio/locust/blob/master/docs/configuration.rst

Request statistics options:
  --csv <filename>      Store request stats to files in CSV format. Setting
                        this option will generate three files:
                        <filename>_stats.csv, <filename>_stats_history.csv and
                        <filename>_failures.csv. Any folders part of the
                        prefix will be automatically created
  --csv-full-history    Store each stats entry in CSV format to
                        _stats_history.csv file. You must also specify the '--
                        csv' argument to enable this.
  --print-stats         Enable periodic printing of request stats in UI runs
  --only-summary        Disable periodic printing of request stats during
                        --headless run
  --reset-stats         Reset statistics once spawning has been completed.
                        Should be set on both master and workers when running
                        in distributed mode
  --html <filename>     Store HTML report to file path specified. Able to
                        parse certain tags - {u}, {r}, {t} and convert them to
                        number of users, spawn rate and run time respectively.
  --json                Prints the final stats in JSON format to stdout.
                        Useful for parsing the results in other
                        programs/scripts. Use together with --headless and
                        --skip-log for an output only with the json data.
  --json-file <filename>
                        Prints the final stats in JSON format to file path
                        specified.

--------------------------------

### locust.tag

Source: https://github.com/locustio/locust/blob/master/docs/api.rst

Decorator for tagging tasks and TaskSets with the given tag name. Allows limiting test execution to tasks with specific tags via the --tags command-line argument.

```APIDOC
## locust.tag

### Description
Decorator for tagging tasks and TaskSets with the given tag name. Allows limiting test execution to tasks with specific tags via the --tags command-line argument.

### Signature
```python
def tag(*tags: str) -> Callable[[TaskT], TaskT]
```

### Parameters
- **tags** (str) - Required - One or more tag names to apply.

### Example
```python
class ForumPage(TaskSet):
    @tag('thread')
    @task(100)
    def read_thread(self):
        pass

    @tag('thread')
    @tag('post')
    @task(7)
    def create_thread(self):
        pass

    @tag('post')
    @task(11)
    def comment(self):
        pass
```
```

--------------------------------

### Command Line Options > Tag options

Source: https://github.com/locustio/locust/blob/master/docs/configuration.rst

Tag options:
  Locust tasks can be tagged using the @tag decorator. These options let specify which tasks to include or exclude during a test.

  -T [<tag> ...], --tags [<tag> ...]
                        List of tags to include in the test, so only tasks
                        with at least one matching tag will be executed
  -E [<tag> ...], --exclude-tags [<tag> ...]
                        List of tags to exclude from the test, so only tasks
                        with no matching tags will be executed

--------------------------------

### @tag decorator

Source: https://github.com/locustio/locust/blob/master/docs/writing-a-locustfile.rst

The @tag decorator allows tagging tasks to control which tasks are executed during a test using the --tags and --exclude-tags arguments.

```APIDOC
### @tag decorator

By tagging tasks using the `@tag` decorator, you can be picky about what tasks are
executed during the test using the `--tags` and `--exclude-tags` arguments. Consider
the following example:

```python
from locust import User, constant, task, tag

class MyUser(User):
    wait_time = constant(1)

    @tag('tag1')
    @task
    def task1(self):
        pass

    @tag('tag1', 'tag2')
    @task
    def task2(self):
        pass

    @tag('tag3')
    @task
    def task3(self):
        pass

    @task
    def task4(self):
        pass
```

If you started this test with `--tags tag1`, only *task1* and *task2* would be executed
during the test. If you started it with `--tags tag2 tag3`, only *task2* and *task3* would be
executed.

`--exclude-tags` will behave in the exact opposite way. So, if you start the test with
`--exclude-tags tag3`, only *task1*, *task2*, and *task4* will be executed. Exclusion always
wins over inclusion, so if a task has a tag you’ve included and a tag you’ve excluded, it will not
be executed.
```

--------------------------------

### Tag tasks with @tag decorator

Source: https://github.com/locustio/locust/blob/master/docs/changelog.rst

Tasks can be tagged using the @tag decorator to include or exclude them during a test run with the --tags/-T and --exclude-tags/-E command line arguments.

```python
class WebUser(User):
    @task
    @tag("tag1", "tag2")
    def my_task(self):
        ...
```
