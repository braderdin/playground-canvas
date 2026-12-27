# @modelcontextprotocol/sdk — McpServer StdioServerTransport StreamableHTTP tool

- Category: AI_Agent_SDK_Model_Tooling
- Library ID: /modelcontextprotocol/typescript-sdk
- Source: Context7 MCP

### Create a minimal stdio MCP server in TypeScript

Source: https://github.com/modelcontextprotocol/typescript-sdk/blob/main/README.md

Initializes an McpServer, registers a greet tool with Zod schema validation, and connects it to a StdioServerTransport.

```typescript
import { McpServer } from '@modelcontextprotocol/server';
import { StdioServerTransport } from '@modelcontextprotocol/server/stdio';
import * as z from 'zod/v4';

const server = new McpServer({ name: 'greeting-server', version: '1.0.0' });

server.registerTool(
    'greet',
    {
        description: 'Greet someone by name',
        inputSchema: z.object({ name: z.string() })
    },
    async ({ name }) => ({
        content: [{ type: 'text', text: `Hello, ${name}!` }]
    })
);

async function main() {
    const transport = new StdioServerTransport();
    await server.connect(transport);
}

main();
```

--------------------------------

### Stdio-server half: StdioServerTransport from @modelcontextprotocol/server/stdio

Source: https://github.com/modelcontextprotocol/typescript-sdk/blob/main/README.md

The local listening side of the proxy. The stable Node.js SDK splits into packages: `McpServer` comes from the `@modelcontextprotocol/server` root, and the Node-only stdio transport `StdioServerTransport` lives behind the `@modelcontextprotocol/server/stdio` subpath (the root barrel stays runtime-neutral). `server.connect(transport)` wires the transport to the server; a proxy uses the same wiring but, instead of registering tools, forwards requests through an upstream `Client` (snippet 2).

```typescript
import { McpServer } from '@modelcontextprotocol/server';
import { StdioServerTransport } from '@modelcontextprotocol/server/stdio';
import * as z from 'zod/v4';

const server = new McpServer({ name: 'greeting-server', version: '1.0.0' });

// ...

async function main() {
    const transport = new StdioServerTransport();
    await server.connect(transport);
}

main();
```

--------------------------------

### Create a Streamable HTTP endpoint in Express

Source: https://github.com/modelcontextprotocol/typescript-sdk/blob/main/packages/middleware/express/README.md

Handle incoming MCP requests statelessly on an Express POST route using McpServer and NodeStreamableHTTPServerTransport.

```typescript
import { createMcpExpressApp } from '@modelcontextprotocol/express';
import { NodeStreamableHTTPServerTransport } from '@modelcontextprotocol/node';
import { McpServer } from '@modelcontextprotocol/server';

const app = createMcpExpressApp();

app.post('/mcp', async (req, res) => {
    // Stateless example: create a server and a transport per request (with sessions: one pair per session).
    const server = new McpServer({ name: 'my-server', version: '1.0.0' });
    const transport = new NodeStreamableHTTPServerTransport({ sessionIdGenerator: undefined });
    await server.connect(transport);
    await transport.handleRequest(req, res, req.body);
});
```

--------------------------------

### Handle MCP requests with Express and NodeStreamableHTTPServerTransport

Source: https://github.com/modelcontextprotocol/typescript-sdk/blob/main/packages/middleware/node/README.md

Create a stateless MCP server and transport per request on an Express route created with createMcpExpressApp. Pass req.body as the pre-parsed body to handleRequest to avoid re-reading the stream.

```ts
import { createMcpExpressApp } from '@modelcontextprotocol/express';
import { NodeStreamableHTTPServerTransport } from '@modelcontextprotocol/node';
import { McpServer } from '@modelcontextprotocol/server';

const app = createMcpExpressApp();

app.post('/mcp', async (req, res) => {
    // Stateless example: create a server and a transport per request.
    const server = new McpServer({ name: 'my-server', version: '1.0.0' });
    const transport = new NodeStreamableHTTPServerTransport({ sessionIdGenerator: undefined });
    await server.connect(transport);

    // If you use Express JSON parsing, pass the pre-parsed body to avoid re-reading the stream.
    await transport.handleRequest(req, res, req.body);
});
```

--------------------------------

### Server over stdio / long-lived connections: `serveStdio`

Source: https://github.com/modelcontextprotocol/typescript-sdk/blob/main/docs/migration/support-2026-07-28.md

A hand-constructed `Server`/`McpServer` connected directly to a `StdioServerTransport`
serves only the 2025-era protocol — upgrading the SDK changes nothing about what it puts
on the wire. Serving 2026-07-28 (or both eras) on stdio goes through the
connection-pinned `serveStdio(() => buildServer())` entry from
`@modelcontextprotocol/server/stdio`; the opening exchange selects the connection's era,
and one factory instance is pinned per connection. See
[Serve over stdio](../serving/stdio.md).
