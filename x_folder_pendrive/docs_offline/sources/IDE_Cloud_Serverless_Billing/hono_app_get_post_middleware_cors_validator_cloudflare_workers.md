# hono — app get post middleware cors validator cloudflare workers

- Category: IDE_Cloud_Serverless_Billing
- Library ID: /honojs/hono
- Source: Context7 MCP

### hono/cors: cors middleware

Source: https://github.com/honojs/hono

Sets Access-Control-* headers; OPTIONS requests short-circuit with a 204 response. origin may be a string, array, or (origin, c) => ... function; a non-* origin appends Vary: Origin.

```typescript
export const cors = (options?: CORSOptions): MiddlewareHandler
// { origin? (default '*'), allowMethods? (default ['GET','HEAD','PUT','POST','DELETE','PATCH','QUERY']), allowHeaders? (default []), maxAge?, credentials?, exposeHeaders? (default []) }
```

--------------------------------

### validator

Source: https://github.com/honojs/hono

Creates middleware that extracts and validates one request target, storing the result so c.req.valid(target) becomes typed. The validation function receives the extracted value and context, and can return a typed value or a Response to short-circuit.

```APIDOC
## validator

### Description
Creates middleware that extracts and validates one request target, storing the result so `c.req.valid(target)` becomes typed.

### Method
Middleware factory

### Parameters
- **target** (`'json' | 'form' | 'query' | 'param' | 'header' | 'cookie'`) - Required - Which part of the request to validate. `json`/`form` are not allowed for `get`/`head` methods.
- **validationFunc** (`ValidationFunction<InputType, OutputType, E, P>`) - Required - `(value, c) => OutputType | TypedResponse | Promise<...>`; returning a `Response` short-circuits and returns it.

### Returns
`MiddlewareHandler<E, P, V, ...>` — the middleware. After validation succeeds the value is stored with `c.req.addValidatedData(target, res)` and `next()` is awaited.

### Throws
`HTTPException` (400) when the target cannot be read:
- `'Invalid Content-Type'` — `json`/`form` target with a `Content-Type` containing commas,
- `'Malformed JSON in request body'` — JSON body that fails to parse,
- `'Malformed FormData request. <reason>'` — form body that cannot be parsed to `FormData`.

### Example
```ts
import { validator } from 'hono/validator'

app.post(
  '/users',
  validator('json', (value, c) => {
    // value: unknown → validate and return the typed data
    if (!value.name) throw new HTTPException(400, { message: 'name is required' })
    return { name: value.name }
  }),
  (c) => {
    const data = c.req.valid('json') // typed
    return c.json(data)
  }
)
```
```

--------------------------------

### Registering the CORS middleware before routes

Source: https://github.com/honojs/hono/blob/main/src/middleware/cors/index.test.ts

In the CORS middleware tests, the cors() middleware is registered with app.use() on the '/api/*' routing path before any route handlers are defined, which is what makes both normal requests and OPTIONS preflight requests to those routes get the CORS headers applied.

```typescript
describe('CORS by Middleware', () => {
  const app = new Hono()

  app.use('/api/*', cors())
```

--------------------------------

### Using validator with JSON target

Source: https://github.com/honojs/hono

Example of using validator middleware to validate JSON request body. Throws HTTPException if name is missing, then returns typed data.

```typescript
import { validator } from 'hono/validator'

app.post(
  '/users',
  validator('json', (value, c) => {
    // value: unknown → validate and return the typed data
    if (!value.name) throw new HTTPException(400, { message: 'name is required' })
    return { name: value.name }
  }),
  (c) => {
    const data = c.req.valid('json') // typed
    return c.json(data)
  }
)
```

--------------------------------

### Guide: Routing & the App Lifecycle > Registering routes

Source: https://github.com/honojs/hono

- `app.get(path, ...handlers)` / `app.get(...handlers)` — the `get`/`post`/`put`/`delete`/`options`/`patch`/`query` methods chain and return the app.
- `app.on(method | methods, path | paths, ...handlers)` — register one handler for several methods and/or several paths.
- `app.use(path?, ...handlers)` — register middleware for a path pattern (default `*`), matched for all methods (`ALL`).
