# dramatiq — actor send broker middleware redis rabbitmq

- Category: FastAPI_Backend
- Library ID: /bogdanp/dramatiq
- Source: Context7 MCP

### Actor.send_with_options

Source: https://github.com/bogdanp/dramatiq/blob/master/docs/source/reference.rst

Asynchronously send a message to this actor, along with an arbitrary set of processing options for the broker and middleware.

```APIDOC
## Actor.send_with_options

### Description
Asynchronously send a message to this actor, along with an arbitrary set of processing options for the broker and middleware.

### Method
N/A (Python method)

### Endpoint
N/A (Python method)

### Parameters
#### Positional Arguments
- **args** (tuple) - Optional - Positional arguments that are passed to the actor.

#### Keyword Arguments
- **kwargs** (dict) - Optional - Keyword arguments that are passed to the actor.
- **delay** (int or timedelta) - Optional - The minimum amount of time, in milliseconds, the message should be delayed by. Also accepts a timedelta.
- **\*\*options** - Optional - Arbitrary options that are passed to the broker and any registered middleware.

### Returns
- **Message** - The enqueued message.
```

--------------------------------

### Configure RedisBroker

Source: https://github.com/bogdanp/dramatiq/blob/master/docs/source/guide.rst

Use the Redis broker by creating an instance of RedisBroker and setting it as the global broker early in program execution. Replace the host with your Redis server address.

```python
import dramatiq

from dramatiq.brokers.redis import RedisBroker


redis_broker = RedisBroker(host="redis")
dramatiq.set_broker(redis_broker)
```

--------------------------------

### Broker.add_middleware

Source: https://github.com/bogdanp/dramatiq/blob/master/docs/source/reference.rst

Adds a middleware object to the broker. The middleware is appended to the end of the middleware list by default, but can be inserted before or after a specific middleware class. Duplicates are allowed.

```APIDOC
## add_middleware(middleware, before=None, after=None)

### Description
Add a middleware object to this broker. The middleware is appended to the end of the middleware list by default. You can specify another middleware (by class) as a reference point for where the new middleware should be added. Duplicates of middleware are allowed.

### Method
add_middleware

### Parameters
- **middleware** (Middleware) - Required - The middleware object to add.
- **before** (type) - Optional - Add this middleware before a specific middleware class.
- **after** (type) - Optional - Add this middleware after a specific middleware class.

### Raises
- **ValueError** - When either `before` or `after` refer to a middleware that hasn't been registered yet.

### Returns
None
```

--------------------------------

### Configure RabbitmqBroker

Source: https://github.com/bogdanp/dramatiq/blob/master/docs/source/guide.rst

Configure the RabbitMQ broker by instantiating RabbitmqBroker and setting it as the global broker early in program execution. Replace the host with your RabbitMQ server address.

```python
import dramatiq

from dramatiq.brokers.rabbitmq import RabbitmqBroker


rabbitmq_broker = RabbitmqBroker(host="rabbitmq")
dramatiq.set_broker(rabbitmq_broker)
```

--------------------------------

### Provide a custom middleware list to Broker

Source: https://github.com/bogdanp/dramatiq/blob/master/docs/source/advanced.rst

Use this to fully control middleware by passing a list to the Broker constructor. This example disables Callbacks and Pipelines, sets a custom max_retries of 5 for Retries, and adds CurrentMessage. Note that default middleware not included will not be added back.

```python
import dramatiq
from dramatiq.middleware import AgeLimit, TimeLimit, ShutdownNotifications, Retries, CurrentMessage

# Replace `dramatiq.Broker` with a concrete class, e.g. dramatiq.brokers.redis.RedisBroker.
broker = dramatiq.Broker(
    middleware=[
        AgeLimit(),
        TimeLimit(),
        ShutdownNotifications(),
        # Note: custom default max_retries of 5
        Retries(max_retries=5),
        # Note: non-default middleware class included.
        CurrentMessage(),
        # Note: Callbacks and Pipelines are not included.
        # They will not be added back by dramatiq.
    ],
)

dramatiq.set_broker(broker)
```
