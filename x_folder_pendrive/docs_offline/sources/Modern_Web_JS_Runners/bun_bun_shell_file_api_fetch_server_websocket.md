# bun — bun shell file api fetch server websocket

- Category: Modern_Web_JS_Runners
- Library ID: /oven-sh/bun
- Source: Context7 MCP

### Start a WebSocket server with Bun.serve

Source: https://github.com/oven-sh/bun/blob/main/docs/runtime/http/websockets.mdx

Upgrade incoming requests to WebSocket connections in the fetch handler. Declare socket handlers in the websocket parameter.

```typescript
Bun.serve({
  fetch(req, server) {
    // upgrade the request to a WebSocket
    if (server.upgrade(req)) {
      return; // do not return a Response
    }
    return new Response("Upgrade failed", { status: 500 });
  },
  websocket: {}, // handlers
});
```

--------------------------------

### Bun.serve() with WebSocket handlers

Source: https://github.com/oven-sh/bun/blob/main/docs/runtime/http/websockets.mdx

Bun.serve() supports server-side WebSockets by upgrading incoming requests in the fetch handler and declaring socket handlers in the websocket parameter. The websocket object accepts optional handlers for open, message, close, drain, ping, pong, and error events.

```APIDOC
## Bun.serve() WebSocket Server

### Description
Starts an HTTP server that can upgrade incoming requests to WebSocket connections. The `fetch` handler performs the upgrade via `server.upgrade(req)`, and the `websocket` parameter declares the socket event handlers.

### Method
Bun.serve(options)

### Parameters
#### Options
- **fetch** (function) - Required - Request handler receiving `(req, server)`. Call `server.upgrade(req)` to upgrade the request to a WebSocket.
- **websocket** (object) - Required - WebSocket handler object. Every handler is optional.

#### WebSocket Handlers
- **message** (function) - Optional - Called when a message is received: `message(ws, message)`
- **open** (function) - Optional - Called when a socket is opened: `open(ws)`
- **close** (function) - Optional - Called when a socket is closed: `close(ws, code, message)`
- **drain** (function) - Optional - Called when the socket is ready to receive more data: `drain(ws)`
- **ping** (function) - Optional - Called when a ping is received: `ping(ws, data)`
- **pong** (function) - Optional - Called when a pong is received: `pong(ws, data)`
- **error** (function) - Optional - Called when one of the handlers above throws: `error(error, ws)`

### Request Example
```ts
Bun.serve({
  fetch(req, server) {
    // upgrade the request to a WebSocket
    if (server.upgrade(req)) {
      return; // do not return a Response
    }
    return new Response("Upgrade failed", { status: 500 });
  },
  websocket: {}, // handlers
});
```

```ts
Bun.serve({
  fetch(req, server) {}, // upgrade logic
  websocket: {
    message(ws, message) {}, // a message is received
    open(ws) {}, // a socket is opened
    close(ws, code, message) {}, // a socket is closed
    drain(ws) {}, // the socket is ready to receive more data
    ping(ws, data) {}, // a ping is received
    pong(ws, data) {}, // a pong is received
    error(error, ws) {}, // one of the handlers above threw
  },
});
```
```

--------------------------------

### Create a WebSocket server with Bun.serve and server.upgrade()

Source: https://github.com/oven-sh/bun/blob/main/docs/guides/websocket/simple.mdx

Use server.upgrade() inside fetch to upgrade incoming ws: or wss: requests; Bun automatically returns a 101 Switching Protocols response when the upgrade succeeds. The websocket.message handler logs received messages and sends a reply back to the client.

```typescript
const server = Bun.serve({
  fetch(req, server) {
    const success = server.upgrade(req);
    if (success) {
      // Bun automatically returns a 101 Switching Protocols
      // if the upgrade succeeds
      return undefined;
    }

    // handle HTTP request normally
    return new Response("Hello world!");
  },
  websocket: {
    // this is called when a message is received
    async message(ws, message) {
      console.log(`Received ${message}`);
      // send back a message
      ws.send(`You said: ${message}`);
    },
  },
});

console.log(`Listening on ${server.hostname}:${server.port}`);
```

--------------------------------

### Fetch local files using file:// protocol

Source: https://github.com/oven-sh/bun/blob/main/docs/runtime/networking/fetch.mdx

Fetch local files with the file: protocol. The URL's host must be empty or localhost; otherwise fetch rejects with ERR_INVALID_FILE_URL_HOST.

```ts
const response = await fetch("file:///path/to/file.txt");
const text = await response.text();
```

--------------------------------

### fetch with file URL

Source: https://github.com/oven-sh/bun/blob/main/docs/runtime/networking/fetch.mdx

Bun's fetch supports fetching local files using the file:// protocol. The URL's host must be empty or localhost. On Windows, paths are normalized automatically.

```APIDOC
## fetch with file URL

### Description
Bun's fetch supports fetching local files using the `file://` protocol. The URL's host must be empty or `localhost`. On Windows, paths are normalized automatically.

### Method
GET

### Endpoint
file://<path>

### Request Example
```ts
const response = await fetch("file:///path/to/file.txt");
const text = await response.text();
```

```ts
// Both work on Windows
const response = await fetch("file:///C:/path/to/file.txt");
const response2 = await fetch("file:///c:/path\\to/file.txt");
```
```
