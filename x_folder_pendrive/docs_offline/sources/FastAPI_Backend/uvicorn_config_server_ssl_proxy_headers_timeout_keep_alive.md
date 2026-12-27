# uvicorn — config server ssl proxy_headers timeout_keep_alive

- Category: FastAPI_Backend
- Library ID: /kludex/uvicorn
- Source: Context7 MCP

### Timeouts

Source: https://github.com/kludex/uvicorn/blob/main/docs/settings.md

* `--timeout-keep-alive <int>` - Close Keep-Alive connections if no new data is received within this timeout (in seconds). **Default:** *5*.
* `--timeout-graceful-shutdown <int>` - Maximum number of seconds to wait for graceful shutdown. After this timeout, the server will start terminating requests.
* `--timeout-lame-duck <int>` - Number of seconds to keep accepting connections at shutdown, before the graceful shutdown starts. Meanwhile, HTTP/1.1 connections close after their next response, and HTTP/2 connections get `GOAWAY`. See [Lame duck](server-behavior.md#lame-duck). **Default:** *0*.

--------------------------------

### HTTP

Source: https://github.com/kludex/uvicorn/blob/main/docs/settings.md

* `--proxy-headers / --no-proxy-headers` - Enable/Disable X-Forwarded-Proto, X-Forwarded-For to populate remote address info. Defaults to enabled, but is restricted to only trusting connecting IPs in the `forwarded-allow-ips` configuration.

--------------------------------

### proxy_headers default remains enabled (True)

Source: https://github.com/kludex/uvicorn/blob/main/uvicorn/config.py

The Config class defaults `proxy_headers` to `True`, so X-Forwarded-Proto / X-Forwarded-For handling is enabled by default, restricted to trusted hosts in `forwarded_allow_ips` (default `127.0.0.1,::1`).

```python
        workers: int | None = None,
        proxy_headers: bool = True,
        server_header: bool = True,
```

--------------------------------

### Config.ssl_certfile attribute and is_ssl property

Source: https://github.com/kludex/uvicorn/blob/main/uvicorn/config.py

In uvicorn/config.py, `ssl_certfile` is a `Config` attribute: it is accepted as a constructor argument and stored as `self.ssl_certfile`, and the `is_ssl` property reports the server as SSL-enabled when `ssl_certfile` (or `ssl_keyfile`/`ssl_context_factory`) is set. This directly answers where and how `ssl_certfile` lives on the Config side.

```python
        self.ssl_keyfile = ssl_keyfile
        self.ssl_certfile = ssl_certfile
        self.ssl_keyfile_password = ssl_keyfile_password
...
    @property
    def is_ssl(self) -> bool:
        return bool(self.ssl_keyfile or self.ssl_certfile or self.ssl_context_factory)
```

--------------------------------

### HTTPS

Source: https://github.com/kludex/uvicorn/blob/main/docs/settings.md

## HTTPS

The [SSL context](https://docs.python.org/3/library/ssl.html#ssl.SSLContext) can be configured with the following options:

* `--ssl-keyfile <path>` - The SSL key file.
* `--ssl-keyfile-password <str>` - The password to decrypt the ssl key.
* `--ssl-certfile <path>` - The SSL certificate file.
* `--ssl-version <int>` - The SSL version to use. **Default:** *ssl.PROTOCOL_TLS_SERVER*.
* `--ssl-cert-reqs <int>` - Whether client certificate is required. **Default:** *ssl.CERT_NONE*.
* `--ssl-ca-certs <str>` - The CA certificates file.
* `--ssl-ciphers <str>` - The ciphers to use. **Default:** OpenSSL's safe defaults.

To understand more about the SSL context options, please refer to the [Python documentation](https://docs.python.org/3/library/ssl.html).

For advanced TLS scenarios that the flags above don't cover (e.g., mutual TLS, certificate pinning, custom `SSLContext.options`), pass an `ssl_context_factory` to `uvicorn.run()` or `Config`. See [Running with HTTPS](deployment/index.md#customizing-the-ssl-context) for details.
