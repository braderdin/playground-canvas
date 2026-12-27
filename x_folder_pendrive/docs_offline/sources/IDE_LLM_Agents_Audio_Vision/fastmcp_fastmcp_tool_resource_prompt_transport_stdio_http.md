# fastmcp — FastMCP tool resource prompt transport stdio http

- Category: IDE_LLM_Agents_Audio_Vision
- Library ID: /prefecthq/fastmcp
- Source: Context7 MCP

### Create a FastMCP server with tools, resources, and prompts

Source: https://github.com/prefecthq/fastmcp/blob/main/ts/README.md

Define a FastMCP server with a tool, static and templated resources, and a prompt. Save as server.ts; run() defaults to stdio, or pass transport: 'http' with a port for HTTP.

```typescript
import { FastMCP } from '@prefecthq/fastmcp-ts/server'
import { z } from 'zod'

const server = new FastMCP({ name: 'my-server', version: '1.0.0' })

server.tool(
  {
    name: 'add',
    description: 'Add two numbers',
    input: z.object({ a: z.number(), b: z.number() }),
  },
  ({ a, b }) => a + b
)

server.resource(
  { uri: 'config://settings', description: 'App configuration' },
  () => JSON.stringify({ theme: 'dark', lang: 'en' })
)

server.resource(
  { uri: 'user://{id}', description: 'User by ID' },
  ({ id }) => `User #${id}`
)

server.prompt(
  {
    name: 'review_code',
    description: 'Review code for quality and correctness',
    arguments: [
      { name: 'code', required: true },
      { name: 'language', required: false },
    ],
  },
  ({ code, language }) =>
    `Review this ${language ?? 'code'} for quality and correctness:\n\n${code}`
)

await server.run()                              // stdio (default)
// await server.run({ transport: 'http', port: 3000 })
```

--------------------------------

### Create a FastMCP server with tool, resource, and prompt

Source: https://github.com/prefecthq/fastmcp/blob/main/ts/docs/quickstart.mdx

Define a FastMCP server with a tool, static resource, templated resource, and prompt. Input schemas are inferred from Zod. Run with stdio by default; HTTP transport is commented out.

```typescript
import { FastMCP } from '@prefecthq/fastmcp-ts/server'
import { z } from 'zod'

const server = new FastMCP({ name: 'my-server', version: '1.0.0' })

// A tool: callable by the LLM, arguments validated against the schema
server.tool(
  {
    name: 'add',
    description: 'Add two numbers',
    input: z.object({ a: z.number(), b: z.number() }),
  },
  ({ a, b }) => a + b
)

// A static resource: data the client can read by URI
server.resource(
  { uri: 'config://settings', description: 'App configuration' },
  () => JSON.stringify({ theme: 'dark', lang: 'en' })
)

// A templated resource: `{id}` is extracted and passed to the handler
server.resource(
  { uri: 'user://{id}', description: 'User by ID' },
  ({ id }) => `User #${id}`
)

// A prompt: a reusable message template with arguments
server.prompt(
  {
    name: 'review_code',
    description: 'Review code for quality and correctness',
    arguments: [
      { name: 'code', required: true },
      { name: 'language', required: false },
    ],
  },
  ({ code, language }) =>
    `Review this ${language ?? 'code'} for quality and correctness:\n\n${code}`
)

await server.run()                              // stdio (default)
// await server.run({ transport: 'http', port: 3000 })
```

--------------------------------

### Serve a FastMCP server over HTTP with --transport http

Source: https://github.com/prefecthq/fastmcp/blob/main/docs/cli/running.mdx

Specify `--transport http` to serve over HTTP instead of the default stdio. Use `--host` and `--port` to set the bind address and port.

```bash
fastmcp run server.py --transport http
fastmcp run server.py --transport http --host 0.0.0.0 --port 9000
```

--------------------------------

### Quickstart > Run the Server

Source: https://github.com/prefecthq/fastmcp/blob/main/docs/getting-started/quickstart.mdx

The simplest way to run your FastMCP server is to call its `run()` method. You can choose between different transports, like `stdio` for local servers, or `http` for remote access:

This lets us run the server with `python my_server.py`. The stdio transport is the traditional way to connect MCP servers to clients, while the HTTP transport enables remote connections.

--------------------------------

### ctx.transport

Source: https://github.com/prefecthq/fastmcp/blob/main/docs/servers/context.mdx

Indicates which transport is being used to run the server. This is useful when your tool needs to behave differently depending on whether the server is running over STDIO, SSE, or Streamable HTTP. The transport type is set once when the server starts and remains constant for the server's lifetime. It returns `None` when called outside of a server context.

```APIDOC
## ctx.transport

### Description
Indicates which transport is being used to run the server. This is useful when your tool needs to behave differently depending on whether the server is running over STDIO, SSE, or Streamable HTTP. The transport type is set once when the server starts and remains constant for the server's lifetime. It returns `None` when called outside of a server context.

### Property
`ctx.transport -> Literal["stdio", "sse", "streamable-http"] | None`

### Example
```python
from fastmcp import FastMCP, Context

mcp = FastMCP("example")

@mcp.tool
def connection_info(ctx: Context) -> str:
    if ctx.transport == "stdio":
        return "Connected via STDIO"
    elif ctx.transport == "sse":
        return "Connected via SSE"
    elif ctx.transport == "streamable-http":
        return "Connected via Streamable HTTP"
    else:
        return "Transport unknown"
```
```
