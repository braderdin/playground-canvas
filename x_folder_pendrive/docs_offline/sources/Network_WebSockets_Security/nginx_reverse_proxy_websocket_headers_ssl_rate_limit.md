# nginx — reverse proxy websocket headers ssl rate limit

- Category: Network_WebSockets_Security
- Library ID: /websites/nginx_en
- Source: Context7 MCP

### WebSocket proxying

Source: https://nginx.org/en/docs/http/websocket.html

As noted above, hop-by-hop headers including “Upgrade” and “Connection” are not passed from a client to proxied server, therefore in order for the proxied server to know about the client’s intention to switch a protocol to WebSocket, these headers have to be passed explicitly:

--------------------------------

### Configure NGINX to Proxy WebSocket Connections

Source: https://nginx.org/en/docs/http/websocket.html

Use this location block to enable WebSocket proxying by explicitly passing the Upgrade and Connection headers to the backend. The proxy_http_version directive is commented out because it is not needed in version 1.29.7 and later.

```nginx
location /chat/ {
    proxy_pass http://backend;
    # proxy_http_version 1.1; # before version 1.29.7
    proxy_set_header Upgrade $http_upgrade;
    proxy_set_header Connection "upgrade";
}
```

--------------------------------

### Dynamically Set Connection Header Based on Upgrade Presence

Source: https://nginx.org/en/docs/http/websocket.html

This example uses a map to set the Connection header to "upgrade" when the client sends an Upgrade header, and "close" otherwise. It provides more control over the connection behavior for WebSocket proxying.

```nginx
http {
    map $http_upgrade $connection_upgrade {
        default upgrade;
        ''      close;
    }

    server {
        ...

        location /chat/ {
            proxy_pass http://backend;
            # proxy_http_version 1.1; # before version 1.29.7
            proxy_set_header Upgrade $http_upgrade;
            proxy_set_header Connection $connection_upgrade;
        }
    }
}
```

--------------------------------

### WebSocket proxying

Source: https://nginx.org/en/docs/http/websocket.html

There is one subtlety however: since the “Upgrade” is a hop-by-hop header, it is not passed from a client to proxied server. With forward proxying, clients may use the `CONNECT` method to circumvent this issue. This does not work with reverse proxying however, since clients are not aware of any proxy servers, and special processing on a proxy server is required.

--------------------------------

### WebSocket proxying

Source: https://nginx.org/en/docs/http/websocket.html

A more sophisticated example in which a value of the “Connection” header field in a request to the proxied server depends on the presence of the “Upgrade” field in the client request header:
