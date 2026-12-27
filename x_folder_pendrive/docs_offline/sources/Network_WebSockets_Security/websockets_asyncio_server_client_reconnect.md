# websockets — asyncio server client reconnect

- Category: Network_WebSockets_Security
- Library ID: /python-websockets/websockets
- Source: Context7 MCP

### Using connect() as an infinite asynchronous iterator for reconnection

Source: https://github.com/python-websockets/websockets/blob/main/docs/reference/asyncio/client.rst

Use connect() as an async iterator to reconnect automatically on errors. Transient errors are retried with exponential backoff; fatal errors raise and break the loop. The connection is closed automatically after each iteration.

```python
async for websocket in connect(...):
    try:
        ...
    except websockets.exceptions.ConnectionClosed:
        continue
```

--------------------------------

### websockets.asyncio.client.connect

Source: https://github.com/python-websockets/websockets/blob/main/docs/reference/asyncio/client.rst

Connects to a WebSocket server at the given URI. It can be used as an asynchronous context manager, an infinite asynchronous iterator for automatic reconnection, or awaited directly to obtain a ClientConnection.

```APIDOC
## websockets.asyncio.client.connect

### Description
Connects to the WebSocket server at `uri`. It can be used as an asynchronous context manager yielding a `ClientConnection`, as an infinite asynchronous iterator to reconnect automatically on errors, or awaited directly to obtain a `ClientConnection`.

### Method
Function call

### Endpoint
`websockets.asyncio.client.connect(uri, *, origin=None, extensions=None, subprotocols=None, compression='deflate', additional_headers=None, user_agent_header='Python/3.11 websockets/18.0.dev0+gunknown', proxy=True, process_exception=<function process_exception>, open_timeout=10, ping_interval=20, ping_timeout=20, close_timeout=10, reconnect_delays=<function backoff>, max_size=1048576, max_queue=16, write_limit=32768, logger=None, create_connection=None, **kwargs)`

### Parameters
#### Path Parameters
- **uri** (string) - Required - The WebSocket server URI to connect to.

#### Keyword Arguments
- **origin** (optional) - Optional - Origin header value.
- **extensions** (optional) - Optional - List of extensions to use.
- **subprotocols** (optional) - Optional - List of subprotocols to negotiate.
- **compression** (string) - Optional - Compression algorithm, default 'deflate'.
- **additional_headers** (optional) - Optional - Additional HTTP headers.
- **user_agent_header** (string) - Optional - User-Agent header value.
- **proxy** (bool) - Optional - Whether to use a proxy.
- **process_exception** (callable) - Optional - Function to process exceptions.
- **open_timeout** (number) - Optional - Timeout for opening the connection, default 10.
- **ping_interval** (number) - Optional - Interval for sending pings, default 20.
- **ping_timeout** (number) - Optional - Timeout for ping responses, default 20.
- **close_timeout** (number) - Optional - Timeout for closing the connection, default 10.
- **reconnect_delays** (callable) - Optional - Function to compute reconnection delays.
- **max_size** (number) - Optional - Maximum message size, default 1048576.
- **max_queue** (number) - Optional - Maximum queue size, default 16.
- **write_limit** (number) - Optional - Write limit, default 32768.
- **logger** (optional) - Optional - Logger instance.
- **create_connection** (optional) - Optional - Custom connection factory.
- **kwargs** - Optional - Additional keyword arguments.

### Response
Returns a `ClientConnection` object when awaited directly.

### Usage Examples
#### Asynchronous Context Manager
```default
from websockets.asyncio.client import connect

async with connect(...) as websocket:
    ...
```

#### Infinite Asynchronous Iterator
```default
async for websocket in connect(...):
    try:
        ...
    except websockets.exceptions.ConnectionClosed:
        continue
```

#### Direct Await
```default
websocket = await connect(...)
```
```

--------------------------------

### Reconnect with async iterator

Source: https://github.com/python-websockets/websockets/blob/main/docs/faq/client.rst

Use connect() as an asynchronous iterator to automatically reconnect when the connection drops. Handle ConnectionClosed exceptions inside the loop to continue reconnecting.

```default
from websockets.asyncio.client import connect
from websockets.exceptions import ConnectionClosed

async for websocket in connect(...):
    try:
        ...
    except ConnectionClosed:
        continue
```

--------------------------------

### Client > How do I reconnect when the connection drops?

Source: https://github.com/python-websockets/websockets/blob/main/docs/faq/client.rst

## How do I reconnect when the connection drops?

Use [`connect()`](../reference/asyncio/client.md#websockets.asyncio.client.connect) as an asynchronous iterator:

```default
from websockets.asyncio.client import connect
from websockets.exceptions import ConnectionClosed

async for websocket in connect(...):
    try:
        ...
    except ConnectionClosed:
        continue
```

Make sure you handle exceptions in the `async for` loop. Uncaught exceptions
will break out of the loop.

--------------------------------

### Client (asyncio) > Opening a connection > websockets.asyncio.client.connect(uri, \*, origin=None, extensions=None, subprotocols=None, compression='deflate', additional_headers=None, user_agent_header='Python/3.11 websockets/18.0.dev0+gunknown', proxy=True, process_exception=<function process_exception>, open_timeout=10, ping_interval=20, ping_timeout=20, close_timeout=10, reconnect_delays=<function backoff>, max_size=1048576, max_queue=16, write_limit=32768, logger=None, create_connection=None, \*\*kwargs)

Source: https://github.com/python-websockets/websockets/blob/main/docs/reference/asyncio/client.rst

Connect to the WebSocket server at `uri`.

[`connect()`](#websockets.asyncio.client.connect) should be treated as an asynchronous context manager
yielding a [`ClientConnection`](#websockets.asyncio.client.ClientConnection), which can then receive and send
messages:

The connection is closed automatically when exiting the context.

[`connect()`](#websockets.asyncio.client.connect) can also be treated as an infinite asynchronous iterator
to reconnect automatically on errors:

If the connection fails with a transient error, it is retried with
exponential backoff. If it fails with a fatal error, the exception is
raised, breaking out of the loop.

The connection is closed automatically after each iteration of the loop.

[`connect()`](#websockets.asyncio.client.connect) can be awaited directly:

In that case, you’re responsible for closing the connection with
[`ClientConnection.close()`](#websockets.asyncio.client.ClientConnection.close) when no longer needed.
