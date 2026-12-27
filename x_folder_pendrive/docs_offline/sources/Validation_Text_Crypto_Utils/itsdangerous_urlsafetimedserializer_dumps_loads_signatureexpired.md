# itsdangerous — URLSafeTimedSerializer dumps loads SignatureExpired

- Category: Validation_Text_Crypto_Utils
- Library ID: /pallets/itsdangerous
- Source: Context7 MCP

### max_age check raises SignatureExpired in TimestampSigner.unsign

Source: https://github.com/pallets/itsdangerous/blob/main/src/itsdangerous/timed.py

URLSafeTimedSerializer inherits TimedSerializer, whose loads() forwards max_age to TimestampSigner.unsign. When the token's age exceeds max_age (or is negative/future-dated), unsign raises SignatureExpired carrying the readable payload and the date the token was signed. This is the code that turns an expired token into a BadData-family exception when loading with max_age. It is signing, not encryption: the check is pure timestamp/HMAC validation and the payload stays inspectable via the exception attributes.

```python
        # Check timestamp is not older than max_age
        if max_age is not None:
            age = self.get_timestamp() - ts_int

            if age > max_age:
                raise SignatureExpired(
                    f"Signature age {age} > {max_age} seconds",
                    payload=value,
                    date_signed=self.timestamp_to_datetime(ts_int),
                )

            if age < 0:
                raise SignatureExpired(
                    f"Signature age {age} < 0 seconds",
                    payload=value,
                    date_signed=self.timestamp_to_datetime(ts_int),
                )
```

--------------------------------

### Exception hierarchy: SignatureExpired is a BadData subclass

Source: https://github.com/pallets/itsdangerous/blob/main/src/itsdangerous/exc.py

The exception chain BadData -> BadSignature -> BadTimeSignature -> SignatureExpired. Because SignatureExpired subclasses BadData, an expired token (signature valid but older than max_age) surfaces to the caller as a BadData-family exception when loading, which is why catching BadData is required/expected with max_age. The signed payload (not encrypted) remains available on the exception via payload and date_signed attributes.

```python
class BadData(Exception):
    """Raised if bad data of any sort was encountered. This is the base
    for all exceptions that ItsDangerous defines.

    .. versionadded:: 0.15
    """

    def __init__(self, message: str):
        super().__init__(message)
        self.message = message

    def __str__(self) -> str:
        return self.message


class BadSignature(BadData):
    """Raised if a signature does not match."""

    def __init__(self, message: str, payload: t.Any | None = None):
        super().__init__(message)

        #: The payload that failed the signature test. In some
        #: situations you might still want to inspect this, even if
        #: you know it was tampered with.
        #:
        #: .. versionadded:: 0.14
        self.payload: t.Any | None = payload


class BadTimeSignature(BadSignature):
    """Raised if a time-based signature is invalid. This is a subclass
    of :class:`BadSignature`.
    """

    def __init__(
        self,
        message: str,
        payload: t.Any | None = None,
        date_signed: datetime | None = None,
    ):
        super().__init__(message, payload)

        #: If the signature expired this exposes the date of when the
        #: signature was created. This can be helpful in order to
        #: tell the user how long a link has been gone stale.
        #:
        #: .. versionchanged:: 2.0
        #:     The datetime value is timezone-aware rather than naive.
        #:
        #: .. versionadded:: 0.14
        self.date_signed = date_signed


class SignatureExpired(BadTimeSignature):
    """Raised if a signature timestamp is older than ``max_age``. This
    is a subclass of :exc:`BadTimeSignature`.
    """
```

--------------------------------

### Unsign with max_age and SignatureExpired error

Source: https://github.com/pallets/itsdangerous/blob/main/docs/timed.rst

Attempts to unsign the previously signed string with a max_age of 5 seconds. Raises SignatureExpired because the signature age is 15 seconds, exceeding the limit.

```python
s.unsign(string, max_age=5)
Traceback (most recent call last):
  ...
itsdangerous.exc.SignatureExpired: Signature age 15 > 5 seconds
```

--------------------------------

### Serialization Interface > Responding to Failure

Source: https://github.com/pallets/itsdangerous/blob/main/docs/serializer.rst

Exceptions have helpful attributes which allow you to inspect the
payload if the signature check failed. This has to be done with extra
care because at that point you know that someone tampered with your data
but it might be useful for debugging purposes.

```python
from itsdangerous.serializer import Serializer
from itsdangerous.exc import BadSignature, BadData

s = URLSafeSerializer("secret-key")
decoded_payload = None

try:
    decoded_payload = s.loads(data)
    # This payload is decoded and safe
except BadSignature as e:
    if e.payload is not None:
        try:
            decoded_payload = s.load_payload(e.payload)
        except BadData:
            pass
        # This payload is decoded but unsafe because someone
        # tampered with the signature. The decode (load_payload)
        # step is explicit because it might be unsafe to unserialize
        # the payload (think pickle instead of json!)
```

If you don’t want to inspect attributes to figure out what exactly went
wrong you can also use `loads_unsafe()`:

```python
sig_okay, payload = s.loads_unsafe(data)
```

The first item in the returned tuple is a boolean that indicates if the
signature was correct.

--------------------------------

### Version 2.0.0

Source: https://github.com/pallets/itsdangerous/blob/main/docs/changes.rst

## Version 2.0.0

Released 2021-05-11

- Drop support for Python 2 and 3.5.
- JWS support (`JSONWebSignatureSerializer`,
  `TimedJSONWebSignatureSerializer`) is deprecated. Use a dedicated
  JWS/JWT library such as authlib instead. [#129](https://github.com/pallets/itsdangerous/issues/129)
- Importing `itsdangerous.json` is deprecated. Import Python’s
  `json` module instead. [#152](https://github.com/pallets/itsdangerous/pull/152)
- Simplejson is no longer used if it is installed. To use a different
  library, pass it as `Serializer(serializer=...)`. [#146](https://github.com/pallets/itsdangerous/issues/146)
- `datetime` values are timezone-aware with `timezone.utc`. Code
  using `TimestampSigner.unsign(return_timestamp=True)` or
  `BadTimeSignature.date_signed` may need to change. [#150](https://github.com/pallets/itsdangerous/issues/150)
- If a signature has an age less than 0, it will raise
  `SignatureExpired` rather than appearing valid. This can happen if
  the timestamp offset is changed. [#126](https://github.com/pallets/itsdangerous/issues/126)
- `BadTimeSignature.date_signed` is always a `datetime` object
  rather than an `int` in some cases. [#124](https://github.com/pallets/itsdangerous/issues/124)
- Added support for key rotation. A list of keys can be passed as
  `secret_key`, oldest to newest. The newest key is used for
  signing, all keys are tried for unsigning. [#141](https://github.com/pallets/itsdangerous/pull/141)
- Removed the default SHA-512 fallback signer from
  `default_fallback_signers`. [#155](https://github.com/pallets/itsdangerous/issues/155)
- Add type information for static typing tools. [#186](https://github.com/pallets/itsdangerous/pull/186)
