# urllib3 — PoolManager Retry Timeout HTTPConnectionPool ssl

- Category: Network_WebSockets_Security
- Library ID: /websites/urllib3_readthedocs_io_en_stable
- Source: Context7 MCP

### urllib3.util.Retry

Source: https://urllib3.readthedocs.io/en/stable/reference/urllib3.util.html

Retry configuration for urllib3. Each retry attempt creates a new Retry object with updated values, so they can be safely reused. Retries can be defined as a default for a pool or per-request, and can be disabled by passing False.

```APIDOC
## urllib3.util.Retry

### Description
Retry configuration for urllib3. Each retry attempt creates a new Retry object with updated values, so they can be safely reused. Retries can be defined as a default for a pool or per-request, and can be disabled by passing False.

### Constructor
`urllib3.util.Retry(*total=10, *connect=None, *read=None, *redirect=None, *status=None, *other=None, *allowed_methods=frozenset({'DELETE', 'GET', 'HEAD', 'OPTIONS', 'PUT', 'TRACE'}), *status_forcelist=None, *backoff_factor=0, *backoff_max=120, *raise_on_redirect=True, *raise_on_status=True, *history=None, *respect_retry_after_header=True, *remove_headers_on_redirect=frozenset({'Authorization', 'Cookie', 'Proxy-Authorization'}), *backoff_jitter=0.0, *retry_after_max=21600)`

### Parameters
- **total** (int) – Total number of retries to allow. Takes precedence over other counts. Set to `None` to remove this constraint and fall back on other counts. Set to `0` to fail on the first retry. Set to `False` to disable and imply `raise_on_redirect=False`.
- **connect** (int) – How many connection-related errors to retry on. These are errors raised before the request is sent to the remote server, which we assume has not triggered the server to process the request. Set to `0` to fail on the first retry of this type.
- **read** (int) – How many times to retry on read errors. These errors are raised after the request was sent to the server, so the request may have side-effects. Set to `0` to fail on the first retry of this type.
- **redirect** (int) – How many redirects to perform. Limit this to avoid infinite redirect loops. A redirect is a HTTP response with a status code 301, 302, 303, 307 or 308. Set to `0` to fail on the first retry of this type. Set to `False` to disable and imply `raise_on_redirect=False`.
- **status** (int) – How many times to retry on bad status codes. These are retries made on responses, where status code matches `status_forcelist`. Set to `0` to fail on the first retry of this type.
- **other** (int) – How many times to retry on other errors. Other errors are errors that are not connect, read, redirect or status errors. These errors might be raised after the request was sent to the server, so the request might have side-effects. Set to `0` to fail on the first retry of this type. If `total` is not set, it’s a good idea to set this to 0 to account for unexpected edge cases and avoid infinite retry loops.
- **allowed_methods** (Collection) – Set of uppercased HTTP method verbs that we should retry on.

### Usage Examples

#### Default for a pool
```python
retries = Retry(connect=5, read=2, redirect=5)
http = PoolManager(retries=retries)
response = http.request("GET", "https://example.com/")
```

#### Per-request (overrides default)
```python
response = http.request("GET", "https://example.com/", retries=Retry(10))
```

#### Disable retries
```python
response = http.request("GET", "https://example.com/", retries=False)
```

### Notes
Errors will be wrapped in `MaxRetryError` unless retries are disabled, in which case the causing exception will be raised.
```

--------------------------------

### urllib3.util.Timeout

Source: https://urllib3.readthedocs.io/en/stable/reference/urllib3.util.html

Timeout configuration for connection and read timeouts. Can be set as a default for a pool or per-request, and can be disabled by setting all parameters to None.

```APIDOC
## urllib3.util.Timeout

### Description
Timeout configuration for connection and read timeouts. Can be set as a default for a pool or per-request, and can be disabled by setting all parameters to None.

### Parameters
- **total** (int, float, or None) - Optional - Combines connect and read timeouts; the read timeout is set to the time leftover from the connect attempt. Defaults to None.
- **connect** (int, float, or None) - Optional - Maximum time in seconds to wait for a connection attempt. Defaults to system default; None sets infinite timeout.
- **read** (int, float, or None) - Optional - Maximum time in seconds to wait for a read operation.

### Example
```python
import urllib3

