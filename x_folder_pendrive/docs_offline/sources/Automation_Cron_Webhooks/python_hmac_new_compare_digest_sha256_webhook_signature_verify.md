# python — hmac new compare_digest sha256 webhook signature verify

- Category: Automation_Cron_Webhooks
- Library ID: /python/cpython
- Source: Context7 MCP

### hmac.compare_digest(a, b)

Source: https://github.com/python/cpython/blob/main/Doc/library/hmac.rst

Compares two strings or bytes-like objects for equality using a constant-time comparison to prevent timing attacks. Both inputs must be of the same type.

```APIDOC
## hmac.compare_digest(a, b)

### Description
Return `a == b`. This function uses an approach designed to prevent timing analysis by avoiding content-based short circuiting behaviour, making it appropriate for cryptography.

### Parameters
- **a** (`str` | bytes-like object) - First object to compare. Must be an ASCII-only `str` or a bytes-like object, and must match the type of `b`.
- **b** (`str` | bytes-like object) - Second object to compare. Must be an ASCII-only `str` or a bytes-like object, and must match the type of `a`.

### Returns
- **bool** - Returns `True` if `a == b`, otherwise `False`.

### Notes
- If `a` and `b` are of different lengths, or if an error occurs, a timing attack could theoretically reveal information about the types and lengths of `a` and `b`—but not their values.
```

--------------------------------

### Safely validating peer process identity with an HMAC-SHA256 challenge-response handshake

Source: https://github.com/python/cpython/blob/main/Lib/multiprocessing/connection.py

Before trusting a connection, multiprocessing.connection authenticates the peer process's identity: the server sends an unpredictable random challenge prefixed with a '{digest_name}' header (default 'sha256'), and the peer must reply with an HMAC of the challenge keyed with the shared authkey. _verify_challenge recomputes the expected MAC and compares it with hmac.compare_digest (constant-time), raising AuthenticationError on any length or digest mismatch, so a connecting process is validated safely over local pipes/sockets with no network access.

```python
def _verify_challenge(authkey, message, response):
    """Verify MAC challenge

    If our message did not include a digest_name prefix, the client is allowed
    to select a stronger digest_name from _ALLOWED_DIGESTS.

    In case our message is prefixed, a client cannot downgrade to a weaker
    algorithm, because the MAC is calculated over the entire message
    including the '{digest_name}' prefix.
    """
    import hmac
    response_digest, response_mac = _get_digest_name_and_payload(response)
    response_digest = response_digest or 'md5'
    try:
        expected = hmac.new(authkey, message, response_digest).digest()
    except ValueError:
        raise AuthenticationError(f'{response_digest=} unsupported')
    if len(expected) != len(response_mac):
        raise AuthenticationError(
                f'expected {response_digest!r} of length {len(expected)} '
                f'got {len(response_mac)}')
    if not hmac.compare_digest(expected, response_mac):
        raise AuthenticationError('digest received was wrong')


def deliver_challenge(connection, authkey: bytes, digest_name='sha256'):
    if not isinstance(authkey, bytes):
        raise ValueError(
            "Authkey must be bytes, not {0!s}".format(type(authkey)))
    assert MESSAGE_LENGTH > _MD5ONLY_MESSAGE_LENGTH, "protocol constraint"
    message = os.urandom(MESSAGE_LENGTH)
    message = b'{%s}%s' % (digest_name.encode('ascii'), message)
    # Even when sending a challenge to a legacy client that does not support
    # digest prefixes, they'll take the entire thing as a challenge and
    # respond to it with a raw HMAC-MD5.
    connection.send_bytes(_CHALLENGE + message)
    response = connection.recv_bytes(256)        # reject large message
    try:
        _verify_challenge(authkey, message, response)
    except AuthenticationError:
        connection.send_bytes(_FAILURE)
        raise
    else:
        connection.send_bytes(_WELCOME)
```

--------------------------------

### hmac.compare_digest(a, b)

Source: https://github.com/python/cpython/blob/main/Doc/library/hmac.rst

