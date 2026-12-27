# caddy — Caddyfile reverse_proxy tls static file_server

- Category: DevOps_Docker_Caddy_Testing
- Library ID: /caddyserver/website
- Source: Context7 MCP

### Matchers

Source: https://github.com/caddyserver/website/blob/master/src/docs/markdown/caddyfile-tutorial.md

We may want to apply some directives only to certain requests. For example, let's suppose we want to have both a file server and a reverse proxy, but we obviously can't do both on every request! Either the file server will write a response with a static file, or the reverse proxy will pass the request to a backend and write back its response.

This config will not work like we want (`reverse_proxy` will take precedence due to the [directive order](/docs/caddyfile/directives#directive-order)):

```caddy
localhost

file_server
reverse_proxy 127.0.0.1:9005
```

In practice, we may want to use the reverse proxy only for API requests, i.e. requests with a base path of `/api/`. This is easy to do by adding a [matcher token](/docs/caddyfile/matchers#syntax):

```caddy
localhost

reverse_proxy /api/* 127.0.0.1:9005
file_server
```

There; now the reverse proxy will be prioritized for all requests starting with `/api/`.

The `/api/*` part we just added is called a **matcher token**. You can tell it's a matcher token because it starts with a forward slash `/` and it appears right after the directive (but you can always look it up in the [directive's docs](/docs/caddyfile/directives) to be sure).

Matchers are really powerful. You can declare named matchers and use them like `@name` to match on more than just the request path! Take a moment to [learn more about matchers](/docs/caddyfile/matchers) before continuing!

--------------------------------

### Reverse proxy /api/* and serve static files

Source: https://github.com/caddyserver/website/blob/master/src/docs/markdown/caddyfile/patterns.md

Proxies requests with paths starting with /api/ to localhost:5000, while serving static files for all other requests. The reverse_proxy directive is higher in directive order than file_server, so it takes precedence for matching requests.

```caddy
example.com {
	root /var/www
	reverse_proxy /api/* localhost:5000
	file_server
}
```

--------------------------------

### Caddyfile: caddyserver.com website configuration

Source: https://github.com/caddyserver/website/blob/master/src/includes/examples/website-caddyfile.md

Configures the caddyserver.com site with a static file server, template processing, content encoding, URL redirects and rewrites, and a reverse proxy for API requests. The root is set to 'src', and the file_server directive serves static files. Templates are enabled for markdown and syntax highlighting. The encode directive applies zstd and gzip compression. The redir directive redirects /docs/json to /docs/json/, and rewrite directives map /docs/json/* and /docs/* to index.html files. The reverse_proxy directive forwards /api/* requests to localhost:9002.

```caddy
caddyserver.com

root src

file_server
templates # markdown & syntax highlighting!
encode zstd gzip

redir   /docs/json   /docs/json/
rewrite /docs/json/* /docs/json/index.html
rewrite /docs/*      /docs/index.html

reverse_proxy /api/* localhost:9002
```

--------------------------------

### route (Caddyfile directive) > Examples

Source: https://github.com/caddyserver/website/blob/master/src/docs/markdown/caddyfile/directives/route.md

## Examples

Proxy requests to `/api` as-is, and rewrite all other requests based on whether they match a file on disk, otherwise `/index.html`. Then that file is served.

Since [`try_files`](try_files) has a higher directive order than [`reverse_proxy`](reverse_proxy), then it would normally get sorted higher and run first; this would cause the API requests to all get rewritten to `/index.html` and fail to match `/api*`, so none of them would get proxied and instead would result in a `404` from [`file_server`](file_server). Wrapping it all in a `route` ensures that `reverse_proxy` always runs first, before the request is rewritten.

```caddy
example.com {
	root /srv
	route {
		reverse_proxy /api* localhost:9000

		try_files {path} /index.html
		file_server
	}
}
```

<aside class="tip">

This is not the only solution to this problem. You could also use a pair of [`handle`](handle) blocks, with the first matching `/api*` to `reverse_proxy`, and the second acting as a fallback and serving the files. See [this example](/docs/caddyfile/patterns#single-page-apps-spas) of an SPA.

</aside>

--------------------------------

### Common Caddyfile Patterns > Reverse proxy

Source: https://github.com/caddyserver/website/blob/master/src/docs/markdown/caddyfile/patterns.md

This uses a [request matcher](/docs/caddyfile/matchers#syntax) to match only requests that start with `/api/` and proxy them to the backend. All other requests will be served from the site [`root`](/docs/caddyfile/directives/root) with the [static file server](/docs/caddyfile/directives/file_server). This also depends on the fact that `reverse_proxy` is higher on the [directive order](/docs/caddyfile/directives#directive-order) than `file_server`.
