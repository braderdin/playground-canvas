# fastapi — websocket accept send_text receive_json disconnect

- Category: FastAPI_Backend
- Library ID: /websites/fastapi_tiangolo
- Source: Context7 MCP

### send_text async method

Source: https://fastapi.tiangolo.com/reference/websockets/

Signature and source for the async send_text method. Sends a text message over the WebSocket.

```python
send_text(data)
```

```python
async def send_text(self, data: str) -> None:
    await self.send({"type": "websocket.send", "text": data})
```

--------------------------------

### accept method for WebSocket

Source: https://fastapi.tiangolo.com/reference/websockets/

Accept the WebSocket connection. If the client state is still CONNECTING, it waits for the connect message before sending the accept message.

```python
accept(subprotocol=None, headers=None)
```

```python
async def accept(
    self,
    subprotocol: str | None = None,
    headers: Iterable[tuple[bytes, bytes]] | None = None,
) -> None:
    headers = headers or []

    if self.client_state == WebSocketState.CONNECTING:  # pragma: no branch
        # If we haven't yet seen the 'connect' message, then wait for it first.
        await self.receive()
    await self.send({"type": "websocket.accept", "subprotocol": subprotocol, "headers": headers})
```

--------------------------------

### receive_json method for WebSocket

Source: https://fastapi.tiangolo.com/reference/websockets/

Receive a JSON message from the WebSocket. The mode argument can be 'text' or 'binary'. Raises RuntimeError if mode is invalid and WebSocketDisconnected if not connected.

```python
receive_json(mode='text')
```

```python
async def receive_json(self, mode: str = "text") -> Any:
    if mode not in {"text", "binary"}:
        raise RuntimeError('The "mode" argument should be "text" or "binary".')
    if self.application_state != WebSocketState.CONNECTED:
        raise WebSocketDisconnected('WebSocket is not connected. Need to call "accept" first.')
    message = await self.receive()
    self._raise_on_disconnect(message)

    if mode == "text":
        text = message["text"]
    else:
        text = message["bytes"].decode("utf-8")
    return json.loads(text)
```

--------------------------------

### fastapi.websockets.WebSocketDisconnect

Source: https://fastapi.tiangolo.com/reference/websockets/

Exception raised when a client disconnects from a WebSocket. It can be caught to handle disconnections gracefully. Importable from fastapi.websockets or directly from fastapi.

```APIDOC
## fastapi.websockets.WebSocketDisconnect

### Description
Exception raised when a client disconnects from a WebSocket. It can be caught to handle disconnections gracefully. Importable from fastapi.websockets or directly from fastapi.

### Signature
```
WebSocketDisconnect(code=1000, reason=None)
```

### Bases
`Exception`

### Attributes
- **code** (int) - The WebSocket close code. Defaults to 1000.
- **reason** (str) - The reason for the disconnection. Defaults to an empty string.

### Source Code
```python
def __init__(self, code: int = 1000, reason: str | None = None) -> None:
    self.code = code
    self.reason = reason or ""
```

### Import
```python
from fastapi.websockets import WebSocketDisconnect
```
or
```python
from fastapi import WebSocketDisconnect
```
```

--------------------------------

### accept

Source: https://fastapi.tiangolo.com/reference/websockets/

Accept the WebSocket connection. This method should be called to accept the incoming WebSocket connection, optionally specifying a subprotocol and headers.

```APIDOC
## accept

### Description
Accept the WebSocket connection.

### Method
async accept(subprotocol=None, headers=None)

### Parameters
- **subprotocol** (str | None) - Optional - The subprotocol to accept.
- **headers** (Iterable[tuple[bytes, bytes]] | None) - Optional - Additional headers to send.

### Response
None
```
