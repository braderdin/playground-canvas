# aiosmtplib — send SMTP start_tls EmailMessage attachment async

- Category: Email_SMTP_Notifications
- Library ID: /cole/aiosmtplib
- Source: Context7 MCP

### send

Source: https://github.com/cole/aiosmtplib

Top-level convenience coroutine for sending one message. It creates an SMTP client, connects, sends the message, then disconnects inside an async with block.

```APIDOC
## send

### Description
Top-level convenience coroutine for sending one message. It creates an SMTP client, connects, sends the message, then disconnects inside an async with block.

### Signature
```python
async def send(
    message: email.message.EmailMessage | email.message.Message | str | bytes,
    /,
    *,
    sender: str | None = None,
    recipients: str | Sequence[str] | None = None,
    mail_options: Sequence[str] | None = None,
    rcpt_options: Sequence[str] | None = None,
    hostname: str | None = "localhost",
    port: int | None = None,
    username: str | bytes | None = None,
    password: str | bytes | None = None,
    oauth_token_generator: SMTPTokenGenerator | None = None,
    local_hostname: str | None = None,
    source_address: tuple[str, int] | None = None,
    timeout: float | None = DEFAULT_TIMEOUT,
    use_tls: bool = False,
    start_tls: bool | None = None,
    validate_certs: bool = True,
    client_cert: str | None = None,
    client_key: str | None = None,
    tls_context: ssl.SSLContext | None = None,
    cert_bundle: str | None = None,
    socket_path: SocketPathType | None = None,
    sock: socket.socket | None = None,
) -> tuple[dict[str, SMTPResponse], str]:
```

### Parameters
#### Positional Arguments
- **message** (email.message.EmailMessage | email.message.Message | str | bytes) - Required - The message to send.

#### Keyword Arguments
- **sender** (str | None) - Optional - The sender address.
- **recipients** (str | Sequence[str] | None) - Optional - The recipient address(es).
- **mail_options** (Sequence[str] | None) - Optional - Mail options.
- **rcpt_options** (Sequence[str] | None) - Optional - RCPT options.
- **hostname** (str | None) - Optional - The SMTP server hostname. Defaults to "localhost".
- **port** (int | None) - Optional - The SMTP server port.
- **username** (str | bytes | None) - Optional - The username for authentication.
- **password** (str | bytes | None) - Optional - The password for authentication.
- **oauth_token_generator** (SMTPTokenGenerator | None) - Optional - A callable that returns an OAuth token.
- **local_hostname** (str | None) - Optional - The local hostname.
- **source_address** (tuple[str, int] | None) - Optional - The source address.
- **timeout** (float | None) - Optional - The timeout in seconds. Defaults to DEFAULT_TIMEOUT.
- **use_tls** (bool) - Optional - Whether to use TLS. Defaults to False.
- **start_tls** (bool | None) - Optional - Whether to start TLS.
- **validate_certs** (bool) - Optional - Whether to validate certificates. Defaults to True.
- **client_cert** (str | None) - Optional - The client certificate.
- **client_key** (str | None) - Optional - The client key.
- **tls_context** (ssl.SSLContext | None) - Optional - The TLS context.
- **cert_bundle** (str | None) - Optional - The certificate bundle.
- **socket_path** (SocketPathType | None) - Optional - The socket path.
- **sock** (socket.socket | None) - Optional - An existing socket.

### Returns
- **tuple[dict[str, SMTPResponse], str]** - A tuple containing a dictionary of SMTP responses and a string.

### Import Path
`from aiosmtplib import send`

### Module
`src/aiosmtplib/api.py`
```

--------------------------------

### send()

Source: https://github.com/cole/aiosmtplib

Sends an email message using the aiosmtplib library. It constructs an SMTP client from the provided options and either sends a raw message or a message object, returning the same result as SMTP.sendmail.

```APIDOC
## send()

### Description
Sends an email message using the aiosmtplib library. It constructs an SMTP client from the provided options and either sends a raw message or a message object, returning the same result as SMTP.sendmail.

### Return Type
`tuple[dict[str, SMTPResponse], str]` — the same return as [`SMTP.sendmail`](smtp-send.md#sendmail):

- First element: an error dictionary with one entry per refused recipient, mapping the recipient address to its [`SMTPResponse`](response.md). Empty when all recipients were accepted.
- Second element: the message sent by the server in response to the DATA command (often contains a message id).

### Raises

| Error | Condition |
|-------|-----------|
| `ValueError` | `message` is raw `str`/`bytes` without `sender`/`recipients`; or one of the mutually exclusive option combinations passed to the underlying `SMTP` constructor (`password` + `oauth_token_generator`, `start_tls` + `use_tls`, `tls_context` + `client_cert`, `sock` + `socket_path`, `sock`/`socket_path` + `port`, `sock`/`socket_path` + `use_tls` without `hostname`, invalid `local_hostname`). |
| `SMTPConnectError` / `SMTPConnectTimeoutError` / `SMTPConnectResponseError` | Connection failure (see [errors.md](../errors.md)). |
| `SMTPServerDisconnected` | Server drops the connection mid-transaction. |
| `SMTPHeloError`, `SMTPAuthenticationError`, `SMTPSenderRefused`, `SMTPRecipientRefused`, `SMTPRecipientsRefused`, `SMTPDataError`, `SMTPResponseException`, `SMTPNotSupported`, `SMTPTimeoutError` | Propagated from the corresponding [`SMTP`](smtp.md) method. |

### Implementation
Under the hood `send` constructs an `SMTP(hostname=..., port=..., ...)` from every option except `mail_options`/`rcpt_options`, then runs:

```python
async with client:
    if isinstance(message, (str, bytes)):
        result = await client.sendmail(sender, recipients, message, mail_options=..., rcpt_options=...)
    else:
        result = await client.send_message(message, sender=..., recipients=..., mail_options=..., rcpt_options=...)
