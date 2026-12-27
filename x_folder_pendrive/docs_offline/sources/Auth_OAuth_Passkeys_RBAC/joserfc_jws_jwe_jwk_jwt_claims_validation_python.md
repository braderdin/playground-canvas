# joserfc — jws jwe jwk jwt claims validation python

- Category: Auth_OAuth_Passkeys_RBAC
- Library ID: /authlib/joserfc
- Source: Context7 MCP

### Validate JWT Claims with JWTClaimsRegistry

Source: https://github.com/authlib/joserfc/blob/main/docs/recipes/cheatsheet.md

Enforces claim rules such as essential, value, and values. The registry validates the claims and raises ClaimError on failure. Custom claims like 'role' can be checked.

```python
from joserfc.jwt import JWTClaimsRegistry
from joserfc.errors import ClaimError

# Define requirements
registry = JWTClaimsRegistry(
    iss={"essential": True, "value": "https://myapp.com"},
    aud={"essential": True, "values": ["my-api", "other-api"]},
    role={"value": "admin"},  # Custom claim check
)

token_obj = jwt.decode(token, key)

try:
    registry.validate(token_obj.claims)
    print("Claims valid")
except ClaimError as e:
    print(f"Validation failed: {e}")
```

--------------------------------

### Validate claims with JWTClaimsRegistry

Source: https://github.com/authlib/joserfc/blob/main/docs/guide/jwt.rst

Defines a JWTClaimsRegistry with an essential claim request for 'iss' and validates decoded claims. Catches ClaimError and prints the claim, error, and description.

```python
from joserfc.errors import ClaimError
from joserfc.jwt import JWTClaimsRegistry

claims_requests = JWTClaimsRegistry(
    iss={"essential": True, "value": "https://authlib.org"},
)

# usually you will use the claims registry after ``.decode``
try:
    claims_requests.validate(token.claims)
except ClaimError as error:
    print(error.claim, error.error, error.description)
```

--------------------------------

### JWT encode and decode with joserfc

Source: https://github.com/authlib/joserfc/blob/main/README.rst

Quick example showing how to encode and decode a JWT using a symmetric key. The key is imported with jwk.import_key, then jwt.encode creates a token, and jwt.decode verifies it. The example also shows validating claims with JWTClaimsRegistry.

```python
>>> from joserfc import jwt, jwk
>>> key = jwk.import_key("your-secret-key", "oct")
>>> encoded_jwt = jwt.encode({"alg": "HS256"}, {"k": "value"}, key)
>>> encoded_jwt
'eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJrIjoidmFsdWUifQ._M8ViO_GK6TnZ9G9eqdlS7IpNWzhoGwaYYDQ3hEwwmA'
>>> token = jwt.decode(encoded_jwt, key)
>>> token.header
{'alg': 'HS256', 'typ': 'JWT'}
>>> token.claims
{'key': 'value'}
>>> claims_requests = jwt.JWTClaimsRegistry()
>>> claims_requests.validate(token.claims)
```

--------------------------------

### Require claims: PyJWT vs joserfc

Source: https://github.com/authlib/joserfc/blob/main/docs/migrations/pyjwt.rst

Shows how to require specific claims (exp, iss, sub) in PyJWT using the 'require' option, and the equivalent joserfc approach using JWTClaimsRegistry with essential flags. The joserfc registry accepts each claim as an Individual Claims Requests JSON object.

```python
import jwt
jwt.decode(encoded_jwt, options={"require": ["exp", "iss", "sub"]})
```

```python
from joserfc import jwt

claims_requests = jwt.JWTClaimsRegistry(
    exp={"essential": True},
    iss={"essential": True},
    sub={"essential": True},
)
token = jwt.decode(encoded_jwt, key)
claims_requests.validate(token.claims)
```

--------------------------------

### JWT (JSON Web Token) > Validate Claims

Source: https://github.com/authlib/joserfc/blob/main/docs/recipes/cheatsheet.md

### Validate Claims

Use `JWTClaimsRegistry` to enforce claim rules (essential, values, format).

```python
from joserfc.jwt import JWTClaimsRegistry
from joserfc.errors import ClaimError

# Define requirements
registry = JWTClaimsRegistry(
    iss={"essential": True, "value": "https://myapp.com"},
    aud={"essential": True, "values": ["my-api", "other-api"]},
    role={"value": "admin"},  # Custom claim check
)

token_obj = jwt.decode(token, key)

try:
    registry.validate(token_obj.claims)
    print("Claims valid")
except ClaimError as e:
    print(f"Validation failed: {e}")
```
