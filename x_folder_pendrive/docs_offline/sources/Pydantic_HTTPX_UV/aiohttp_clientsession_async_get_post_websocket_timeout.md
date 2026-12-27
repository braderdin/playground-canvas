# aiohttp — clientsession async get post websocket timeout

- Category: Pydantic_HTTPX_UV
- Library ID: /aio-libs/aiohttp
- Source: Context7 MCP

### ws_connect(url, method='GET', protocols=(), timeout=sentinel, autoclose=True, autoping=True, heartbeat=None, origin=None, params=None, headers=None, proxy=None, ssl=True, verify_ssl=None, fingerprint=None, ssl_context=None, proxy_headers=None, compress=0, max_msg_size=4194304, decode_text=True)

Source: https://github.com/aio-libs/aiohttp/blob/master/docs/client_reference.rst

Creates a websocket connection and returns a ClientWebSocketResponse async context manager object. Supports various parameters for protocol, timeout, SSL, and more.

```APIDOC
## [WS_CONNECT] ws_connect(url, method='GET', protocols=(), timeout=sentinel, autoclose=True, autoping=True, heartbeat=None, origin=None, params=None, headers=None, proxy=None, ssl=True, verify_ssl=None, fingerprint=None, ssl_context=None, proxy_headers=None, compress=0, max_msg_size=4194304, decode_text=True)

### Description
Creates a websocket connection and returns a ClientWebSocketResponse async context manager object. Supports various parameters for protocol, timeout, SSL, and more.

### Method
WS_CONNECT

### Endpoint
ws_connect(url, method='GET', protocols=(), timeout=sentinel, autoclose=True, autoping=True, heartbeat=None, origin=None, params=None, headers=None, proxy=None, ssl=True, verify_ssl=None, fingerprint=None, ssl_context=None, proxy_headers=None, compress=0, max_msg_size=4194304, decode_text=True)

### Parameters
#### Path Parameters
- **url** (URL or str) - Required - Websocket server url, will be encoded with URL

#### Query Parameters
- **protocols** (tuple) - Optional - Websocket protocols
- **timeout** (ClientWSTimeout) - Optional - Timeout for websocket. By default, ClientWSTimeout(ws_receive=None, ws_close=10.0) is used. None means no timeout.
- **autoclose** (bool) - Optional - Automatically close websocket connection on close message from server. True by default.
- **autoping** (bool) - Optional - Automatically send pong on ping message from server. True by default.
- **heartbeat** (float) - Optional - Send ping message every heartbeat seconds and wait pong response, if not received then close connection.
- **origin** (str) - Optional - Origin header to send to server
- **params** - Optional - Mapping, iterable of tuple of key/value pairs or string to be sent as parameters in the query string.
- **headers** (dict) - Optional - HTTP Headers to send with the request
- **proxy** (str) - Optional - Proxy URL, str or URL
- **ssl** - Optional - SSL validation mode. True for default SSL check, False for skip SSL certificate validation, aiohttp.Fingerprint for fingerprint validation, ssl.SSLContext for custom SSL certificate validation. Supersedes verify_ssl, ssl_context and fingerprint parameters. When not given, the session's ssl value is used.
- **verify_ssl** (bool) - Optional - Perform SSL certificate validation for HTTPS requests (enabled by default). Deprecated since version 3.0: Use ssl=False
- **fingerprint** (bytes) - Optional - Pass the SHA256 digest of the expected certificate in DER format to verify that the certificate the server presents matches. Deprecated since version 3.0: Use ssl=aiohttp.Fingerprint(digest)
- **ssl_context** (ssl.SSLContext) - Optional - ssl context used for processing HTTPS requests

### Response
#### Success Response (200)
- **ClientWebSocketResponse** - a client websocket response object
```

--------------------------------

### Timeouts

Source: https://github.com/aio-libs/aiohttp/blob/master/docs/client_quickstart.rst

Timeout settings are stored in [`ClientTimeout`](client_reference.md#aiohttp.ClientTimeout) data structure.

By default *aiohttp* uses a *total* 300 seconds (5min) timeout, it means that the
whole operation should finish in 5 minutes. In order to allow time for DNS fallback,
the default `sock_connect` timeout is 30 seconds.

The value could be overridden by *timeout* parameter for the session (specified in seconds):

```python3
timeout = aiohttp.ClientTimeout(total=60)
async with aiohttp.ClientSession(timeout=timeout) as session:
    ...
```

Timeout could be overridden for a request like [`ClientSession.get()`](client_reference.md#aiohttp.ClientSession.get):

```python3
async with session.get(url, timeout=timeout) as resp:
    ...
```

--------------------------------

### aiohttp.ClientWSTimeout

Source: https://github.com/aio-libs/aiohttp/blob/master/docs/client_reference.rst

A data class for websocket client timeout settings. It allows configuring timeouts for receiving a complete message and closing the websocket.

```APIDOC
## aiohttp.ClientWSTimeout

### Description
A data class for websocket client timeout settings. It allows configuring timeouts for receiving a complete message and closing the websocket.

### Constructor
`aiohttp.ClientWSTimeout(ws_receive=None, ws_close=None)`

### Parameters
- **ws_receive** (float) - Optional - A timeout for websocket to receive a complete message. Default is `None`.
- **ws_close** (float) - Optional - A timeout for the websocket to close. Default is `10.0`.

### Notes
Timeouts of 5 seconds or more are rounded for scheduling on the next second boundary (an absolute time where microseconds part is zero) for the sake of performance. Rounding to the next seconds boundary is disabled for timeouts smaller than 5 seconds for the sake of easy debugging.
```

--------------------------------

### Override timeout per request with session.get(timeout=timeout)

Source: https://github.com/aio-libs/aiohttp/blob/master/docs/client_quickstart.rst

Use this snippet to override the timeout for a single request using the timeout parameter of the get() method. This allows per-request timeout customization without affecting the session's default.

```python3
async with session.get(url, timeout=timeout) as resp:
    ...
```

--------------------------------

### ClientSession Parameters > timeout

Source: https://github.com/aio-libs/aiohttp/blob/master/docs/client_reference.rst

**timeout** – 

a [`ClientTimeout`](#aiohttp.ClientTimeout) settings structure, 300 seconds (5min)
: total timeout, 30 seconds socket connect timeout by default.

#### Versionadded
Added in version 3.3.

#### Versionchanged
Changed in version 3.10.9: The default value for the `sock_connect` timeout has been changed to 30 seconds.
