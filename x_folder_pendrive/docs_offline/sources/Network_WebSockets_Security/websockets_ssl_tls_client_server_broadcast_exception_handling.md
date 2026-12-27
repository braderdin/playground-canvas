# websockets — ssl tls client server broadcast exception handling

- Category: Network_WebSockets_Security
- Library ID: /python-websockets/websockets
- Source: Context7 MCP

### websockets.asyncio.server.broadcast(connections, message, text=None, raise_exceptions=False)

Source: https://github.com/python-websockets/websockets/blob/main/docs/reference/asyncio/server.rst

Broadcast a message to several WebSocket connections. It sends strings as Text frames and bytes-like objects as Binary frames, with optional override via the text parameter. It skips connections that aren't open and ignores write failures unless raise_exceptions is True.

```APIDOC
## websockets.asyncio.server.broadcast(connections, message, text=None, raise_exceptions=False)

### Description
Broadcast a message to several WebSocket connections. A string (`str`) is sent as a Text frame. A bytestring or bytes-like object (`bytes`, `bytearray`, or `memoryview`) is sent as a Binary frame. You may override this behavior with the `text` argument. `broadcast()` pushes the message synchronously to all connections even if their write buffers are overflowing. There's no backpressure. It skips connections that aren't open and ignores failures to write the message on some connections unless `raise_exceptions` is set to `True`.

### Parameters
- **connections** – WebSocket connections to which the message will be sent.
- **message** (*str* | *bytes* | *bytearray* | *memoryview*) – Message to send.
- **raise_exceptions** (*bool*) – Whether to raise an exception in case of failures.
- **text** (*bool* | *None*) – Force sending in Text or Binary frames.

### Raises
- **TypeError** – If `message` doesn't have a supported type.
```

--------------------------------

### Broadcast

Source: https://github.com/python-websockets/websockets/blob/main/docs/reference/asyncio/server.rst

[`broadcast()`](#websockets.asyncio.server.broadcast) ignores failures to write the message on some connections.
It continues writing to other connections. You may set `raise_exceptions`
to `True` to record failures and raise all exceptions in a [**PEP 654**](https://peps.python.org/pep-0654/)
`ExceptionGroup`.

--------------------------------

### broadcast(connections, message, raise_exceptions=False, text=None, **kwargs)

Source: https://github.com/python-websockets/websockets/blob/main/docs/reference/sync/server.rst

Broadcast a message to several WebSocket connections. It sends strings as Text frames and bytes-like objects as Binary frames, with optional override via the text parameter. It skips connections that aren't open and can optionally raise exceptions on failures.

```APIDOC
## broadcast(connections, message, raise_exceptions=False, text=None, **kwargs)

### Description
Broadcast a message to several WebSocket connections. A string (`str`) is sent as a Text frame. A bytestring or bytes-like object (`bytes`, `bytearray`, or `memoryview`) is sent as a Binary frame. You may override this behavior with the `text` argument.

### Method
Function call

### Parameters
- **connections** – WebSocket connections to which the message will be sent.
- **message** (str | bytes | bytearray | memoryview) – Message to send.
- **raise_exceptions** (bool) – Whether to raise an exception in case of failures.
- **text** (bool | None) – Force sending in Text or Binary frames.

### Raises
- **TypeError** – If `message` doesn't have a supported type.
```

--------------------------------

### broadcast(connections, message, raise_exceptions=False, text=None)

Source: https://github.com/python-websockets/websockets/blob/main/docs/reference/trio/server.rst

Broadcast a message to several WebSocket connections. Sends a string as a Text frame and a bytestring or bytes-like object as a Binary frame, with optional override via the text argument. Skips connections that aren't open and ignores write failures unless raise_exceptions is True.

```APIDOC
## broadcast(connections, message, raise_exceptions=False, text=None)

### Description
Broadcast a message to several WebSocket connections. A string (`str`) is sent as a Text frame. A bytestring or bytes-like object (`bytes`, `bytearray`, or `memoryview`) is sent as a Binary frame. You may override this behavior with the `text` argument. Equivalent to calling `send()` for each connection. Returns when all messages have been sent. Skips connections that aren't open. Ignores failures to write the message on some connections unless `raise_exceptions` is True.

### Parameters
- **connections** - WebSocket connections to which the message will be sent.
- **message** (str | bytes | bytearray | memoryview) - Message to send.
- **raise_exceptions** (bool) - Whether to raise an exception in case of failures.
- **text** (bool | None) - Force sending in Text or Binary frames.

### Raises
- **TypeError** - If `message` doesn't have a supported type.
```

--------------------------------

### Broadcasting to all clients

Source: https://github.com/python-websockets/websockets/blob/main/docs/topics/broadcast.rst

A coroutine that sends a message to all registered clients. It copies the CLIENTS set before iterating to avoid RuntimeError, and ignores ConnectionClosed exceptions for clients that disconnect during the broadcast.

```python
from websockets.exceptions import ConnectionClosed

async def broadcast(message):
    for websocket in CLIENTS.copy():
        try:
            await websocket.send(message)
        except ConnectionClosed:
            pass
```
