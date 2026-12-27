# pyjwt — rs256 es256 jwks client verify audience issuer leeway

- Category: Auth_OAuth_Passkeys_RBAC
- Library ID: /jpadilla/pyjwt
- Source: Context7 MCP

### Decode with leeway for exp claim

Source: https://github.com/jpadilla/pyjwt/blob/master/docs/usage.rst

Shows how to use the leeway parameter to accept an expired token within a small margin. The example creates a token that expires in 1 second, waits 2 seconds, then decodes with leeway=5 seconds.

```pycon
>>> import time, datetime
>>> from datetime import timezone
>>> payload = {
...     "exp": datetime.datetime.now(tz=timezone.utc) + datetime.timedelta(seconds=1)
... }
>>> token = jwt.encode(payload, "secret")
>>> time.sleep(2)
>>> # JWT payload is now expired
>>> # But with some leeway, it will still validate
>>> decoded = jwt.decode(token, "secret", leeway=5, algorithms=["HS256"])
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

### Verify iss claim and catch jwt.InvalidIssuerError

Source: https://github.com/jpadilla/pyjwt/blob/master/docs/usage.rst

Shows how to verify the iss claim by passing the expected issuer to jwt.decode(). If the issuer does not match, jwt.InvalidIssuerError is raised.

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

--------------------------------

### Decode with leeway as timedelta

Source: https://github.com/jpadilla/pyjwt/blob/master/docs/usage.rst

Equivalent to the previous example but specifies the leeway as a datetime.timedelta instance instead of a number of seconds.

```pycon
>>> decoded = jwt.decode(
...     token, "secret", leeway=datetime.timedelta(seconds=5), algorithms=["HS256"]
... )
```