```

(see `src/aiosmtplib/api.py:103-146`).
```

--------------------------------

### aiosmtplib.send

Source: https://github.com/cole/aiosmtplib

One-shot coroutine to send an email. Accepts the same configuration options as the SMTP constructor.

```APIDOC
## aiosmtplib.send

### Description
One-shot coroutine to send an email. Accepts the same configuration options as the SMTP constructor.

### Parameters
#### Keyword Arguments
- **hostname** (str | None) - Optional - Server name (or IP) to connect to. Must not contain \r\n (else ValueError). Default: None ("localhost" on send).
- **port** (int | None) - Optional - Server port. Resolved by _get_default_port: 465 when use_tls, 587 when start_tls (truthy), else 25. Default: None.
- **username** (str | bytes | None) - Optional - Login username used after connect. Default: None.
- **password** (str | bytes | None) - Optional - Login password. Mutually exclusive with oauth_token_generator (else ValueError). Default: None.
- **oauth_token_generator** (SMTPTokenGenerator | None) - Optional - Async callable returning an OAuth2 token for XOAUTH2 after connect. Requires username and server advertising xoauth2 (else SMTPException). Mutually exclusive with password. Default: None.
- **local_hostname** (str | None) - Optional - FQDN sent in HELO/EHLO; defaults to socket.getfqdn() at connect. Must be non-empty and free of whitespace/control characters (else ValueError). Default: None.
- **source_address** (tuple[str, int] | None) - Optional - (host, port) applied via local_addr when creating the connection. Default: None.
- **timeout** (float | None) - Optional - Timeout in seconds for connect, TLS handshake, and command round trips. Default: 60.
- **use_tls** (bool) - Optional - Initial connection is made over TLS/SSL. Mutually exclusive with start_tls (a truthy start_tls plus use_tls raises ValueError). Default: False.
- **start_tls** (bool | None) - Optional - STARTTLS upgrade on connect: None = upgrade only if server advertises starttls (and not already TLS); True = upgrade unconditionally; False = no upgrade. Mutually exclusive with use_tls. Default: None.
- **validate_certs** (bool) - Optional - Validate the server certificate (drives ssl.SSLContext.check_hostname/verify_mode). Default: True.
- **client_cert** (str | None) - Optional - Path to a client-side TLS certificate. Mutually exclusive with tls_context (else ValueError). Default: None.
- **client_key** (str | None) - Optional - Path to the client-side TLS key (loaded with client_cert via load_cert_chain). Default: None.
- **tls_context** (ssl.SSLContext | None) - Optional - Pre-built ssl.SSLContext. Mutually exclusive with client_cert/client_key. Default: None.
- **cert_bundle** (str | None) - Optional - CA bundle path loaded via context.load_verify_locations(cafile=...). Default: None.
- **socket_path** (SocketPathType | None) - Optional - Unix domain socket path (str | bytes | os.PathLike[str]); uses loop.create_unix_connection. Not compatible with port or sock. Default: None.
- **sock** (socket.socket | None) - Optional - Existing connected socket; control transfers to the asyncio connection (closed on disconnect). Not compatible with port or socket_path. Default: None.

### Response
Returns the result of sending (implementation-specific).
```

--------------------------------

### SMTP.__init__

Source: https://github.com/cole/aiosmtplib

Constructor for the SMTP client class. Initializes connection parameters for an SMTP session, including hostname, port, authentication credentials, TLS settings, and socket options. All parameters are keyword-only.

