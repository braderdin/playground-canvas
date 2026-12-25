# Reference: redis_io_docs_latest_develop_clients_redis_py
> Source: https://redis.io/docs/latest/develop/clients/redis-py/ | Category: Cloud_DB_Supabase_Redis_Turso

redis-py guide (Python) | Docs

{"categories":["docs","develop","stack","oss","rs","rc","oss","kubernetes","clients"],"description":"Connect your Python application to a Redis database","duplicateOf":"head:data-ai-metadata","location":"body","title":"redis-py guide (Python)","tableOfContents":{"sections":[{"id":"install","title":"Install"},{"id":"connect-and-test","title":"Connect and test"},{"id":"more-information","title":"More information"}]},"codeExamples":[]}

#  redis-py guide (Python)

Connect your Python application to a Redis database

redis-py is the Python client for Redis. The sections below explain how to install `redis-py` and connect your application to a Redis database.

`redis-py` requires a running Redis server. See here for Redis Open Source installation instructions.

You can also access Redis with an object-mapping client interface. See RedisOM for Python for more information.

##  Install

To install `redis-py`, enter:

```
pip install redis

```

For faster performance, install Redis with `hiredis` support. This provides a compiled response parser, and for most cases requires zero code changes. By default, if `hiredis` >= 1.0 is available, `redis-py` attempts to use it for response parsing.

Note:

The Python `distutils` packaging scheme is no longer part of Python 3.12 and greater. If you're having difficulties getting `redis-py` installed in a Python 3.12 environment, consider updating to a recent release of `redis-py`.

```
pip install redis[hiredis]

```

##  Connect and test

Connect to localhost on port 6379, set a value in Redis, and retrieve it. All responses are returned as bytes in Python. To receive decoded strings, set `decode_responses=True`. For more connection options, see these examples.

 Language: Python

Connect to a Redis server and establish a client connection

 Ctrl+Enter to run

```
import redis
r = redis.Redis(host='localhost', port=6379, decode_responses=True)
```

```
import redis
r = redis.Redis(host='localhost', port=6379, decode_responses=True)

r.set('foo', 'bar')
# True
r.get('foo')
# bar

r.hset('user-session:123', mapping={
    'name': 'John',
    "surname": 'Smith',
    "company": 'Redis',
    "age": 29
})
# True

r.hgetall('user-session:123')
# {'surname': 'Smith', 'name': 'John', 'company': 'Redis', 'age': '29'}

r.close()
```

  Python Quick-Start

Store and retrieve a simple string.

 Language: Python

Set and retrieve string values using SET and GET commands

 Ctrl+Enter to run

```
r.set('foo', 'bar')
# True
r.get('foo')
# bar
```

```
import redis
r = redis.Redis(host='localhost', port=6379, decode_responses=True)

r.set('foo', 'bar')
# True
r.get('foo')
# bar

r.hset('user-session:123', mapping={
    'name': 'John',
    "surname": 'Smith',
    "company": 'Redis',
    "age": 29
})
# True

r.hgetall('user-session:123')
# {'surname': 'Smith', 'name': 'John', 'company': 'Redis', 'age': '29'}

r.close()
```

  Python Quick-Start

Store and retrieve a dict.

 Language: Python

Store and retrieve hash data structures using HSET and HGETALL

 Ctrl+Enter to run

```
r.hset('user-session:123', mapping={
    'name': 'John',
    "surname": 'Smith',
    "company": 'Redis',
    "age": 29
})
# True

r.hgetall('user-session:123')
# {'surname': 'Smith', 'name': 'John', 'company': 'Redis', 'age': '29'}
```

```
import redis
r = redis.Redis(host='localhost', port=6379, decode_responses=True)

r.set('foo', 'bar')
# True
r.get('foo')
# bar

r.hset('user-session:123', mapping={
    'name': 'John',
    "surname": 'Smith',
    "company": 'Redis',
    "age": 29
})
# True

r.hgetall('user-session:123')
# {'surname': 'Smith', 'name': 'John', 'company': 'Redis', 'age': '29'}

r.close()
```

  Python Quick-Start

Close the connection when you're done.

 Language: Python

Close the Redis connection

 Ctrl+Enter to run

```
r.close()
```

```
import redis
r = redis.Redis(host='localhost', port=6379, decode_responses=True)

r.set('foo', 'bar')
# True
r.get('foo')
# bar

r.hset('user-session:123', mapping={
    'name': 'John',
    "surname": 'Smith',
    "company": 'Redis',
    "age": 29
})
# True

r.hgetall('user-session:123')
# {'surname': 'Smith', 'name': 'John', 'company': 'Redis', 'age': '29'}

r.close()
```

  Python Quick-Start

##  More information

The `redis-py` website has a command reference and some tutorials for various tasks. There are also some examples in the GitHub repository for `redis-py`.

See also the other pages in this section for more information and examples:

## On this page