timeout = urllib3.util.Timeout(connect=2.0, read=7.0)

http = urllib3.PoolManager(timeout=timeout)

resp = http.request("GET", "https://example.com/")

print(resp.status)
```

Per-request override:
```python
response = http.request("GET", "https://example.com/", timeout=Timeout(10))
```

Disabling timeouts:
```python
no_timeout = Timeout(connect=None, read=None)
response = http.request("GET", "https://example.com/", timeout=no_timeout)
```
```

--------------------------------

### PoolManager-level timeout

Source: https://urllib3.readthedocs.io/en/stable/user-guide.html

Set a default timeout for all requests at the PoolManager level, either as a float or a Timeout instance. Individual request timeouts override this.

```python
import urllib3

http = urllib3.PoolManager(timeout=3.0)

http = urllib3.PoolManager(
    timeout=urllib3.Timeout(connect=1.0, read=2.0)
)
```

--------------------------------

### Utilities > class urllib3.util.Retry

Source: https://urllib3.readthedocs.io/en/stable/reference/urllib3.util.html

Retry configuration.

Each retry attempt will create a new Retry object with updated values, so they can be safely reused.

Retries can be defined as a default for a pool:

```
retries = Retry(connect=5, read=2, redirect=5)
http = PoolManager(retries=retries)
response = http.request("GET", "https://example.com/")

```

Or per-request (which overrides the default for the pool):

```
response = http.request("GET", "https://example.com/", retries=Retry(10))

```

Retries can be disabled by passing <code>False</code>:

```
response = http.request("GET", "https://example.com/", retries=False)

```

Errors will be wrapped in <a href="https://urllib3.readthedocs.io/en/stable/reference/urllib3.exceptions.html#urllib3.exceptions.MaxRetryError" title="urllib3.exceptions.MaxRetryError"><code>MaxRetryError</code></a> unless retries are disabled, in which case the causing exception will be raised.

--------------------------------

### urllib3.HTTPSConnectionPool

Source: https://urllib3.readthedocs.io/en/stable/reference/urllib3.connectionpool.html

HTTPS connection pool class that extends HTTPConnectionPool for HTTPS connections. Uses SSL parameters to upgrade the socket.

```APIDOC
## [CLASS] urllib3.HTTPSConnectionPool

### Description
Same as HTTPConnectionPool, but HTTPS. HTTPSConnection uses one of assert_fingerprint, assert_hostname and host in this order to verify connections. If assert_hostname is False, no verification is done. The key_file, cert_file, cert_reqs, ca_certs, ca_cert_dir, ssl_version, key_password are only used if ssl is available and are fed into urllib3.util.ssl_wrap_socket() to upgrade the connection socket into an SSL socket.

### Constructor Parameters
- **host** (str)
- **port** (int | None)
- **timeout** (_TYPE_TIMEOUT | None)
- **maxsize** (int)
- **block** (bool)
- **headers** (Mapping[str, str] | None)
- **retries** (Retry | bool | int | None)
- **_proxy** (Url | None)
- **_proxy_headers** (Mapping[str, str] | None)
- **key_file** (str | None)
- **cert_file** (str | None)
- **cert_reqs** (int | str | None)
- **key_password** (str | None)
- **ca_certs** (str | None)
- **ssl_version** (int | str | None)
- **ssl_minimum_version** (ssl.TLSVersion | None)
- **ssl_maximum_version** (ssl.TLSVersion | None)
- **assert_hostname** (str | Literal[False] | None)
- **assert_fingerprint** (str | None)
- **ca_cert_dir** (str | None)
- **conn_kw** (Any)

### Attributes
- **ConnectionCls** - alias of HTTPSConnection
- **scheme** = 'https'
```
