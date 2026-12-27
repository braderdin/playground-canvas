# requests — Session HTTPAdapter Retry timeout stream auth

- Category: Pydantic_HTTPX_UV
- Library ID: /psf/requests
- Source: Context7 MCP

### Configuring Automatic Retries with urllib3 Retry

Source: https://github.com/psf/requests/blob/main/docs/user/advanced.rst

Configures automatic request retries with backoff and HTTP status code triggers using urllib3.util.Retry mounted through an HTTPAdapter. By default, Requests does not retry failed connections.

```python
from urllib3.util import Retry
from requests import Session
from requests.adapters import HTTPAdapter

s = Session()
retries = Retry(
    total=3,
    backoff_factor=0.1,
    status_forcelist=[502, 503, 504],
    allowed_methods={'POST'},
)
s.mount('https://', HTTPAdapter(max_retries=retries))
```

--------------------------------

### Set separate connect and read timeouts with a tuple

Source: https://github.com/psf/requests/blob/main/docs/user/advanced.rst

Sets the connect and read timeouts individually by passing a tuple of (connect, read) seconds.

```python
r = requests.get('https://github.com', timeout=(3.05, 27))
```

--------------------------------

### Stream response content with stream=True

Source: https://github.com/psf/requests/blob/main/docs/api.rst

Use stream=True on request methods to stream responses and read raw content in chunks using iter_content(). This replaces the 0.x prefetch=False option.

```python
# in 0.x, passing prefetch=False would accomplish the same thing
r = requests.get('https://api.github.com/events', stream=True)
for chunk in r.iter_content(8192):
    ...
```

--------------------------------

### Set combined connect and read timeout

Source: https://github.com/psf/requests/blob/main/docs/user/advanced.rst

Applies a single timeout value to both the connect and read timeouts. By default, requests do not time out unless explicitly set.

```python
r = requests.get('https://github.com', timeout=5)
```

--------------------------------

### Transport Adapters > Example: Automatic Retries

Source: https://github.com/psf/requests/blob/main/docs/user/advanced.rst

By default, Requests does not retry failed connections. However, it is possible
to implement automatic retries with a powerful array of features, including
backoff, within a Requests `Session` using the
[urllib3.util.Retry](https://urllib3.readthedocs.io/en/stable/reference/urllib3.util.html#urllib3.util.Retry) class:
