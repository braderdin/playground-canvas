# vercel — vercel.json serverless functions rewrite headers

- Category: Linux_Git_Vercel_CICD
- Library ID: /websites/vercel
- Source: Context7 MCP

### Translate Netlify redirects, rewrites, and headers to vercel.json

Source: https://vercel.com/docs/migrate

Use vercel.json for frameworks without built-in routing rules. Translates Netlify _redirects rules (301 redirect, 200 rewrite) and sets a response header for /new. Netlify rules with status 200 are rewrites, so the browser keeps the original URL.

```json
{
  "$schema": "https://openapi.vercel.sh/vercel.json",
  "redirects": [{ "source": "/old", "destination": "/new", "statusCode": 301 }],
  "rewrites": [{ "source": "/help", "destination": "/support" }],
  "headers": [
    {
      "source": "/new",
      "headers": [{ "key": "X-Content-Type-Options", "value": "nosniff" }]
    }
  ]
}
```

--------------------------------

### Configure custom response headers in vercel.json

Source: https://vercel.com/docs/project-configuration/vercel-json

Defines custom response headers for static files, Vercel functions, and a wildcard route. The third entry uses a `has` condition to apply the header only when the `authorized` query parameter is present.

```json
{
  "$schema": "https://openapi.vercel.sh/vercel.json",
  "headers": [
    {
      "source": "/service-worker.js",
      "headers": [
        {
          "key": "Cache-Control",
          "value": "public, max-age=0, must-revalidate"
        }
      ]
    },
    {
      "source": "/(.*)",
      "headers": [
        {
          "key": "X-Content-Type-Options",
          "value": "nosniff"
        },
        {
          "key": "X-Frame-Options",
          "value": "DENY"
        },
        {
          "key": "X-XSS-Protection",
          "value": "1; mode=block"
        }
      ]
    },
    {
      "source": "/:path*",
      "has": [
        {
          "type": "query",
          "key": "authorized"
        }
      ],
      "headers": [
        {
          "key": "x-authorized",
          "value": "true"
        }
      ]
    }
  ]
}
```

--------------------------------

### Set x-origin-secret header on rewrites with vercel.json routes transform

Source: https://vercel.com/docs/routing/rewrites

Use a routes transform to attach a secret request header to every rewrite to your origin. Requires an ORIGIN_SECRET environment variable; the set operation replaces any existing value so visitors cannot spoof the header.

```json
{
  "$schema": "https://openapi.vercel.sh/vercel.json",
  "routes": [
    {
      "src": "/(.*)",
      "dest": "https://origin.example.com/$1",
      "transforms": [
        {
          "type": "request.headers",
          "op": "set",
          "target": {
            "key": "x-origin-secret"
          },
          "args": "$ORIGIN_SECRET",
          "env": ["ORIGIN_SECRET"]
        }
      ]
    }
  ]
}
```

--------------------------------

### Route image resize requests to a serverless function

Source: https://vercel.com/docs/routing/rewrites

Same-application rewrite that maps dynamic path segments to a serverless function. A request like `/resize/800/600` becomes `/api/sharp?width=800&height=600`.

```json
{
  "$schema": "https://openapi.vercel.sh/vercel.json",
  "rewrites": [
    {
      "source": "/resize/:width/:height",
      "destination": "/api/sharp"
    }
  ]
}
```

--------------------------------

### Rewrite /campaign/:slug* to a redirects function in vercel.json

Source: https://vercel.com/docs/routing/redirects/bulk-redirects

Use this rewrite to send every request under /campaign/ to the function and pass the remaining path as the slug query parameter. Keep rules that need wildcards or header matching in configuration redirects and send the remaining paths to the function as a fallback.

```json
{
  "$schema": "https://openapi.vercel.sh/vercel.json",
  "rewrites": [
    { "source": "/campaign/:slug*", "destination": "/api/redirects?slug=:slug*" }
  ]
}
```
