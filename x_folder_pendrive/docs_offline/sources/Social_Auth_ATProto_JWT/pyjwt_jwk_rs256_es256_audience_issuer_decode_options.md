# pyjwt — jwk rs256 es256 audience issuer decode options

- Category: Social_Auth_ATProto_JWT
- Library ID: /jpadilla/pyjwt
- Source: Context7 MCP

### PyJWKClient usage to decode JWT with RS256

Source: https://github.com/jpadilla/pyjwt/blob/master/docs/changelog.rst

Introduced in v2.0.0, this example shows how to use PyJWKClient to fetch signing keys from a JWKS URL and decode a token. It requires the cryptography library and uses the 'RS256' algorithm with audience and verify_exp options.

```python
import jwt
from jwt import PyJWKClient

token = "eyJ0eXAiOiJKV1QiLCJhbGciOiJSUzI1NiIsImtpZCI6Ik5FRTFRVVJCT1RNNE16STVSa0ZETlRZeE9UVTFNRGcyT0Rnd1EwVXpNVGsxUWpZeVJrUkZRdyJ9.eyJpc3MiOiJodHRwczovL2Rldi04N2V2eDlydS5hdXRoMC5jb20vIiwic3ViIjoiYVc0Q2NhNzl4UmVMV1V6MGFFMkg2a0QwTzNjWEJWdENAY2xpZW50cyIsImF1ZCI6Imh0dHBzOi8vZXhwZW5zZXMtYXBpIiwiaWF0IjoxNTcyMDA2OTU0LCJleHAiOjE1NzIwMDY5NjQsImF6cCI6ImFXNENjYTc5eFJlTFdVejBhRTJINmtEME8zY1hCVnRDIiwiZ3R5IjoiY2xpZW50LWNyZWRlbnRpYWxzIn0.PUxE7xn52aTCohGiWoSdMBZGiYAHwE5FYie0Y1qUT68IHSTXwXVd6hn02HTah6epvHHVKA2FqcFZ4GGv5VTHEvYpeggiiZMgbxFrmTEY0csL6VNkX1eaJGcuehwQCRBKRLL3zKmA5IKGy5GeUnIbpPHLHDxr-GXvgFzsdsyWlVQvPX2xjeaQ217r2PtxDeqjlf66UYl6oY6AqNS8DH3iryCvIfCcybRZkc_hdy-6ZMoKT6Piijvk_aXdm7-QQqKJFHLuEqrVSOuBqqiNfVrG27QzAPuPOxvfXTVLXL2jek5meH6n-VWgrBdoMFH93QEszEDowDAEhQPHVs0xj7SIzA"
kid = "NEE1QURBOTM4MzI5RkFDNTYxOTU1MDg2ODgwQ0UzMTk1QjYyRkRFQw"
url = "https://dev-87evx9ru.auth0.com/.well-known/jwks.json"

jwks_client = PyJWKClient(url)
signing_key = jwks_client.get_signing_key_from_jwt(token)

data = jwt.decode(
    token,
    signing_key.key,
    algorithms=["RS256"],
    audience="https://expenses-api",
    options={"verify_exp": False},
)
print(data)
```

--------------------------------

### Decode JWT with RS256 and audience, disabling expiration verification

Source: https://github.com/jpadilla/pyjwt/blob/master/CHANGELOG.rst

Decodes a JWT using an RS256 signing key, specifies the expected audience, and disables expiration verification via the 'verify_exp' option. The decoded data is printed.

```python
data = jwt.decode(
    token,
    signing_key.key,
    algorithms=["RS256"],
    audience="https://expenses-api",
    options={"verify_exp": False},
)
print(data)
```

--------------------------------

### Options TypedDict for jwt.decode

Source: https://github.com/jpadilla/pyjwt/blob/master/jwt/types.py

The full Options TypedDict (total=False) that defines all decode options for jwt.decode()/decode_complete(), including verify_signature, verify_exp, verify_aud, verify_sub, verify_jti, and strict_aud (which requires the aud claim to match audience exactly). Note the TypedDict lives in jwt/types.py, not api_jwt.py.

