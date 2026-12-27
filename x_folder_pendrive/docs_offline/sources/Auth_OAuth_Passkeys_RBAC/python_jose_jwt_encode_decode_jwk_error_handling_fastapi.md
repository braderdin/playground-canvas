# python-jose — jwt encode decode jwk error handling fastapi

- Category: Auth_OAuth_Passkeys_RBAC
- Library ID: /mpdavis/python-jose
- Source: Context7 MCP

### jose.jwt.encode

Source: https://github.com/mpdavis/python-jose/blob/master/docs/jwt/api.rst

Encodes a claims set and returns a JWT string. The function signs the claims with the provided key and algorithm, optionally adding an 'at_hash' claim if an access token is provided.

```APIDOC
## jose.jwt.encode(claims, key, algorithm='HS256', headers=None, access_token=None)

### Description
Encodes a claims set and returns a JWT string. JWTs are JWS signed objects with a few reserved claims.

### Parameters
- **claims** (dict) - Required - A claims set to sign.
- **key** (str or dict) - Required - The key to use for signing the claim set. Can be an individual JWK or JWK set.
- **algorithm** (str, optional) - Optional - The algorithm to use for signing the claims. Defaults to HS256.
- **headers** (dict, optional) - Optional - A set of headers that will be added to the default headers. Any additional headers will override the default headers.
- **access_token** (str, optional) - Optional - If present, the 'at_hash' claim will be calculated and added to the claims present in the 'claims' parameter.

### Returns
- **str** - The string representation of the header, claims, and signature.

### Raises
- **JWTError** - If there is an error encoding the claims.

### Example
```pycon
>>> jwt.encode({'a': 'b'}, 'secret', algorithm='HS256')
'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJhIjoiYiJ9.jiMyrsmD8AoHWeQgmxZ5yq8z0lXS67_QGs52AzC8Ru8'
```
```

--------------------------------

### jose.jwt.decode

Source: https://github.com/mpdavis/python-jose/blob/master/docs/jwt/api.rst

Verifies a JWT string's signature and validates reserved claims. Returns the claims set as a dictionary if the signature is valid and all requested data validation passes.

```APIDOC
## jose.jwt.decode(token, key, algorithms=None, options=None, audience=None, issuer=None, subject=None, access_token=None)

### Description
Verifies a JWT string's signature and validates reserved claims.

### Parameters
- **token** (str) - Required - A signed JWS to be verified.
- **key** (str or iterable) - Required - A key to attempt to verify the payload with. Can be a simple string, a tuple/list of keys, a JSON string, a dict with 'keys' key, or a JWK set as defined by RFC 7517.
- **algorithms** (str or list) - Optional - Valid algorithms that should be used to verify the JWS.
- **audience** (str) - Optional - The intended audience of the token. If the "aud" claim is included, the audience must be provided and must equal the claim.
- **issuer** (str or iterable) - Optional - Acceptable value(s) for the issuer of the token. If the "iss" claim is included, the issuer must be given and the claim must be among the acceptable values.
- **subject** (str) - Optional - The subject of the token. If the "sub" claim is included, the subject must be provided and must equal the claim.
- **access_token** (str) - Optional - An access token string. If the "at_hash" claim is included, the access_token must be provided and must match the claim.
- **options** (dict) - Optional - A dictionary of options for skipping validation steps. Defaults include verify_signature, verify_aud, verify_iat, verify_exp, verify_nbf, verify_iss, verify_sub, verify_jti, verify_at_hash, require_aud, require_iat, require_exp, require_nbf, require_iss, require_sub, require_jti, require_at_hash, and leeway.

### Returns
- **dict** - The dict representation of the claims set, assuming the signature is valid and all requested data validation passes.

### Raises
- **JWTError** - If the signature is invalid in any way.
- **ExpiredSignatureError** - If the signature has expired.
- **JWTClaimsError** - If any claim is invalid in any way.

### Example
```pycon
>>> payload = 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJhIjoiYiJ9.jiMyrsmD8AoHWeQgmxZ5yq8z0lXS67_QGs52AzC8Ru8'
>>> jwt.decode(payload, 'secret', algorithms='HS256')
```
```

--------------------------------

### Encode and Decode JWT

Source: https://github.com/mpdavis/python-jose/blob/master/README.rst

Example showing how to encode a dictionary into a JWT and subsequently decode it back using the HS256 algorithm.

```python
>>> from jose import jwt
>>> token = jwt.encode({'key': 'value'}, 'secret', algorithm='HS256')
u'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJrZXkiOiJ2YWx1ZSJ9.FG-8UppwHaFp1LgRYQQeS6EDQF7_6-bMFegNucHjmWg'

>>> jwt.decode(token, 'secret', algorithms=['HS256'])
{u'key': u'value'}
```

--------------------------------

### Decoding a JWT with jose.jwt.decode

Source: https://github.com/mpdavis/python-jose/blob/master/docs/jwt/api.rst

Example of verifying a JWT string signature using a secret key and specified algorithm.

```pycon
>>> payload = 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJhIjoiYiJ9.jiMyrsmD8AoHWeQgmxZ5yq8z0lXS67_QGs52AzC8Ru8'
>>> jwt.decode(payload, 'secret', algorithms='HS256')
```

--------------------------------

### python-jose > Usage

Source: https://github.com/mpdavis/python-jose/blob/master/README.rst

Usage
-----

.. code-block:: python

    >>> from jose import jwt
    >>> token = jwt.encode({'key': 'value'}, 'secret', algorithm='HS256')
    u'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJrZXkiOiJ2YWx1ZSJ9.FG-8UppwHaFp1LgRYQQeS6EDQF7_6-bMFegNucHjmWg'

    >>> jwt.decode(token, 'secret', algorithms=['HS256'])
    {u'key': u'value'}
