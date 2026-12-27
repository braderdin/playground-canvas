# aiohttp — ClientSession async get post timeout ClientTimeout

- Category: Pydantic_HTTPX_UV
- Library ID: /aio-libs/aiohttp
- Source: Context7 MCP

### Override session timeout with ClientTimeout(total=60)

Source: https://github.com/aio-libs/aiohttp/blob/master/docs/client_quickstart.rst

Use this snippet to create a ClientSession with a custom total timeout of 60 seconds. The timeout parameter overrides the default 300-second total timeout for all requests made with that session.

```python3
timeout = aiohttp.ClientTimeout(total=60)
async with aiohttp.ClientSession(timeout=timeout) as session:
    ...
```

--------------------------------

### Override timeout per request with session.get(timeout=timeout)

Source: https://github.com/aio-libs/aiohttp/blob/master/docs/client_quickstart.rst

Use this snippet to override the timeout for a single request using the timeout parameter of the get() method. This allows per-request timeout customization without affecting the session's default.

```python3
async with session.get(url, timeout=timeout) as resp:
    ...
```

--------------------------------

### Timeouts

Source: https://github.com/aio-libs/aiohttp/blob/master/docs/client_quickstart.rst

Timeout settings are stored in [`ClientTimeout`](client_reference.md#aiohttp.ClientTimeout) data structure.

By default *aiohttp* uses a *total* 300 seconds (5min) timeout, it means that the
whole operation should finish in 5 minutes. In order to allow time for DNS fallback,
the default `sock_connect` timeout is 30 seconds.

The value could be overridden by *timeout* parameter for the session (specified in seconds):

```python3
timeout = aiohttp.ClientTimeout(total=60)
async with aiohttp.ClientSession(timeout=timeout) as session:
    ...
```

Timeout could be overridden for a request like [`ClientSession.get()`](client_reference.md#aiohttp.ClientSession.get):

```python3
async with session.get(url, timeout=timeout) as resp:
    ...
```

--------------------------------

### aiohttp.ClientTimeout

Source: https://github.com/aio-libs/aiohttp/blob/master/docs/client_reference.rst

A data class for client timeout settings. It allows configuring total request timeout, connection acquisition timeout, socket connection timeout, and socket read timeout.

```APIDOC
## aiohttp.ClientTimeout

### Description
A data class for client timeout settings. It allows configuring total request timeout, connection acquisition timeout, socket connection timeout, and socket read timeout.

### Constructor
`aiohttp.ClientTimeout(total=5 * 60, connect=None, sock_connect=None, sock_read=None)`

### Parameters
- **total** (float) - Optional - Total number of seconds for the whole request. Default is 300 seconds (5 min).
- **connect** (float) - Optional - Maximal number of seconds for acquiring a connection from pool. Default is `None`.
- **sock_connect** (float) - Optional - Maximal number of seconds for connecting to a peer for a new connection, not given from a pool. Default is `None`.
- **sock_read** (float) - Optional - Maximal number of seconds for reading a portion of data from a peer. Default is `None`.
```

--------------------------------

### ClientTimeout configuration for asyncio timeouts on requests

Source: https://github.com/aio-libs/aiohttp/blob/master/aiohttp/client_reqrep.py

The ClientTimeout dataclass used to configure timeouts per request (passed as timeout=ClientTimeout(...) to ClientSession/request), with a 5-minute total default and separate connect/sock_read/sock_connect timeouts; __post_init__ ensures the total timeout is never lower than specific ones and rejects 0.

```python
class ClientTimeout:
    total: float | None = 5 * 60  # 5 minute default timeout
    connect: float | None = None
    sock_read: float | None = None
    sock_connect: float | None = None
    ceil_threshold: float = 5

    # pool_queue_timeout: Optional[float] = None
    # dns_resolution_timeout: Optional[float] = None
    # socket_connect_timeout: Optional[float] = None
    # connection_acquiring_timeout: Optional[float] = None
    # new_connection_timeout: Optional[float] = None
    # http_header_timeout: Optional[float] = None
    # response_body_timeout: Optional[float] = None

    # to create a timeout specific for a single request, either
    # - create a completely new one to overwrite the default
    # - or use https://docs.python.org/3/library/dataclasses.html#dataclasses.replace
    # to overwrite the defaults

    def __post_init__(self) -> None:
        # Ensure total is never lower than a more specific timeout, otherwise
        # the latter would be silently capped by total and rendered useless.
        # total=None means the user explicitly disabled the total timeout.
        if self.total is None:
            return
        object.__setattr__(
            self,
            "total",
            max(
                self.total,
                self.connect or 0,
                self.sock_read or 0,
                self.sock_connect or 0,
            ),
        )

        if self.total == 0:
            raise ValueError(
                "total timeout must be a positive number or None to disable, "
                "got 0. Using 0 to disable timeouts is no longer supported, "
                "use None instead."
            )
```
