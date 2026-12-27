# httpx — Client GET POST headers json

- Category: Pydantic_HTTPX_UV
- Library ID: /encode/httpx
- Source: Context7 MCP

### httpx.Client.post

Source: https://github.com/encode/httpx/blob/master/docs/api.md

Send a POST request using the httpx.Client. This method allows you to specify content, data, files, JSON payload, query parameters, headers, cookies, authentication, redirect behavior, timeout, and extensions.

```APIDOC
## httpx.Client.post

### Description
Send a `POST` request.

### Method
POST

### Endpoint
url: URL | str

### Parameters
#### Path Parameters
None

#### Query Parameters
- **params** (QueryParamTypes | None) - Optional - Query parameters to include in the request.

#### Request Body
- **content** (RequestContent | None) - Optional - Raw content to send.
- **data** (RequestData | None) - Optional - Form data to send.
- **files** (RequestFiles | None) - Optional - Files to upload.
- **json** (typing.Any | None) - Optional - JSON payload to send.
- **headers** (HeaderTypes | None) - Optional - HTTP headers to include in the request.
- **cookies** (CookieTypes | None) - Optional - Cookies to include in the request.
- **auth** (AuthTypes | UseClientDefault) - Optional - Authentication credentials. Defaults to USE_CLIENT_DEFAULT.
- **follow_redirects** (bool | UseClientDefault) - Optional - Whether to follow redirects. Defaults to USE_CLIENT_DEFAULT.
- **timeout** (TimeoutTypes | UseClientDefault) - Optional - Request timeout. Defaults to USE_CLIENT_DEFAULT.
- **extensions** (RequestExtensions | None) - Optional - Request extensions.

### Response
#### Success Response
- **Response** - The response object.

### Request Example
```python
import httpx

client = httpx.Client()
response = client.post('https://example.com', json={'key': 'value'})
```

### Response Example
```python
<Response [200 OK]>
```
```

--------------------------------

### Client.base_url, Client.headers, and Client.post

Source: https://github.com/encode/httpx/blob/master/httpx/_client.py

The Client exposes a base_url property used to resolve relative request URLs (enforcing a trailing slash), a headers property whose setter merges defaults (Accept, Accept-Encoding, Connection, User-Agent) with the caller's headers, and a post() method that sends a POST request by delegating to self.request. The post() body is shown after a large gap of unrelated methods.

```python
    @property
    def base_url(self) -> URL:
        """
        Base URL to use when sending requests with relative URLs.
        """
        return self._base_url

    @base_url.setter
    def base_url(self, url: URL | str) -> None:
        self._base_url = self._enforce_trailing_slash(URL(url))

    @property
    def headers(self) -> Headers:
        """
        HTTP headers to include when sending requests.
        """
        return self._headers

    @headers.setter
    def headers(self, headers: HeaderTypes) -> None:
        client_headers = Headers(
            {
                b"Accept": b"*/*",
                b"Accept-Encoding": ACCEPT_ENCODING.encode("ascii"),
                b"Connection": b"keep-alive",
                b"User-Agent": USER_AGENT.encode("ascii"),
            }
        )
        client_headers.update(headers)
        self._headers = client_headers
# ...
    def post(
        self,
        url: URL | str,
        *,
        content: RequestContent | None = None,
        data: RequestData | None = None,
        files: RequestFiles | None = None,
        json: typing.Any | None = None,
        params: QueryParamTypes | None = None,
        headers: HeaderTypes | None = None,
        cookies: CookieTypes | None = None,
        auth: AuthTypes | UseClientDefault = USE_CLIENT_DEFAULT,
        follow_redirects: bool | UseClientDefault = USE_CLIENT_DEFAULT,
        timeout: TimeoutTypes | UseClientDefault = USE_CLIENT_DEFAULT,
        extensions: RequestExtensions | None = None,
    ) -> Response:
        """
        Send a `POST` request.

        **Parameters**: See `httpx.request`.
        """
        return self.request(
            "POST",
            url,
            content=content,
            data=data,
            files=files,
            json=json,
            params=params,
            headers=headers,
            cookies=cookies,
            auth=auth,
            follow_redirects=follow_redirects,
            timeout=timeout,
            extensions=extensions,
        )
```

--------------------------------

### Pass Custom Headers to a Client Request

Source: https://github.com/encode/httpx/blob/master/docs/advanced/clients.md

Applies custom request headers to an individual request method call on a Client instance.

```pycon
>>> with httpx.Client() as client:
...     headers = {'X-Custom': 'value'}
...     r = client.get('https://example.com', headers=headers)
...
>>> r.request.headers['X-Custom']
'value'
```

--------------------------------

### Client.get() - send a GET request with query params and cookies

Source: https://github.com/encode/httpx/blob/master/httpx/_client.py

The get() method on the Client (session) class shows how to send a GET request, accepting query params and cookies as keyword arguments alongside headers, auth, redirects and timeouts. It delegates to request(), which merges these with client-level configuration such as the session's persistent cookies and default query params.

```python
    def get(
        self,
        url: URL | str,
        *,
        params: QueryParamTypes | None = None,
        headers: HeaderTypes | None = None,
        cookies: CookieTypes | None = None,
        auth: AuthTypes | UseClientDefault | None = USE_CLIENT_DEFAULT,
        follow_redirects: bool | UseClientDefault = USE_CLIENT_DEFAULT,
        timeout: TimeoutTypes | UseClientDefault = USE_CLIENT_DEFAULT,
        extensions: RequestExtensions | None = None,
    ) -> Response:
        """
        Send a `GET` request.

        **Parameters**: See `httpx.request`.
        """
        return self.request(
            "GET",
            url,
            params=params,
            headers=headers,
            cookies=cookies,
            auth=auth,
            follow_redirects=follow_redirects,
            timeout=timeout,
            extensions=extensions,
        )
```

--------------------------------

### Share Custom Headers Across Requests in httpx.Client

Source: https://github.com/encode/httpx/blob/master/docs/advanced/clients.md

Applies configuration such as default headers to every outgoing request by passing them to the Client constructor.

```pycon
>>> url = 'http://httpbin.org/headers'
>>> headers = {'user-agent': 'my-app/0.0.1'}
>>> with httpx.Client(headers=headers) as client:
...     r = client.get(url)
...
>>> r.json()['headers']['User-Agent']
'my-app/0.0.1'
```