```APIDOC
## SMTP.__init__

### Description
Constructor for the SMTP client class. Initializes connection parameters for an SMTP session, including hostname, port, authentication credentials, TLS settings, and socket options. All parameters are keyword-only.

### Method
Constructor

### Signature
```python
def __init__(
    self,
    *,
    hostname: str | None = None,
    port: int | None = None,
    username: str | bytes | None = None,
    password: str | bytes | None = None,
    oauth_token_generator: SMTPTokenGenerator | None = None,
    local_hostname: str | None = None,
    source_address: tuple[str, int] | None = None,
    timeout: float | None = DEFAULT_TIMEOUT,
    use_tls: bool = False,
    start_tls: bool | None = None,
    validate_certs: bool = True,
    client_cert: str | None = None,
    client_key: str | None = None,
    tls_context: ssl.SSLContext | None = None,
    cert_bundle: str | None = None,
    socket_path: SocketPathType | None = None,
    sock: socket.socket | None = None,
) -> None:
```

### Parameters
All parameters are keyword-only.

- **hostname** (`str | None`) - Optional - Server name (or IP) to connect to. Defaults to `None` (→ `"localhost"` at connect).
- **port** (`int | None`) - Optional - Server port; defaults to `465` (`SMTP_TLS_PORT`) if `use_tls`, `587` (`SMTP_STARTTLS_PORT`) if `start_tls`, else `25` (`SMTP_PORT`).
- **username** (`str | bytes | None`) - Optional - Username to login with after connect.
- **password** (`str | bytes | None`) - Optional - Password for login. Mutually exclusive with `oauth_token_generator`.
- **oauth_token_generator** (`SMTPTokenGenerator | None`) - Optional - Async callable returning an OAuth2 access token used for XOAUTH2 after connect. Mutually exclusive with `password`; requires `username`.
- **local_hostname** (`str | None`) - Optional - FQDN used in HELO/EHLO; defaults to `socket.getfqdn()` result.
- **source_address** (`tuple[str, int] | None`) - Optional - `(host, port)` the socket binds to as source address before connecting.
- **timeout** (`float | None`) - Optional - Default timeout value, in seconds. Defaults to `60`.
- **use_tls** (`bool`) - Optional - Make the initial connection over TLS/SSL. Mutually exclusive with `start_tls`. Defaults to `False`.
- **start_tls** (`bool | None`) - Optional - STARTTLS upgrade on connect: `None` = upgrade if supported, `True` = always upgrade, `False` = never. Mutually exclusive with `use_tls`. Defaults to `None`.
- **validate_certs** (`bool`) - Optional - Validate server certificates. Defaults to `True`.
- **client_cert** (`str | None`) - Optional - Path to client-side TLS certificate. Mutually exclusive with `tls_context`.
- **client_key** (`str | None`) - Optional - Path to client-side TLS key.
- **tls_context** (`ssl.SSLContext | None`) - Optional - Existing `ssl.SSLContext` for TLS. Mutually exclusive with `client_cert`/`client_key`.
- **cert_bundle** (`str | None`) - Optional - Path to a CA certificate bundle for TLS verification.
- **socket_path** (`SocketPathType | None`) - Optional - Unix domain socket path. Not compatible with `port` or `sock`.
- **sock** (`socket.socket | None`) - Optional - Existing connected socket. Not compatible with `port` or `socket_path`; ownership transfers to the asyncio connection.

### Raises
`ValueError` for mutually exclusive or invalid options (validated in `_validate_config`):
- `password` and `oauth_token_generator` both given
- `start_tls` (truthy) and `use_tls` both given
- `tls_context` and `client_cert` both given
- `sock` and `socket_path` both given
- `sock`/`socket_path` given together with a `port`
- `sock`/`socket_path` with `use_tls` but no `hostname` (needed for SNI/cert validation)
- `local_hostname` empty, or containing whitespace/control characters
- `hostname` containing `\r` or `\n`
```

--------------------------------

### starttls

Source: https://github.com/cole/aiosmtplib

Upgrades the current connection to TLS using the SMTP STARTTLS extension. Per RFC 3207, the client discards all previously learned server state. Raises SMTPException if the connection already uses TLS or if the server does not advertise the starttls extension.

```APIDOC
## starttls

### Description
Upgrades the current connection to TLS via the SMTP STARTTLS extension. Per RFC 3207, the client then discards all previously learned server state (`_reset_server_state()`).

### Method
async def starttls(self, *, server_hostname: str | None = None, validate_certs: bool | None = None, client_cert: str | Literal[Default.token] | None = Default.token, client_key: str | Literal[Default.token] | None = Default.token, cert_bundle: str | Literal[Default.token] | None = Default.token, tls_context: ssl.SSLContext | Literal[Default.token] | None = Default.token, timeout: float | Literal[Default.token] | None = Default.token) -> SMTPResponse

### Parameters
#### Keyword Arguments
- **server_hostname** (str | None) - Optional - Defaults to `self.hostname`.
- **validate_certs** (bool | None) - Optional - Controls certificate validation.
- **client_cert** (str | Literal[Default.token] | None) - Optional - Client certificate.
- **client_key** (str | Literal[Default.token] | None) - Optional - Client key.
- **cert_bundle** (str | Literal[Default.token] | None) - Optional - CA bundle file.
- **tls_context** (ssl.SSLContext | Literal[Default.token] | None) - Optional - TLS context.
- **timeout** (float | Literal[Default.token] | None) - Optional - Timeout for the operation.

### Response
#### Success Response
- Returns an `SMTPResponse` object.

### Errors
- **SMTPException** - If the connection already uses TLS or if the server does not advertise the `starttls` extension.
- **SMTPServerDisconnected** - If the server disconnects.
- **ValueError** - If invalid options are provided.
- **SMTPTimeoutError** - On timeout.
```
