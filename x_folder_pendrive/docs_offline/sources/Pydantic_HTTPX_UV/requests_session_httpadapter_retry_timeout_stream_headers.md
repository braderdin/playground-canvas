# requests — session httpadapter retry timeout stream headers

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

### Timeouts

Source: https://github.com/psf/requests/blob/main/docs/user/advanced.rst

Most requests to external servers should have a timeout attached, in case the
server is not responding in a timely manner. By default, requests do not time
out unless a timeout value is set explicitly. Without a timeout, your code may
hang for minutes or more.

The **connect** timeout is the number of seconds Requests will wait for your
client to establish a connection to a remote machine (corresponding to the
[connect()](https://linux.die.net/man/2/connect)) call on the socket. It’s a good practice to set connect timeouts
to slightly larger than a multiple of 3, which is the default [TCP packet
retransmission window](https://datatracker.ietf.org/doc/html/rfc2988).

Once your client has connected to the server and sent the HTTP request, the
**read** timeout is the number of seconds the client will wait for the server
to send a response. (Specifically, it’s the number of seconds that the client
will wait *between* bytes sent from the server. In 99.9% of cases, this is the
time before the server sends the first byte).

If you specify a single value for the timeout, like this:

The timeout value will be applied to both the `connect` and the `read`
timeouts. Specify a tuple if you would like to set the values separately:

If the remote server is very slow, you can tell Requests to wait forever for
a response, by passing None as a timeout value and then retrieving a cup of
coffee.

--------------------------------

### Set combined connect and read timeout

Source: https://github.com/psf/requests/blob/main/docs/user/advanced.rst

Applies a single timeout value to both the connect and read timeouts. By default, requests do not time out unless explicitly set.

```python
r = requests.get('https://github.com', timeout=5)
```

--------------------------------

### HTTPAdapter.send maps urllib3 MaxRetryError to requests exceptions

Source: https://github.com/psf/requests/blob/main/src/requests/adapters.py

In HTTPAdapter.send, urllib3's urlopen can raise MaxRetryError. This handler inspects e.reason: a ConnectTimeoutError (that isn't a NewConnectionError) is re-raised as requests.exceptions.ConnectTimeout (hence it is safe to retry on connect timeouts, since the error is specifically a connect-phase timeout), while ResponseError/_ProxyError/_SSLError map to RetryError/ProxyError/SSLError respectively. Anything else falls through to raise ConnectionError(e, request=request), which attaches the original urllib3 MaxRetryError as the first positional arg of the new exceptions.exceptions.ConnectionError (stored in its args, accessible via e.args[0] / iteration), so the underlying MaxRetryError is preserved on the raised exception.

```python
        except MaxRetryError as e:
            if isinstance(e.reason, ConnectTimeoutError):
                # TODO: Remove this in 3.0.0: see #2811
                if not isinstance(e.reason, NewConnectionError):
                    raise ConnectTimeout(e, request=request)

            if isinstance(e.reason, ResponseError):
                raise RetryError(e, request=request)

            if isinstance(e.reason, _ProxyError):
                raise ProxyError(e, request=request)

            if isinstance(e.reason, _SSLError):
                # This branch is for urllib3 v1.22 and later.
                raise SSLError(e, request=request)

            raise ConnectionError(e, request=request)
```
