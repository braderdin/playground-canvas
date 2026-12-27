# caddy — handle route header encode gzip basic_auth file_server

- Category: DevOps_Docker_Caddy_Testing
- Library ID: /caddyserver/website
- Source: Context7 MCP

### Directive order

Source: https://github.com/caddyserver/website/blob/master/src/docs/markdown/caddyfile/directives.md

## Directive order

Many directives manipulate the HTTP handler chain. The order in which those directives are evaluated matters, so a default ordering is hard-coded into Caddy.

You can override/customize this ordering by using the [`order` global option](/docs/caddyfile/options#order) or the [`route` directive](/docs/caddyfile/directives/route).

```caddy-d
tracing

map
vars
fs
root
log_append
log_skip
log_name
log_level

header
copy_response_headers # only in reverse_proxy's handle_response block
request_body
timeouts

redir

# incoming request manipulation
method
rewrite
uri
try_files

# middleware handlers; some wrap responses
basic_auth
forward_auth
request_header
encode
push
intercept
templates

# special routing & dispatching directives
invoke
handle
handle_path
route

# handlers that typically respond to requests
abort
error
copy_response # only in reverse_proxy's handle_response block
respond
metrics
reverse_proxy
php_fastcgi
file_server
acme_server
```

--------------------------------

### encode directive syntax

Source: https://github.com/caddyserver/website/blob/master/src/docs/markdown/caddyfile/directives/encode.md

Shows the Caddyfile syntax for the encode directive, including optional matcher, formats, and options like gzip, zstd, minimum_length, and match.

```caddy-d
encode [<matcher>] [<formats...>] {
	# encoding formats
	gzip [<level>]
	zstd [<level>]
	
	minimum_length <length>

	match <inline_response_matcher>
}
```

--------------------------------

### basic_auth directive syntax

Source: https://github.com/caddyserver/website/blob/master/src/docs/markdown/caddyfile/directives/basic_auth.md

Defines the Caddyfile syntax for the basic_auth directive. The hash_algorithm defaults to bcrypt, and the realm is optional. Usernames must be unique after placeholder replacement.

```caddy-d
basic_auth [<matcher>] [<hash_algorithm> [<realm>]] {
	<username> <hashed_password>
	...
}
```

--------------------------------

### encode > Examples

Source: https://github.com/caddyserver/website/blob/master/src/docs/markdown/caddyfile/directives/encode.md

Enable Gzip compression:

```caddy-d
encode gzip
```

Enable Zstandard and Gzip compression (with Zstandard implicitly preferred, since it is first):

```caddy-d
encode zstd gzip
```

As this is the default value, the previous configuration is strictly equivalent to:

```caddy-d
encode
```

And in a full site, compressing static files served by [`file_server`](file_server):

```caddy
example.com {
	root /srv
	encode
	file_server
}
```

--------------------------------

### Enable Gzip compression

Source: https://github.com/caddyserver/website/blob/master/src/docs/markdown/caddyfile/directives/encode.md

Enables only Gzip compression for responses.

```caddy-d
encode gzip
```
