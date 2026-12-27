# websockets — headers subprotocols ping pong

- Category: Network_WebSockets_Security
- Library ID: /python-websockets/websockets
- Source: Context7 MCP

### ping

Source: https://github.com/python-websockets/websockets/blob/main/docs/reference/asyncio/client.rst

#### *async* ping(data=None)

Send a [Ping](https://datatracker.ietf.org/doc/html/rfc6455#section-5.5.2).

A ping may serve as a keepalive or as a check that the remote endpoint
received all messages up to this point

* **Parameters:**
  **data** (*str* *|* *bytes* *|* *bytearray* *|* *memoryview* *|* *None*) – Payload of the ping. A `str` will be encoded to UTF-8.
  If `data` is `None`, the payload is four random bytes.
* **Returns:**
  A future that will be completed when the corresponding pong is
  received. You can ignore it if you don’t intend to wait. The result
  of the future is the latency of the connection in seconds.
  ```default
  pong_received = await ws.ping()
  # only if you want to wait for the corresponding pong
  latency = await pong_received
  ```
* **Raises:**
  * [**ConnectionClosed**](../exceptions.md#websockets.exceptions.ConnectionClosed) – When the connection is closed.
  * [**ConcurrencyError**](../exceptions.md#websockets.exceptions.ConcurrencyError) – If another ping was sent with the same data and
        the corresponding pong wasn’t received yet.
* **Return type:**
  *Awaitable*[float]

--------------------------------

### How do I set HTTP headers?

Source: https://github.com/python-websockets/websockets/blob/main/docs/faq/server.rst

To set the `Sec-WebSocket-Extensions` or `Sec-WebSocket-Protocol` headers in
the WebSocket handshake response, use the `extensions` or `subprotocols`
arguments of [`serve()`](../reference/asyncio/server.md#websockets.asyncio.server.serve).

To override the `Server` header, use the `server_header` argument. Set it to
`None` to remove the header.

To set other HTTP headers, provide a `process_response` callable or
coroutine:

```default
def process_response(connection, request, response):
    response.headers["X-Blessing"] = "May the network be with you"

server = await serve(handler, process_response=process_response)
```

--------------------------------

### Client > How do I set HTTP headers?

Source: https://github.com/python-websockets/websockets/blob/main/docs/faq/client.rst

## How do I set HTTP headers?

To set the `Origin`, `Sec-WebSocket-Extensions`, or
`Sec-WebSocket-Protocol` headers in the WebSocket handshake request, use the
`origin`, `extensions`, or `subprotocols` arguments of [`connect()`](../reference/asyncio/client.md#websockets.asyncio.client.connect).

To override the `User-Agent` header, use the `user_agent_header` argument.
Set it to `None` to remove the header.

To set other HTTP headers, for example the `Authorization` header, use the
`additional_headers` argument:

```default
async with connect(..., additional_headers={"Authorization": ...}) as websocket:
    ...
```

In the legacy `asyncio` API, this argument is named `extra_headers`.

--------------------------------

### ping(data=None, ack_on_close=False)

Source: https://github.com/python-websockets/websockets/blob/main/docs/reference/sync/connection.rst

Sends a Ping frame, which may serve as a keepalive or a check that the remote endpoint received all messages up to this point. Returns an event that is set when the corresponding pong is received.

```APIDOC
## ping(data=None, ack_on_close=False)

### Description
Send a Ping frame. A ping may serve as a keepalive or as a check that the remote endpoint received all messages up to this point.

### Parameters
- **data** (str | bytes | bytearray | memoryview | None) - Optional - Payload of the ping. A str will be encoded to UTF-8. If data is None, the payload is four random bytes.
- **ack_on_close** (bool) - Optional - When True, the event will also be set when the connection is closed. This avoids getting stuck waiting for a pong that will never arrive, but requires checking that the connection state is still OPEN to confirm a pong was received.

### Returns
An event that will be set when the corresponding pong is received. You can ignore it if you don't intend to wait.

### Raises
- **ConnectionClosed** - When the connection is closed.
- **ConcurrencyError** - If another ping was sent with the same data and the corresponding pong wasn't received yet.

### Return Type
Event
```

--------------------------------

### async ping(data=None, ack_on_close=False)

Source: https://github.com/python-websockets/websockets/blob/main/docs/reference/trio/client.rst

Sends a WebSocket Ping frame. It can be used as a keepalive or to check that the remote endpoint received all messages up to this point. Returns an event that is set when the corresponding pong is received.

```APIDOC
## async ping(data=None, ack_on_close=False)

### Description
Sends a WebSocket Ping frame. It can be used as a keepalive or to check that the remote endpoint received all messages up to this point. Returns an event that is set when the corresponding pong is received.

### Parameters
- **data** (str | bytes | bytearray | memoryview | None) - Optional - Payload of the ping. A `str` will be encoded to UTF-8. If `data` is `None`, the payload is four random bytes.
- **ack_on_close** (bool) - Optional - When this option is `True`, the event will also be set when the connection is closed. This avoids getting stuck waiting for a pong that will never arrive, but requires checking that the connection state is still `OPEN` to confirm a pong was received.

### Returns
An event that will be set when the corresponding pong is received. You can ignore it if you don’t intend to wait.

### Raises
- **ConnectionClosed** - When the connection is closed.
- **ConcurrencyError** - If another ping was sent with the same data and the corresponding pong wasn’t received yet.

### Return Type
Event

### Request Example
```default
pong_received = await ws.ping()
# only if you want to wait for the corresponding pong
await pong_received.wait()
```
```
