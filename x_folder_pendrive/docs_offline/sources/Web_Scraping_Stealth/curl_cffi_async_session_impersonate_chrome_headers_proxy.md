# curl_cffi — async session impersonate chrome headers proxy

- Category: Web_Scraping_Stealth
- Library ID: /lexiforest/curl_cffi
- Source: Context7 MCP

### curl_cffi.requests.AsyncSession > __init__

Source: https://github.com/lexiforest/curl_cffi/blob/main/docs/api.rst

#### \_\_init\_\_(, loop: asyncio.AbstractEventLoop | None = None, async_curl: [AsyncCurl](#curl_cffi.AsyncCurl) | None = None, max_clients: int = 10, curl_share: [CurlShare](#curl_cffi.CurlShare) | None = None, \*\*kwargs: Unpack[BaseSessionParams[R]]) → None

Parameters set in the `__init__` method are overridden by the same parameter
in request method.

* **Parameters:**
  * **loop** – loop to use, if not provided, the running loop will be used.
  * **async_curl** – [AsyncCurl](/api/curl_cffi#curl_cffi.AsyncCurl) object to use.
  * **max_clients** – maximum curl handles to use in the session,
    this will affect the concurrency ratio. WebSockets count
    against this limit for their connection lifetime.
  * **curl_share** – a `CurlShare` attached to every pooled handle, to share
    the DNS and TLS session caches across the handles in the pool.
  * **headers** – headers to use in the session.
  * **cookies** – cookies to add in the session.
  * **auth** – HTTP basic auth, a tuple of (username, password), only basic auth is
    supported.
  * **proxies** – dict of proxies to use, prefer to use `proxy` if they are the
    same. format: `{"http": proxy_url, "https": proxy_url}`.
  * **proxy** – proxy to use, format: “[http://proxy_url](http://proxy_url)”.
    Cannot be used with the above parameter.
  * **proxy_auth** – HTTP basic auth for proxy, a tuple of (username, password).
  * **base_url** – absolute url to use for relative urls.
  * **params** – query string for the session.
  * **verify** – whether to verify https certs.
  * **timeout** – how many seconds to wait before giving up.
  * **trust_env** – use http_proxy/https_proxy and other environments, default True.
  * **allow_redirects** – whether to allow redirection. Can be a bool, a
    `CurlFollow` value, or the string `"safe"`. Use
    `CurlFollow.SAFE` or `"safe"` to reject redirects to
    internal/private IP addresses (SSRF protection).
  * **max_redirects** – max redirect counts, default 30, use -1 for unlimited.
  * **retry** – number of retries or `RetryStrategy` for failed requests.
  * **impersonate** – which browser version or fingerprint to impersonate
    in the session.
  * **ja3** – ja3 string to impersonate in the session.
  * **akamai** – akamai string to impersonate in the session.
  * **perk** – perk string to impersonate in the session.
  * **extra_fp** – extra fingerprints options, in complement to ja3 and akamai str.
  * **default_encoding** – encoding for decoding response content if charset is not
    found in headers. Defaults to “utf-8”. Can be set to a callable for
    automatic detection.
  * **cert** – a tuple of (cert, key) filenames for client cert.
  * **response_class** – A customized subtype of `Response` to use.
  * **raise_for_status** – automatically raise an HTTPError for 4xx and 5xx
    status codes.

--------------------------------

### AsyncSession.request signature with per-request options

Source: https://github.com/lexiforest/curl_cffi/blob/main/curl_cffi/requests/session.py

Shows the per-request arguments accepted by the async session's request() (and get/post/put helpers): a per-request `proxy`/`proxies` argument, `timeout` as a (connect, read) tuple, `allow_redirects`, and `impersonate` (e.g. "chrome"). These override the same parameters set on the session itself.

```python
    async def request(
        self,
        method: HttpMethod,
        url: str,
# ...
        timeout: Optional[Union[float, tuple[float, float], object]] = NOT_SET,
        allow_redirects: Optional[Union[bool, CurlFollow, str]] = None,
        max_redirects: Optional[int] = None,
        proxies: Optional[ProxySpec] = None,
        proxy: Optional[str] = None,
# ...
        impersonate: Optional[Union[BrowserTypeLiteral, Fingerprint]] = None,
# ...
    ) -> R:
```

--------------------------------

### Session.request method signature

Source: https://github.com/lexiforest/curl_cffi/blob/main/curl_cffi/requests/session.py

The per-request parameters available on curl_cffi.requests.Session.request(), directly covering the queried terms: headers, timeout, and impersonate (typed as BrowserTypeLiteral or a Fingerprint), plus the retry loop that re-raises RequestException subclasses such as Timeout when attempts are exhausted.

```python
    def request(
        self,
        method: HttpMethod,
        url: str,
        params: Optional[Union[dict, list, tuple]] = None,
        data: Optional[RequestData] = None,
        content: Optional[SyncRequestContent] = None,
        json: Optional[dict | list] = None,
        headers: Optional[HeaderTypes] = None,
        cookies: Optional[CookieTypes] = None,
        files: Optional[dict] = None,
        auth: Optional[tuple[str, str]] = None,
        timeout: Optional[Union[float, tuple[float, float], object]] = NOT_SET,
        allow_redirects: Optional[Union[bool, CurlFollow, str]] = None,
        max_redirects: Optional[int] = None,
        proxies: Optional[ProxySpec] = None,
        proxy: Optional[str] = None,
        proxy_auth: Optional[tuple[str, str]] = None,
        verify: Optional[bool] = None,
        referer: Optional[str] = None,
        accept_encoding: Optional[str] = "gzip, deflate, br",
        content_callback: Optional[Callable] = None,
        impersonate: Optional[Union[BrowserTypeLiteral, Fingerprint]] = None,
        ja3: Optional[str] = None,
        akamai: Optional[str] = None,
        perk: Optional[str] = None,
        extra_fp: Optional[Union[ExtraFingerprints, ExtraFpDict]] = None,
        default_headers: Optional[bool] = None,
        default_encoding: Union[str, Callable[[bytes], str]] = "utf-8",
        quote: Union[str, Literal[False]] = "",
        http_version: Optional[Union[CurlHttpVersion, HttpVersionLiteral]] = None,
        interface: Optional[str] = None,
        dns: Optional[Union[str, list[str]]] = None,
        doh_url: Optional[str] = None,
        cert: Optional[Union[str, tuple[str, str]]] = None,
        stream: Optional[bool] = None,
        max_recv_speed: int = 0,
        multipart: Optional[CurlMime] = None,
        discard_cookies: bool = False,
        stream_buffer_chunks: int = DEFAULT_STREAM_BUFFER_CHUNKS,
    ) -> R:
        """Send the request, see ``requests.request`` for details on parameters."""
```

--------------------------------

### Default headers with impersonate and default_headers=False

Source: https://github.com/lexiforest/curl_cffi/blob/main/docs/quick_start.rst

When impersonate is set, default headers are added. Use default_headers=False to turn them off. The output shows the difference in headers.

```python
>>> r = curl_cffi.get("https://httpbin.org/headers", impersonate="chrome")
>>> print(r.text)
{
  "headers": {
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7",
    "Accept-Encoding": "gzip, deflate, br, zstd",
    "Accept-Language": "en-US,en;q=0.9",
    "Host": "httpbin.org",
    "Priority": "u=0, i",
    "Sec-Ch-Ua": "\"Chromium\";v=\"136\", \"Google Chrome\";v=\"136\", \"Not.A/Brand\";v=\"99\"",
    "Sec-Ch-Ua-Mobile": "?0",
    "Sec-Ch-Ua-Platform": "\"macOS\"",
    "Sec-Fetch-Dest": "document",
    "Sec-Fetch-Mode": "navigate",
    "Sec-Fetch-Site": "none",
    "Sec-Fetch-User": "?1",
    "Upgrade-Insecure-Requests": "1",
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/136.0.0.0 Safari/537.36",
    "X-Amzn-Trace-Id": "Root=1-68452cc9-7287427f222e720c57971297"
  }
}

>>> r = curl_cffi.get("https://httpbin.org/headers", impersonate="chrome", default_headers=False)
>>> print(r.text)
{
  "headers": {
    "Accept": "*/*",
    "Accept-Encoding": "gzip, deflate, br",
    "Host": "httpbin.org",
    "X-Amzn-Trace-Id": "Root=1-68452d20-2cf4cf00201987301c476c06"
  }
}
```

--------------------------------

### Basic GET request with impersonate

Source: https://github.com/lexiforest/curl_cffi/blob/main/docs/quick_start.rst

Perform a GET request with browser impersonation. The ja3n fingerprint should match the target browser. Use impersonate="chrome" to always use the latest version; other values include "safari" and "safari_ios". HTTP and SOCKS proxies are supported.

```python
import curl_cffi

url = "https://tls.browserleaks.com/json"

# Notice the impersonate parameter
r = curl_cffi.get("https://tls.browserleaks.com/json", impersonate="chrome110")

print(r.json())
# output: {..., "ja3n_hash": "aa56c057ad164ec4fdcb7a5a283be9fc", ...}
# the ja3n fingerprint should be the same as target browser

# To keep using the latest browser version as `curl_cffi` updates,
# simply set impersonate="chrome" without specifying a version.
# Other similar values are: "safari" and "safari_ios"
r = curl_cffi.get("https://tls.browserleaks.com/json", impersonate="chrome")

# http/socks proxies are supported
proxies = {"https": "http://localhost:3128"}
r = curl_cffi.get("https://tls.browserleaks.com/json", impersonate="chrome110", proxies=proxies)

proxies = {"https": "socks://localhost:3128"}
r = curl_cffi.get("https://tls.browserleaks.com/json", impersonate="chrome110", proxies=proxies)
```
