# locust — HttpUser task between wait_time headless load test

- Category: DevOps_Docker_Caddy_Testing
- Library ID: /locustio/locust
- Source: Context7 MCP

### Run headless with time limit

Source: https://github.com/locustio/locust/blob/master/docs/running-without-web-ui.rst

Use --headless with -u/--users and -t/--run-time to run a test without the web UI. Time is calculated from test start, not after ramp-up. Default unit for run-time is seconds.

```console
$ locust --headless -u 100 --run-time 1h30m
$ locust --headless -u 100 --run-time 60 # default unit is seconds
```

--------------------------------

### User class > wait_time attribute

Source: https://github.com/locustio/locust/blob/master/docs/writing-a-locustfile.rst

A User’s `wait_time` method makes it easy to introduce delays after
each task execution. If no wait_time is specified, the next task will be executed as soon as one finishes.

* `constant` for a fixed amount of time
* `between` for a random time between a min and max value

For example, to make each user wait between 0.5 and 10 seconds between every task execution:

```python
from locust import User, task, between

class MyUser(User):
    @task
    def my_task(self):
        print("executing my_task")

    wait_time = between(0.5, 10)
```

* `constant_throughput` for an adaptive time that ensures the task runs (at most) X times per second.
* `constant_pacing` for an adaptive time that ensures the task runs (at most) once every X seconds  (it is the mathematical inverse of constant_throughput).
* `poisson` for a random time sampled from an exponential distribution, so that tasks arrive as a Poisson process with the given average rate. Unlike constant_throughput, the individual intervals vary randomly, so bursts and quiet periods occur naturally, which is a better approximation of how real users arrive.

#### NOTE
For example, if you want Locust to run 500 task iterations per second at peak load, you could use wait_time = constant_throughput(0.1) and a user count of 5000.

Wait time can only constrain the throughput, not launch new Users to reach the target. So, in our example, the throughput will be less than 500 if the time for the task iteration exceeds 10 seconds.

Wait time is applied *after* task execution, so if you have a high spawn rate/ramp up you may end up exceeding your target during ramp-up.

Wait times apply to *tasks*, not requests. For example, if you specify wait_time = constant_throughput(2) and do two requests in your tasks, your request rate/RPS will be 4 per User.

It’s also possible to declare your own wait_time method directly on your class.
For example, the following User class would sleep for one second, then two, then three, etc.

```python
class MyUser(User):
    last_wait_time = 0

    def wait_time(self):
        self.last_wait_time += 1
        return self.last_wait_time

    ...
```

--------------------------------

### Define an HttpUser with tasks and wait_time

Source: https://github.com/locustio/locust/blob/master/docs/writing-a-locustfile.rst

Defines a User class that inherits from HttpUser, sets a wait_time between tasks, and declares two tasks with weights (4 and 1) that make GET requests via self.client.

```python
from locust import HttpUser, task, between

class MyUser(HttpUser):
    wait_time = between(5, 15)

    @task(4)
    def index(self):
        self.client.get("/")

    @task(1)
    def about(self):
        self.client.get("/about/")
```

--------------------------------

### Tasks > @task decorator

Source: https://github.com/locustio/locust/blob/master/docs/writing-a-locustfile.rst

The easiest way to add a task for a User is by using the `task` decorator.

```python
from locust import User, task, constant

class MyUser(User):
    wait_time = constant(1)

    @task
    def my_task(self):
        print("User instance (%r) executing my_task" % self)
```

**@task** takes an optional weight argument that can be used to specify the task’s execution ratio. In
the following example, *task2* will be twice as likely to be selected as *task1*:

```python
from locust import User, task, between

class MyUser(User):
    wait_time = between(5, 15)

    @task(3)
    def task1(self):
        pass

    @task(6)
    def task2(self):
        pass
```

--------------------------------

### QuickstartUser: Define a Locust load test scenario in Python

Source: https://github.com/locustio/locust/blob/master/README.md

Defines a Locust user class with a wait time between tasks, an on_start method to log in, and two task methods. The view_item task is weighted 3 times more than hello_world and uses a loop to make multiple requests. Runs each user in its own greenlet, allowing normal blocking Python code.

```python
from locust import HttpUser, task, between


class QuickstartUser(HttpUser):
    wait_time = between(1, 2)

    def on_start(self):
        self.client.post("/login", json={"username": "foo", "password": "bar"})

    @task
    def hello_world(self):
        self.client.get("/hello")
        self.client.get("/world")

    @task(3)
    def view_item(self):
        for item_id in range(10):
            self.client.get(f"/item?id={item_id}", name="/item")
```