Return `a == b`.  This function uses an approach designed to prevent
timing analysis by avoiding content-based short circuiting behaviour,
making it appropriate for cryptography.  *a* and *b* must both be of the
same type: either [`str`](../builtins/stdtypes.md#str) (ASCII only, as e.g. returned by
[`HMAC.hexdigest()`](#hmac.HMAC.hexdigest)), or a [bytes-like object](../glossary.md#term-bytes-like-object).

#### NOTE
If *a* and *b* are of different lengths, or if an error occurs,
a timing attack could theoretically reveal information about the
types and lengths of *a* and *b*—but not their values.

#### Versionadded
Added in version 3.3.

#### Versionchanged
Changed in version 3.10: The function uses OpenSSL’s `CRYPTO_memcmp()` internally when
available.

--------------------------------

### Symmetrically sign and verify values with hashlib.blake2b and hmac.compare_digest

Source: https://github.com/python/cpython/blob/main/Doc/library/hashlib.rst

Documented practical example of keyed signing plus verification: hashlib.blake2b is used with a secret key to produce a signature, and hmac.compare_digest provides a constant-time comparison so tampering is detected. This is the hashlib+hmac recipe that pairs with secrets/base64 for authenticating tokens or URLs.

```rst
As a practical example, a web application can symmetrically sign cookies sent
to users and later verify them to make sure they weren't tampered with::

    >>> from hashlib import blake2b
    >>> from hmac import compare_digest
    >>>
    >>> SECRET_KEY = b'pseudorandomly generated server secret key'
    >>> AUTH_SIZE = 16
    >>>
    >>> def sign(cookie):
    ...     h = blake2b(digest_size=AUTH_SIZE, key=SECRET_KEY)
    ...     h.update(cookie)
    ...     return h.hexdigest().encode('utf-8')
    >>>
    >>> def verify(cookie, sig):
    ...     good_sig = sign(cookie)
    ...     return compare_digest(good_sig, sig)
    >>>
    >>> cookie = b'user-alice'
    >>> sig = sign(cookie)
    >>> print("{0},{1}".format(cookie.decode('utf-8'), sig))
    user-alice,b'43b3c982cf697e0c5ab22172d1ca7421'
    >>> verify(cookie, sig)
    True
```

--------------------------------

### hmac.digest(): fast inline HMAC with a named digest such as 'sha256'

Source: https://github.com/python/cpython/blob/main/Lib/hmac.py

Defines hmac.digest(key, msg, digest); the third argument is a hash name suitable for hashlib.new() (e.g. 'sha256'), and the result is returned as raw bytes. This directly answers how hmac.digest takes key, message, and digest='sha256'.

```python
def digest(key, msg, digest):
    """Fast inline implementation of HMAC.

    key: bytes or buffer, The key for the keyed hash object.
    msg: bytes or buffer, Input message.
    digest: A hash name suitable for hashlib.new() for best performance. *OR*
            A hashlib constructor returning a new hash object. *OR*
            A module supporting PEP 247.
    """
    if _hashopenssl and isinstance(digest, (str, _functype)):
        try:
            return _hashopenssl.hmac_digest(key, msg, digest)
        except OverflowError:
            # OpenSSL's HMAC limits the size of the key to INT_MAX.
            # Instead of falling back to HACL* implementation which
            # may still not be supported due to a too large key, we
            # directly switch to the pure Python fallback instead
            # even if we could have used streaming HMAC for small keys
            # but large messages.
            return _compute_digest_fallback(key, msg, digest)
        except _hashopenssl.UnsupportedDigestmodError:
            pass

    if _hmac and isinstance(digest, str):
        try:
            return _hmac.compute_digest(key, msg, digest)
        except (OverflowError, _hmac.UnknownHashError):
            # HACL* HMAC limits the size of the key to UINT32_MAX
            # so we fallback to the pure Python implementation even
            # if streaming HMAC may have been used for small keys
            # and large messages.
            pass

    return _compute_digest_fallback(key, msg, digest)
```
