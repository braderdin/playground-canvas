# model-context-protocol — resources prompts notifications session id error codes

- Category: Agent_Frameworks_AI
- Library ID: /websites/modelcontextprotocol_io_specification_2026-07-28
- Source: Context7 MCP

### notifications/prompts/list_changed

Source: https://modelcontextprotocol.io/specification/2026-07-28/server/prompts

Notification sent by the server when the list of available prompts changes, if the listChanged capability is declared.

```APIDOC
## notifications/prompts/list_changed

### Description
Notification sent by the server when the list of available prompts changes, if the listChanged capability is declared.

### Method
JSON-RPC Notification

### Endpoint
notifications/prompts/list_changed

### Parameters
#### Request Body
- **_meta** (object) - Optional - Metadata object.
  - **io.modelcontextprotocol/subscriptionId** (string) - Subscription identifier.

### Request Example
```json
{
  "jsonrpc": "2.0",
  "method": "notifications/prompts/list_changed",
  "params": {
    "_meta": {
      "io.modelcontextprotocol/subscriptionId": "listen-1"
    }
  }
}
```
```

--------------------------------

### Error Handling

Source: https://modelcontextprotocol.io/specification/2026-07-28/server/resources

## Error Handling

If the requested resource does not exist, servers **MUST** return a JSON-RPC error with
code `-32602` (Invalid Params). Servers **SHOULD** return `-32603` for internal errors.

For backwards compatibility, clients **SHOULD** also accept `-32002` as a
resource not found error, as earlier protocol versions used this code.

Servers **MUST NOT** return an empty `contents` array for a non-existent resource. An empty array is ambiguous—it could mean the resource exists but has no content, or that it doesn't exist at all.

Example error:

--------------------------------

### Minor changes

Source: https://modelcontextprotocol.io/specification/2026-07-28/changelog

6. Change resource not found error code from `-32002` to `-32602` (Invalid Params) to align with JSON-RPC specification ([SEP-2164](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2164)).

--------------------------------

### List changed notification with subscriptionId

Source: https://modelcontextprotocol.io/specification/2026-07-28/server/prompts

Servers that declared listChanged should send this notification when the list of available prompts changes, to clients that have opened a subscriptions/listen stream with promptsListChanged: true. The _meta field includes the subscription ID.

```json
{
  "jsonrpc": "2.0",
  "method": "notifications/prompts/list_changed",
  "params": {
    "_meta": {
      "io.modelcontextprotocol/subscriptionId": "listen-1"
    }
  }
}
```

--------------------------------

### notifications/resources/list_changed Notification

Source: https://modelcontextprotocol.io/specification/2026-07-28/server/resources

Notification sent when the list of available resources changes. Servers with the listChanged capability should send this to clients that have opened a subscriptions/listen stream with resourcesListChanged: true.

```json
{
  "jsonrpc": "2.0",
  "method": "notifications/resources/list_changed",
  "params": {
    "_meta": {
      "io.modelcontextprotocol/subscriptionId": "listen-1"
    }
  }
}
```
