# mitmproxy — addon request response flow http intercept python

- Category: IDE_Network_Security_VPN
- Library ID: /websites/mitmproxy_stable
- Source: Context7 MCP

### Send a reply from the proxy (http-reply-from-proxy.py)

Source: https://docs.mitmproxy.org/stable/addons/examples/

Intercepts requests to a specific URL and responds directly from the proxy without contacting the remote server. Uses http.Response.make with optional status, content, and headers.

```python
"""Send a reply from the proxy without sending the request to the remote server."""

from mitmproxy import http


def request(flow: http.HTTPFlow) -> None:
    if flow.request.pretty_url == "http://example.com/path":
        flow.response = http.Response.make(
            200,  # (optional) status code
            b"Hello World",  # (optional) content
            {"Content-Type": "text/html"},  # (optional) headers
        )
```

--------------------------------

### HTTP trailers addon (http-trailers.py)

Source: https://docs.mitmproxy.org/stable/addons/examples/

Addon that prints received HTTP trailers and injects a trailer header on requests and responses for paths ending in /inject_trailers. Handles HTTP/1.0, HTTP/1.1, and HTTP/2+ differences; HTTP/1.1 requires transfer-encoding: chunked and avoids empty bodies to prevent 400 errors.

```python
"""
This script simply prints all received HTTP Trailers.

HTTP requests and responses can contain trailing headers which are sent after
the body is fully transmitted. Such trailers need to be announced in the initial
headers by name, so the receiving endpoint can wait and read them after the
body.
"""

from mitmproxy import http
from mitmproxy.http import Headers


def request(flow: http.HTTPFlow):
    if flow.request.trailers:
        print("HTTP Trailers detected! Request contains:", flow.request.trailers)

    if flow.request.path == "/inject_trailers":
        if flow.request.is_http10:
            # HTTP/1.0 doesn't support trailers
            return
        elif flow.request.is_http11:
            if not flow.request.content:
                # Avoid sending a body on GET requests or a 0 byte chunked body with trailers.
                # Otherwise some servers return 400 Bad Request.
                return
            # HTTP 1.1 requires transfer-encoding: chunked to send trailers
            flow.request.headers["transfer-encoding"] = "chunked"
        # HTTP 2+ supports trailers on all requests/responses

        flow.request.headers["trailer"] = "x-my-injected-trailer-header"
        flow.request.trailers = Headers([(b"x-my-injected-trailer-header", b"foobar")])
        print("Injected a new request trailer...", flow.request.headers["trailer"])


def response(flow: http.HTTPFlow):
    assert flow.response
    if flow.response.trailers:
        print("HTTP Trailers detected! Response contains:", flow.response.trailers)

    if flow.request.path == "/inject_trailers":
        if flow.request.is_http10:
            return
        elif flow.request.is_http11:
            if not flow.response.content:
                return
            flow.response.headers["transfer-encoding"] = "chunked"

        flow.response.headers["trailer"] = "x-my-injected-trailer-header"
        flow.response.trailers = Headers([(b"x-my-injected-trailer-header", b"foobar")])
        print("Injected a new response trailer...", flow.response.headers["trailer"])

```

--------------------------------

### AddHeader addon: add response header with count

Source: https://docs.mitmproxy.org/stable/api/events.html

Addon that adds an HTTP header to each response. The response method increments a counter and sets the 'count' header on the flow's response. Register the addon via the addons list.

```python
"""Add an HTTP header to each response."""


class AddHeader:
    def __init__(self):
        self.num = 0

    def response(self, flow):
        self.num = self.num + 1
        flow.response.headers["count"] = str(self.num)


addons = [AddHeader()]
```

--------------------------------

### Example: http-add-header.py

Source: https://docs.mitmproxy.org/stable/addons/examples/

### Example: http-add-header.py

```python
"""Add an HTTP header to each response."""


class AddHeader:
    def __init__(self):
        self.num = 0

    def response(self, flow):
        self.num = self.num + 1
        flow.response.headers["count"] = str(self.num)


addons = [AddHeader()]
```

--------------------------------

### Example: http-reply-from-proxy.py

Source: https://docs.mitmproxy.org/stable/addons/examples/

### Example: http-reply-from-proxy.py

```python
"""Send a reply from the proxy without sending the request to the remote server."""

from mitmproxy import http


def request(flow: http.HTTPFlow) -> None:
    if flow.request.pretty_url == "http://example.com/path":
        flow.response = http.Response.make(
            200,  # (optional) status code
            b"Hello World",  # (optional) content
            {"Content-Type": "text/html"},  # (optional) headers
        )
```
