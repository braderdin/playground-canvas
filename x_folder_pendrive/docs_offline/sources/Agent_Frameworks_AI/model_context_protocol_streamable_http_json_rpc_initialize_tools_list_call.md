# model-context-protocol — streamable http json-rpc initialize tools list call

- Category: Agent_Frameworks_AI
- Library ID: /websites/modelcontextprotocol_io_specification_2026-07-28
- Source: Context7 MCP

### List tools request example

Source: https://modelcontextprotocol.io/specification/2026-07-28/schema

Sent from the client to request a list of tools the server has. The request includes protocol version, client info, and client capabilities in the _meta field.

```json
{
  "jsonrpc": "2.0",
  "id": "list-tools-example",
  "method": "tools/list",
  "params": {
    "_meta": {
      "io.modelcontextprotocol/protocolVersion": "2026-07-28",
      "io.modelcontextprotocol/clientInfo": {
        "name": "ExampleClient",
        "version": "1.0.0"
      },
      "io.modelcontextprotocol/clientCapabilities": {}
    }
  }
}
```

--------------------------------

### Call tool request example

Source: https://modelcontextprotocol.io/specification/2026-07-28/schema

Example JSON-RPC request for invoking a tool via the tools/call method. Includes protocol version, client info, and tool name with arguments.

```json
{
  "jsonrpc": "2.0",
  "id": "call-tool-example",
  "method": "tools/call",
  "params": {
    "_meta": {
      "io.modelcontextprotocol/protocolVersion": "2026-07-28",
      "io.modelcontextprotocol/clientInfo": {
        "name": "ExampleClient",
        "version": "1.0.0"
      },
      "io.modelcontextprotocol/clientCapabilities": {}
    },
    "name": "get_weather",
    "arguments": {
      "location": "New York"
    }
  }
}
```

--------------------------------

### POST /mcp (Send JSON-RPC Message)

Source: https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http

Client sends a JSON-RPC request or notification via HTTP POST to the MCP endpoint. The server responds with either a JSON object or an SSE stream for requests, or 202 Accepted for notifications.

```APIDOC
## [POST] /mcp

### Description
Client sends a JSON-RPC request or notification via HTTP POST to the MCP endpoint. The server responds with either a JSON object or an SSE stream for requests, or 202 Accepted for notifications.

### Method
POST

### Endpoint
/mcp

### Parameters
#### Request Body
- **JSON-RPC message** (object) - Required - A single JSON-RPC request or notification. Must not be a JSON-RPC response.

### Response
#### Success Response (200)
- **Content-Type: application/json** - A single JSON object (for requests).
- **Content-Type: text/event-stream** - An SSE response stream (for requests).

#### Success Response (202)
- **No body** - Returned when the body is a JSON-RPC notification and the server accepts it.

#### Error Response (400)
- **Body** - MAY comprise a JSON-RPC error response with no `id`.

#### Error Response (403)
- **Body** - MAY comprise a JSON-RPC error response with no `id`. Returned when the `Origin` header is invalid.

```

--------------------------------

### tools/list

Source: https://modelcontextprotocol.io/specification/2026-07-28/server/tools

Lists the tools available on the server. The client sends this request during discovery to retrieve the list of tools that can be invoked.

```APIDOC
## [JSON-RPC] tools/list

### Description
Lists the tools available on the server.

### Method
JSON-RPC

### Endpoint
tools/list

### Response
#### Success Response
- **tools** (array of Tool) - List of tools available on the server.

```

--------------------------------

### tools/list Response

Source: https://modelcontextprotocol.io/specification/2026-07-28/server/tools

Server response listing available tools with metadata and pagination info.

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "result": {
    "resultType": "complete",
    "tools": [
      {
        "name": "get_weather",
        "title": "Weather Information Provider",
        "description": "Get current weather information for a location",
        "inputSchema": {
          "type": "object",
          "properties": {
            "location": {
              "type": "string",
              "description": "City name or zip code"
            }
          },
          "required": ["location"]
        },
        "icons": [
          {
            "src": "https://example.com/weather-icon.png",
            "mimeType": "image/png",
            "sizes": ["48x48"]
          }
        ]
      }
    ],
    "nextCursor": "next-page-cursor",
    "ttlMs": 300000,
    "cacheScope": "public"
  }
}
```