```python
class Options(TypedDict, total=False):
    """Options for :py:func:`jwt.decode()` and :py:func:`jwt.decode_complete()` (TypedDict).

    .. warning::

        Some claims, such as ``exp``, ``iat``, ``jti``, ``nbf``, and ``sub``,
        will only be verified if present. Please refer to the documentation below
        for which ones, and make sure to include them in the ``require`` param
        if you want to make sure that they are always present (and therefore always verified
        if ``verify_{claim} = True`` for that claim).
    """

    verify_signature: bool
    """Default: ``True``. Verify the JWT cryptographic signature."""
    require: list[str]
    """Default: ``[]``. List of claims that must be present.
          Example: ``require=["exp", "iat", "nbf"]``.
          **Only verifies that the claims exists**. Does not verify that the claims are valid."""
    strict_aud: bool
    """Default: ``False``. (requires ``verify_aud=True``) Check that the ``aud`` claim is a single value (not a list), and matches ``audience`` exactly."""
    verify_aud: bool
    """Default: ``verify_signature``. Check that ``aud`` (audience) claim matches ``audience``."""
    verify_exp: bool
    """Default: ``verify_signature``. Check that ``exp`` (expiration) claim value is in the future (if present in payload). """
    verify_iat: bool
    """Default: ``verify_signature``. Check that ``iat`` (issued at) claim value is an integer (if present in payload). """
    verify_iss: bool
    """Default: ``verify_signature``. Check that ``iss`` (issuer) claim matches ``issuer``. """
    verify_jti: bool
    """Default: ``verify_signature``. Check that ``jti`` (JWT ID) claim is a string (if present in payload). """
    verify_nbf: bool
    """Default: ``verify_signature``. Check that ``nbf`` (not before) claim value is in the past (if present in payload). """
    verify_sub: bool
    """Default: ``verify_signature``. Check that ``sub`` (subject) claim is a string and matches ``subject`` (if present in payload). """
    enforce_minimum_key_length: bool
    """Default: ``False``. Raise :py:class:`jwt.exceptions.InvalidKeyError` instead of warning when keys are below minimum recommended length."""
```

--------------------------------

### Registered Claim Names > Issuer Claim (iss)

Source: https://github.com/jpadilla/pyjwt/blob/master/docs/usage.rst

### Issuer Claim (iss)

> The "iss" (issuer) claim identifies the principal that issued the
> JWT.  The processing of this claim is generally application specific.
> The "iss" value is a case-sensitive string containing a StringOrURI
> value.  Use of this claim is OPTIONAL.
```pycon
>>> payload = {"some": "payload", "iss": "urn:foo"}
>>> token = jwt.encode(payload, "secret")
>>> try:
...     jwt.decode(token, "secret", issuer="urn:invalid", algorithms=["HS256"])
... except jwt.InvalidIssuerError:
...     print("invalid issuer")
...
invalid issuer
```

If the issuer claim is incorrect, jwt.InvalidIssuerError will be raised.

--------------------------------

### Audience Claim (aud)

Source: https://github.com/jpadilla/pyjwt/blob/master/docs/usage.rst

### Audience Claim (aud)

> The “aud” (audience) claim identifies the recipients that the JWT is
> intended for.  Each principal intended to process the JWT MUST
> identify itself with a value in the audience claim.  If the principal
> processing the claim does not identify itself with a value in the
> “aud” claim when this claim is present, then the JWT MUST be
> rejected.

In the general case, the “aud” value is an array of case-
sensitive strings, each containing a StringOrURI value.

In the special case when the JWT has one audience, the “aud” value MAY be
a single case-sensitive string containing a StringOrURI value.

If multiple audiences are accepted, the `audience` parameter for
`jwt.decode` can also be an iterable

The interpretation of audience values is generally application specific.
Use of this claim is OPTIONAL.

If the audience claim is incorrect, jwt.InvalidAudienceError will be raised.
