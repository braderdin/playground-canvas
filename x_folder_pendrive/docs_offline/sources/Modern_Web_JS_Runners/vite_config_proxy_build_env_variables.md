# vite — config proxy build env variables

- Category: Modern_Web_JS_Runners
- Library ID: /vitejs/vite
- Source: Context7 MCP

### Load environment variables in Vite config using loadEnv

Source: https://github.com/vitejs/vite/blob/main/docs/config/index.md

Use the loadEnv helper inside a defineConfig function to load .env files when configuration options need env values. Passing an empty string as the third argument loads all environment variables regardless of the VITE_ prefix.

```javascript
import { defineConfig, loadEnv } from 'vite'

export default defineConfig(({ mode }) => {
  // Load env file based on `mode` in the current working directory.
  // Set the third parameter to '' to load all env regardless of the
  // `VITE_` prefix.
  const env = loadEnv(mode, process.cwd(), '')
  return {
    define: {
      // Provide an explicit app-level constant derived from an env var.
      __APP_ENV__: JSON.stringify(env.APP_ENV),
    },
    // Example: use an env var to set the dev server port conditionally.
    server: {
      port: env.APP_PORT ? Number(env.APP_PORT) : 5173,
    },
  }
})
```

--------------------------------

### loadEnv

Source: https://github.com/vitejs/vite/blob/main/docs/guide/api-javascript.md

Loads .env files within the specified directory and merges them with matching variables in process.env. By default, only variables prefixed with 'VITE_' are loaded unless specified.

```APIDOC
## loadEnv

### Description
Load `.env` files within the `envDir` and merge them with the matching variables already present in `process.env`. By default, only env variables prefixed with `VITE_` are loaded, unless `prefixes` is changed.

### Signature
```ts
function loadEnv(
  mode: string,
  envDir: string,
  prefixes: string | string[] = 'VITE_',
): Record<string, string>
```

### Parameters
- **mode** (`string`) - The running mode (e.g. `development`, `production`).
- **envDir** (`string`) - Directory where `.env` files are located.
- **prefixes** (`string | string[]`, optional) - Prefixes for environment variables to load. Defaults to `'VITE_'`.

### Returns
- `Record<string, string>` - Key-value map of loaded environment variables.
```

--------------------------------

### server.proxy

Source: https://github.com/vitejs/vite/blob/main/docs/config/server-options.md

- **Type:** `Record<string, string | ProxyOptions>`

Configure custom proxy rules for the dev server. Expects an object of `{ key: options }` pairs. Any requests whose request path starts with that key will be proxied to the specified target. If the key starts with `^`, it will be interpreted as a `RegExp`. The `configure` option can be used to access the proxy instance. If a request matches any of the configured proxy rules, the request won't be transformed by Vite.

--------------------------------

### envPrefix

Source: https://github.com/vitejs/vite/blob/main/docs/config/shared-options.md

## envPrefix

- **Type:** `string | string[]`
- **Default:** `VITE_`

Env variables starting with `envPrefix` will be exposed to your client source code via `import.meta.env`.

:::warning SECURITY NOTES
`envPrefix` should not be set as `''`, which will expose all your env variables and cause unexpected leaking of sensitive information. Vite will throw an error when detecting `''`.

If you would like to expose an unprefixed variable, you can use [define](#define) to expose it:

:::

--------------------------------

### Configure server.proxy with string, options, RegExp, and WebSocket

Source: https://github.com/vitejs/vite/blob/main/docs/config/server-options.md

Defines custom proxy rules for the Vite dev server. Use string shorthand for simple path forwarding, object options for target/changeOrigin/rewrite, RegExp keys for pattern matching, and ws:true for WebSocket proxying. Note that rewriteWsOrigin can bypass origin checks and expose CSRF risks.

```js
export default defineConfig({
  server: {
    proxy: {
      // string shorthand:
      // http://localhost:5173/foo
      //   -> http://localhost:4567/foo
      '/foo': 'http://localhost:4567',
      // with options:
      // http://localhost:5173/api/bar
      //   -> http://jsonplaceholder.typicode.com/bar
      '/api': {
        target: 'http://jsonplaceholder.typicode.com',
        changeOrigin: true,
        rewrite: (path) => path.replace(/^\/api/, ''),
      },
      // with RegExp:
      // http://localhost:5173/fallback/
      //   -> http://jsonplaceholder.typicode.com/
      '^/fallback/.*': {
        target: 'http://jsonplaceholder.typicode.com',
        changeOrigin: true,
        rewrite: (path) => path.replace(/^\/fallback/, ''),
      },
      // Using the proxy instance
      '/api': {
        target: 'http://jsonplaceholder.typicode.com',
        changeOrigin: true,
        configure: (proxy, options) => {
          // proxy will be an instance of 'http-proxy-3'
        },
      },
      // Proxying websockets or socket.io:
      // ws://localhost:5173/socket.io
      //   -> ws://localhost:5174/socket.io
      // Exercise caution using `rewriteWsOrigin` as it can leave the
      // proxying open to CSRF attacks.
      '/socket.io': {
        target: 'ws://localhost:5174',
        ws: true,
        rewriteWsOrigin: true,
      },
    },
  },
})
```
