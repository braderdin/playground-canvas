# redis — redis-py asyncio get set expire hash pipeline pubsub

- Category: FastAPI_Backend
- Library ID: /redis/redis-py
- Source: Context7 MCP

### expire(name, time, nx=False, xx=False, gt=False, lt=False)

Source: https://github.com/redis/redis-py/blob/master/docs/commands.rst

Sets an expiration time on a key. The time can be specified in seconds or as a timedelta object, with optional conditions for setting the expiry.

```APIDOC
## expire(name, time, nx=False, xx=False, gt=False, lt=False)

### Description
Set an expire flag on key `name` for `time` seconds with given `option`. `time` can be represented by an integer or a Python timedelta object.

### Parameters
- **name** (bytes | str | memoryview) - Required - The key to set expiration on.
- **time** (int | timedelta) - Required - Expiration time in seconds or as a timedelta.
- **nx** (bool) - Optional - Set expiry only when the key has no expiry.
- **xx** (bool) - Optional - Set expiry only when the key has an existing expiry.
- **gt** (bool) - Optional - Set expiry only when the new expiry is greater than current one.
- **lt** (bool) - Optional - Set expiry only when the new expiry is less than current one.

### Return Type
bool | Awaitable[bool]
```

--------------------------------

### SET with NX and EX flags (atomic set-if-not-exists with expiry)

Source: https://github.com/redis/redis-py/blob/master/redis/commands/core.py

The set() command signature supports the Redis SET NX EX pattern atomically: pass nx=True to only set if the key does not exist and ex=<seconds> to set an expiration in one round trip, replacing non-atomic SETNX+EXPIRE sequences. This is the async client overload; callers use client.set(name, value, nx=True, ex=30).

```python
    @overload
    def set(
        self: AsyncClientProtocol,
        name: KeyT,
        value: EncodableT,
        ex: ExpiryT | str | None = ...,
        px: ExpiryT | str | None = ...,
        nx: bool = ...,
        xx: bool = ...,
        keepttl: bool = ...,
        get: bool = ...,
        exat: AbsExpiryT | None = ...,
        pxat: AbsExpiryT | None = ...,
        ifeq: bytes | str | None = ...,
        ifne: bytes | str | None = ...,
        ifdeq: str | None = ...,
        ifdne: str | None = ...,
    ) -> Awaitable[bool | str | bytes | None]: ...
```

--------------------------------

### expire

Source: https://github.com/redis/redis-py/blob/master/docs/commands.rst

#### expire(name, time, nx=False, xx=False, gt=False, lt=False)

Set an expire flag on key `name` for `time` seconds with given
`option`. `time` can be represented by an integer or a Python timedelta
object.

Valid options are:
: NX -> Set expiry only when the key has no expiry
  XX -> Set expiry only when the key has an existing expiry
  GT -> Set expiry only when the new expiry is greater than current one
  LT -> Set expiry only when the new expiry is less than current one

For more information, see [https://redis.io/commands/expire](https://redis.io/commands/expire)

--------------------------------

### pubsub(**kwargs)

Source: https://github.com/redis/redis-py/blob/master/docs/connections.rst

Returns a Publish/Subscribe object. With this object, you can subscribe to channels and listen for messages that get published to them.

```APIDOC
## pubsub(**kwargs)

### Description
Returns a Publish/Subscribe object. With this object, you can subscribe to channels and listen for messages that get published to them.

### Parameters
- **kwargs** - Optional - Additional keyword arguments.

### Response
#### Success Response
- **Return type**: PubSub
```

--------------------------------

### hexpire(name, seconds, *fields, nx=False, xx=False, gt=False, lt=False)

Source: https://github.com/redis/redis-py/blob/master/docs/commands.rst

Sets or updates the expiration time for fields within a hash key, using relative time in seconds. If a field already has an expiration time, the behavior of the update can be controlled using the nx, xx, gt, and lt parameters. The return value provides detailed information about the outcome for each field.

```APIDOC
## hexpire(name, seconds, *fields, nx=False, xx=False, gt=False, lt=False)

### Description
Sets or updates the expiration time for fields within a hash key, using relative time in seconds. If a field already has an expiration time, the behavior of the update can be controlled using the nx, xx, gt, and lt parameters. The return value provides detailed information about the outcome for each field.

### Parameters
- **name** (bytes | str | memoryview) - Required - The name of the hash key.
- **seconds** (int | timedelta) - Required - Expiration time in seconds, relative. Can be an integer, or a Python timedelta object.
- **fields** (bytes | bytearray | memoryview | str | int | float) - Required - List of fields within the hash to apply the expiration time to.
- **nx** (bool) - Optional - Set expiry only when the field has no expiry.
- **xx** (bool) - Optional - Set expiry only when the field has an existing expiry.
- **gt** (bool) - Optional - Set expiry only when the new expiry is greater than the current one.
- **lt** (bool) - Optional - Set expiry only when the new expiry is less than the current one.

### Returns
Returns a list which contains for each field in the request:
- -2 if the field does not exist, or if the key does not exist.
- 0 if the specified NX | XX | GT | LT condition was not met.
- 1 if the expiration time was set or updated.
- 2 if the field was deleted because the specified expiration time is in the past.

### Return Type
Returns a list which contains for each field in the request
```
