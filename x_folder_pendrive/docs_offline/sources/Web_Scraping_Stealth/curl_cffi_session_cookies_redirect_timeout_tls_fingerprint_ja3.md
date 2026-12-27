# curl_cffi — session cookies redirect timeout tls fingerprint ja3

- Category: Web_Scraping_Stealth
- Library ID: /lexiforest/curl_cffi
- Source: Context7 MCP

### Cookies persist in Session; Set-Cookie handling spans all responses in a redirect chain

Source: https://github.com/lexiforest/curl_cffi/blob/main/curl_cffi/requests/session.py

In _parse_response, rsp.cookies (the per-response cookie container) is built only from the final response's Set-Cookie headers, while the Session's persistent jar self._cookies is updated from CurlInfo.COOKIECHANGES covering all responses of the transfer — so cookies set by intermediate redirect responses still persist in the Session, and the Session jar (discard_cookies=False) retains them across requests until deleted. There is no literal header named 'sstt' in the codebase; this is the code that governs the Set-Cookie response header's interaction with redirects and session persistence.

```python
        # Response cookies - only from Set-Cookie headers
        rsp.cookies = Cookies()
        set_cookie_headers = rsp.headers.get_list("set-cookie")
        for set_cookie in set_cookie_headers:
            try:
                cookie = http.cookies.SimpleCookie()
                cookie.load(set_cookie)  # type: ignore
                for name, morsel in cookie.items():
                    rsp.cookies.set(
                        name,
                        morsel.coded_value,
                        domain=morsel.get("domain", ""),
                        path=morsel.get("path", "/"),
                        secure=bool(morsel.get("secure")),
                    )
            except Exception:
                continue

        # Session cookies - accepted changes from all responses in the transfer
        discard_cookies = discard_cookies or self.discard_cookies
        if not discard_cookies:
            changes = cast(list[bytes], c.getinfo(CurlInfo.COOKIECHANGES))
            self._cookies.update_cookies_from_curl_changes(changes)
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

### Response vs Session cookies

Source: https://github.com/lexiforest/curl_cffi/blob/main/docs/quick_start.rst

response.cookies only contains cookies from current request and may be incomplete after redirects. Use a session to retrieve all cookies.

```python
import curl_cffi
r = curl_cffi.get("https://httpbin.org/redirect")

# ❌ Cookie from previous redirect may be lost.
do_something(r.cookies)


s = curl_cffi.Session()
r = s.get("https://httpbin.org/redirect")

# ✅ Use a session instead, to retrieve all cookies in the session
do_something(s.cookies)
```

--------------------------------

### How the (connect, read) timeout tuple is applied

Source: https://github.com/lexiforest/curl_cffi/blob/main/curl_cffi/requests/utils.py

This is the implementation that answers how the timeout tuple is interpreted: `connect_timeout, read_timeout = timeout`, setting CONNECTTIMEOUT_MS from the connect timeout and the overall TIMEOUT_MS from connect + read.

```python
    # timeout
    if timeout is None:
        timeout = 0  # indefinitely

    if isinstance(timeout, tuple):
        connect_timeout, read_timeout = timeout
        all_timeout = connect_timeout + read_timeout
        c.setopt(CurlOpt.CONNECTTIMEOUT_MS, int(connect_timeout * 1000))
        if not stream:
            c.setopt(CurlOpt.TIMEOUT_MS, int(all_timeout * 1000))
        else:
            # trick from: https://github.com/lexiforest/curl_cffi/issues/156
            c.setopt(CurlOpt.LOW_SPEED_LIMIT, 1)
            c.setopt(CurlOpt.LOW_SPEED_TIME, math.ceil(all_timeout))
```

--------------------------------

### Sessions and cookies > Response vs Session cookies

Source: https://github.com/lexiforest/curl_cffi/blob/main/docs/quick_start.rst

#### Response vs Session cookies

The `response.cookies` object contains only cookies from current request. Be aware, if you hit a redirect,
response cookies may be incomplete, it’s almost always better to use a session.
