# Reference: hono_dev_docs_guides_helpers
> Source: https://hono.dev/docs/guides/helpers | Category: Modern_Web_JS_Runners

Helpers - Hono

Skip to content

# Helpers ​

Helpers are available to assist in developing your application. Unlike middleware, they don't act as handlers, but rather provide useful functions.

For instance, here's how to use the Cookie helper:

ts

```
import { getCookie, setCookie } from 'hono/cookie'

const app = new Hono()

app.get('/cookie', (c) => {
  const yummyCookie = getCookie(c, 'yummy_cookie')
  // ...
  setCookie(c, 'delicious_cookie', 'macha')
  //
})
```

## Available Helpers ​

- Accepts
- Adapter
- Cookie
- css
- Dev
- Factory
- Handler
- html
- JWT
- SSG
- Streaming
- Testing
- WebSocket
