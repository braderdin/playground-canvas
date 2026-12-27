# bcrypt — hashpw gensalt checkpw password verification

- Category: Social_Auth_ATProto_JWT
- Library ID: /pyca/bcrypt
- Source: Context7 MCP

### Hash and verify password with bcrypt

Source: https://github.com/pyca/bcrypt/blob/main/README.rst

Hash a password with a randomly-generated salt and later check if a password matches the hashed value. Uses bcrypt.hashpw and bcrypt.checkpw.

```pycon
>>> import bcrypt
>>> password = b"super secret password"
>>> # Hash a password for the first time, with a randomly-generated salt
>>> hashed = bcrypt.hashpw(password, bcrypt.gensalt())
>>> # Check that an unhashed password matches one that has previously been
>>> # hashed
>>> if bcrypt.checkpw(password, hashed):
...     print("It Matches!")
... else:
...     print("It Does not Match :(")
```

--------------------------------

### bcrypt.hashpw usage example

Source: https://github.com/pyca/bcrypt

Shows how to hash a password with bcrypt.hashpw and bcrypt.gensalt, and how to verify a password against a stored hash. The verification works because hashpw returns the input hash when the password matches.

```python
import bcrypt

password = b"super secret password"
hashed = bcrypt.hashpw(password, bcrypt.gensalt())
# b"$2b$12$..." (60 characters)

# Verify against an existing hash
stored = b"$2b$12$cVWp4XaNU8a4v1uMRum2SO026BWLIoQMD/TXg5uZV.0P.uO8m3YEm"
assert bcrypt.hashpw(password, stored) == stored
```

--------------------------------

### bcrypt.checkpw

Source: https://github.com/pyca/bcrypt

Verifies that an unhashed password matches a previously computed bcrypt hash. It runs hashpw(password, hashed_password) and compares the result with hashed_password using a constant-time comparison, returning True on a match and False otherwise. An invalid hashed_password raises ValueError instead of returning False.

```APIDOC
## bcrypt.checkpw

### Description
Verifies that an unhashed password matches a previously computed bcrypt hash. It runs `hashpw(password, hashed_password)` and compares the result against `hashed_password` with a constant-time comparison, returning `True` on a match and `False` otherwise. An invalid `hashed_password` (malformed as a salt) raises `ValueError` rather than returning `False`.

### Signature
```python
def checkpw(password: bytes, hashed_password: bytes) -> bool: ...
```

### Parameters
| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| `password` | `bytes` | yes | — | The unhashed password candidate. Subject to the same 72-byte limit as `hashpw` (`ValueError` if longer). |
| `hashed_password` | `bytes` | yes | — | The stored bcrypt hash to compare against. Must be a well-formed encoded salt/hash, otherwise `ValueError("Invalid salt")` is raised. |

### Returns
`bool` — `True` if `password` hashes to `hashed_password`, `False` otherwise. Also returns `False` for any hash that differs in length or content (extra trailing bytes included).

### Throws
| Error | Condition |
|-------|-----------|
| `ValueError` | `hashed_password` is malformed (same conditions as the `salt` argument of `hashpw`), or `len(password) > 72`. |
| `TypeError` | Either argument is not `bytes`. |

### Request Example
```python
import bcrypt

password = b"super secret password"
hashed = bcrypt.hashpw(password, bcrypt.gensalt())

if bcrypt.checkpw(password, hashed):
    print("It Matches!")
else:
    print("It Does not Match :(")

assert bcrypt.checkpw(b"super secret password", hashed) is True
assert bcrypt.checkpw(b"wrong password", hashed) is False
```

```python
import bcrypt

# A corrupted/truncated hash must not silently fail — it raises
try:
    bcrypt.checkpw(b"password", b"$2b$12$incorrect")
except ValueError as exc:
    print(exc)  # Invalid salt

# Trailing garbage is a mismatch, not an error
hashed = bcrypt.hashpw(b"abc", bcrypt.gensalt(4))
assert bcrypt.checkpw(b"abc", hashed + b"extra") is False
```
```

--------------------------------

### bcrypt.checkpw(password, hashed_password)

Source: https://github.com/pyca/bcrypt

Performs constant-time verification that a password matches a stored bcrypt hash. Returns a boolean indicating match status.

```APIDOC
## bcrypt.checkpw(password, hashed_password)

### Description
Constant-time verification that a password matches a stored bcrypt hash; returns `bool`.

### Parameters
- **password** (bytes) - Required - The password to check.
- **hashed_password** (bytes) - Required - The stored bcrypt hash.

### Returns
- **bool** - `True` if the password matches, `False` otherwise.

### Request Example
```python
import bcrypt
password = b"super secret password"
hashed = bcrypt.hashpw(password, bcrypt.gensalt())
if bcrypt.checkpw(password, hashed):
    print("It Matches!")
else:
    print("It Does not Match :(")
```
```

--------------------------------

### bcrypt.hashpw

Source: https://github.com/pyca/bcrypt

Hashes a password with a salt and returns the full bcrypt hash string. It can be used to create a new hash or to verify a password against a stored hash.

```APIDOC
## bcrypt.hashpw

### Description
Hashes `password` with `salt` and returns the full bcrypt hash string. `hashpw` is used both to create a new hash (with a salt from `bcrypt.gensalt()` or any full 60-character hash string) and to verify a password against a previously stored hash.

### Signature
```python
def hashpw(password: bytes, salt: bytes) -> bytes: ...
```

### Parameters
| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| `password` | `bytes` | yes | — | The password to hash. Must be at most 72 bytes long, otherwise `ValueError` is raised. |
| `salt` | `bytes` | yes | — | A full encoded salt string `[prefix, cost, hash]`, i.e. `b"$2b$12$..."`. Must contain exactly three `$`-separated components, a valid version, a numeric cost, and a remainder of at least 22 characters whose first 22 characters are valid BCRYPT-base64. |

### Returns
`bytes` — the 60-character bcrypt hash string (`$<version>$<2-digit cost>$<53 chars>`), formatted with the same version prefix as the input salt. When `salt` already contains a full hash, the result is that exact hash if and only if the password matches.

### Throws
| Error | Condition |
|-------|-----------|
| `ValueError` | `len(password) > 72`. |
| `ValueError` | Malformed `salt` (see the `salt` parameter row). |
| `TypeError` | Either argument is not `bytes` (e.g. a `str`). |

### Request Example
```python
import bcrypt

password = b"super secret password"
hashed = bcrypt.hashpw(password, bcrypt.gensalt())
# b"$2b$12$..." (60 characters)

# Verify against an existing hash
stored = b"$2b$12$cVWp4XaNU8a4v1uMRum2SO026BWLIoQMD/TXg5uZV.0P.uO8m3YEm"
assert bcrypt.hashpw(password, stored) == stored
```

```python
import base64
import hashlib
import bcrypt

# Common workaround for passwords longer than 72 bytes: pre-hash
long_password = b"an incredibly long password" * 10
hashed = bcrypt.hashpw(
    base64.b64encode(hashlib.sha256(long_password).digest()),
    bcrypt.gensalt(),
)

try:
    bcrypt.hashpw(b"x" * 73, bcrypt.gensalt(4))
except ValueError as exc:
    print(exc)  # password cannot be longer than 72 bytes, ...
```
```
