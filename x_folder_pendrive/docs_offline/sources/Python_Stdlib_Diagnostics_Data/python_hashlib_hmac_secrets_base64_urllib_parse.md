# python — hashlib hmac secrets base64 urllib.parse

- Category: Python_Stdlib_Diagnostics_Data
- Library ID: /python/cpython
- Source: Context7 MCP

### base64.standard_b64encode(s)

Source: https://github.com/python/cpython/blob/main/Doc/library/base64.rst

Encodes a bytes-like object using the standard Base64 alphabet and returns the encoded bytes.

```APIDOC
## base64.standard_b64encode(s)

### Description
Encode bytes-like object *s* using the standard Base64 alphabet and return the encoded `bytes`.

### Parameters
- **s** (*bytes-like object*) - Required - The binary data to encode.

### Returns
- **bytes** - The Base64 encoded bytes.
```

--------------------------------

### secrets: cryptographically strong token generation and hmac compare_digest

Source: https://github.com/python/cpython/blob/main/Lib/secrets.py

The secrets module's token generators (token_bytes, token_hex, token_urlsafe) produce cryptographically strong random tokens; compare_digest is imported from hmac for constant-time comparison of tokens/digests, as exported in secrets.__all__ and documented for hash verification.

```python
from hmac import compare_digest
# ...
DEFAULT_ENTROPY = 32  # number of bytes to return by default

def token_bytes(nbytes=None):
    """Return a random byte string containing *nbytes* bytes.

    If *nbytes* is ``None`` or not supplied, a reasonable
    default is used.

    >>> token_bytes(16)  #doctest:+SKIP
    b'\\xebr\\x17D*t\\xae\\xd4\\xe3S\\xb6\\xe2\\xebP1\\x8b'

    """
    if nbytes is None:
        nbytes = DEFAULT_ENTROPY
    return _sysrand.randbytes(nbytes)

def token_hex(nbytes=None):
    """Return a random text string, in hexadecimal.

    The string has *nbytes* random bytes, each byte converted to two
    hex digits.  If *nbytes* is ``None`` or not supplied, a reasonable
    default is used.

    >>> token_hex(16)  #doctest:+SKIP
    'f9bf78b9a18ce6d46a0cd2b0b86df9da'

    """
    return token_bytes(nbytes).hex()

def token_urlsafe(nbytes=None):
    """Return a random URL-safe text string, in Base64 encoding.

    The string has *nbytes* random bytes.  If *nbytes* is ``None``
    or not supplied, a reasonable default is used.

    >>> token_urlsafe(16)  #doctest:+SKIP
    'Drmhze6EPcv0fN_81Bj-nA'

    """
    tok = token_bytes(nbytes)
    return base64.urlsafe_b64encode(tok).rstrip(b'=').decode('ascii')
```

--------------------------------

### base64.urlsafe_b64encode(s, *, padded=True)

Source: https://github.com/python/cpython/blob/main/Doc/library/base64.rst

Encodes a bytes-like object using the URL- and filesystem-safe Base64 alphabet, substituting '-' for '+' and '_' for '/'.

```APIDOC
## base64.urlsafe_b64encode(s, *, padded=True)

### Description
Encode bytes-like object *s* using the URL- and filesystem-safe alphabet, which substitutes `-` instead of `+` and `_` instead of `/` in the standard Base64 alphabet, and return the encoded `bytes`.

### Parameters
- **s** (*bytes-like object*) - Required - The binary data to encode.
- **padded** (*bool*, optional) - If true (default), the result may contain `=` padding characters. If false, padding is omitted.

### Returns
- **bytes** - The URL-safe Base64 encoded bytes.
```

--------------------------------

### secrets.token_urlsafe(nbytes=None)

Source: https://github.com/python/cpython/blob/main/Doc/library/secrets.rst

Generates a random Base64-encoded URL-safe text string. Suitable for creating hard-to-guess tokens in URLs, password resets, and security links.

```APIDOC
### secrets.token_urlsafe(nbytes=None)

Return a random URL-safe text string, containing *nbytes* random bytes. The text is Base64 encoded, so on average each byte results in approximately 1.3 characters.

#### Parameters
- **nbytes** (`int`, optional) - Number of random bytes to use before encoding. If `None` or omitted, `DEFAULT_ENTROPY` is used.

#### Returns
- `str` - A URL-safe Base64-encoded random text string.
```

--------------------------------

### secrets.token_bytes(nbytes=None)

Source: https://github.com/python/cpython/blob/main/Doc/library/secrets.rst

Generates a random byte string containing a specified number of bytes. If no size is given, DEFAULT_ENTROPY is used.

```APIDOC
### secrets.token_bytes(nbytes=None)

Return a random byte string containing *nbytes* number of bytes.

#### Parameters
- **nbytes** (`int`, optional) - Number of random bytes to generate. If `None` or omitted, `DEFAULT_ENTROPY` is used.

#### Returns
- `bytes` - A random byte string.
```
