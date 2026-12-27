# httpx — overview quickstart async client

- Category: LLMS_Full_Bundles
- Library ID: /encode/httpx
- Source: Context7 MCP

### AsyncClient usage example

Source: https://github.com/encode/httpx/blob/master/docs/api.md

Example of using AsyncClient as an async context manager to send a GET request.

```python
>>> async with httpx.AsyncClient() as client:
>>>     response = await client.get('https://example.org')
```

--------------------------------

### Making an async request with AsyncClient

Source: https://github.com/encode/httpx/blob/master/docs/async.md

Send an asynchronous GET request within an `AsyncClient` context manager. Interactive testing requires Python 3.9+ with `python -m asyncio` or IPython to execute `await` expressions in the console.

```pycon
>>> async with httpx.AsyncClient() as client:
...     r = await client.get('https://www.example.com/')
...
>>> r
<Response [200 OK]>
```

--------------------------------

### httpx.AsyncClient

Source: https://github.com/encode/httpx/blob/master/docs/api.md

An asynchronous HTTP client, with connection pooling, HTTP/2, redirects, cookie persistence, etc. It can be shared between tasks.

```APIDOC
## httpx.AsyncClient

### Description
An asynchronous HTTP client, with connection pooling, HTTP/2, redirects, cookie persistence, etc. It can be shared between tasks.

### Method
Constructor

### Endpoint
httpx.AsyncClient

### Parameters
- **auth** (AuthTypes | None) - Optional - An authentication class to use when sending requests.
- **params** (QueryParamTypes | None) - Optional - Query parameters to include in request URLs, as a string, dictionary, or sequence of two-tuples.
- **headers** (HeaderTypes | None) - Optional - Dictionary of HTTP headers to include when sending requests.
- **cookies** (CookieTypes | None) - Optional - Dictionary of Cookie items to include when sending requests.
- **verify** (ssl.SSLContext | str | bool) - Optional - Either `True` to use an SSL context with the default CA bundle, `False` to disable verification, or an instance of `ssl.SSLContext` to use a custom context.
- **http2** (bool) - Optional - A boolean indicating if HTTP/2 support should be enabled. Defaults to `False`.
- **proxy** (ProxyTypes | None) - Optional - A proxy URL where all the traffic should be routed.
- **timeout** (TimeoutTypes) - Optional - The timeout configuration to use when sending requests.
- **limits** (Limits) - Optional - The limits configuration to use.
- **max_redirects** (int) - Optional - The maximum number of redirect responses that should be followed.
- **base_url** (URL | str) - Optional - A URL to use as the base when building request URLs.
- **transport** (AsyncBaseTransport | None) - Optional - A transport class to use for sending requests over the network.
- **trust_env** (bool) - Optional - Enables or disables usage of environment variables for configuration.
- **default_encoding** (str | typing.Callable[[bytes], str]) - Optional - The default encoding to use for decoding response text, if no charset information is included in a response Content-Type header. Set to a callable for automatic character set detection. Default: "utf-8".

### Request Example
```python
>>> async with httpx.AsyncClient() as client:
>>>     response = await client.get('https://example.org')
```
```

--------------------------------

### AsyncClient usage with async with and connection pooling

Source: https://github.com/encode/httpx/blob/master/httpx/_client.py

The AsyncClient class docstring is the canonical answer: it describes an async HTTP client 'with connection pooling' that 'can be shared between tasks', and shows the recommended request-bounded scope pattern of creating a single client via `async with` and reusing it for requests within that block.

```python
class AsyncClient(BaseClient):
    """
    An asynchronous HTTP client, with connection pooling, HTTP/2, redirects,
    cookie persistence, etc.

    It can be shared between tasks.

    Usage:

    ```python
    >>> async with httpx.AsyncClient() as client:
    >>>     response = await client.get('https://example.org')
    ```
```

--------------------------------

### Opening a context-managed AsyncClient

Source: https://github.com/encode/httpx/blob/master/docs/async.md

Use `async with` to open a context-managed client session. Avoid instantiating new clients inside hot loops to maintain connection pooling benefits.

```python
async with httpx.AsyncClient() as client:
    ...
```
