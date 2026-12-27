# argon2-cffi — passwordhasher hash verify needs_rehash

- Category: Social_Auth_ATProto_JWT
- Library ID: /hynek/argon2-cffi
- Source: Context7 MCP

### Hash and verify a password with PasswordHasher

Source: https://github.com/hynek/argon2-cffi/blob/main/docs/index.md

Use the PasswordHasher class to hash a password, verify it, and check if rehashing is needed. The example shows the expected hash format and the VerifyMismatchError raised for an incorrect password.

```pycon
>>> from argon2 import PasswordHasher
>>> ph = PasswordHasher()
>>> hash = ph.hash("correct horse battery staple")
>>> hash
'$argon2id$v=19$m=65536,t=3,p=4$MIIRqgvgQbgj220jfp0MPA$YfwJSVjtjSU0zzV/P3S9nnQ/USre2wvJMjfCIjrTQbg'
>>> ph.verify(hash, "correct horse battery staple")
True
>>> ph.check_needs_rehash(hash)
False
>>> ph.verify(hash, "Tr0ub4dor&3")
Traceback (most recent call last):
  ...
argon2.exceptions.VerifyMismatchError: The password does not match the supplied hash
```

--------------------------------

### Hash and verify a password with argon2-cffi

Source: https://github.com/hynek/argon2-cffi/blob/main/docs/howto.md

Uses the PasswordHasher class to hash a password, verify it, and check if rehashing is needed. The example shows the expected hash format and the VerifyMismatchError raised for an incorrect password.

```python
>>> from argon2 import PasswordHasher
>>> ph = PasswordHasher()
>>> hash = ph.hash("correct horse battery staple")
>>> hash
'$argon2id$v=19$m=65536,t=3,p=4$MIIRqgvgQbgj220jfp0MPA$YfwJSVjtjSU0zzV/P3S9nnQ/USre2wvJMjfCIjrTQbg'
>>> ph.verify(hash, "correct horse battery staple")
True
>>> ph.check_needs_rehash(hash)
False
>>> ph.verify(hash, "Tr0ub4dor&3")
Traceback (most recent call last):
...
argon2.exceptions.VerifyMismatchError: The password does not match the supplied hash
```

--------------------------------

### Basic Argon2 password hashing and verification with argon2-cffi

Source: https://github.com/hynek/argon2-cffi/blob/main/README.md

Shows the core usage of argon2-cffi: create a PasswordHasher, hash a password, verify it, check if rehashing is needed, and observe a VerifyMismatchError for an incorrect password. The output includes the generated hash and the exception traceback.

```pycon
>>> from argon2 import PasswordHasher
>>> ph = PasswordHasher()
>>> hash = ph.hash("correct horse battery staple")
>>> hash  # doctest: +SKIP
'$argon2id$v=19$m=65536,t=3,p=4$MIIRqgvgQbgj220jfp0MPA$YfwJSVjtjSU0zzV/P3S9nnQ/USre2wvJMjfCIjrTQbg'
>>> ph.verify(hash, "correct horse battery staple")
True
>>> ph.check_needs_rehash(hash)
False
>>> ph.verify(hash, "Tr0ub4dor&3")
Traceback (most recent call last):
  ...
argon2.exceptions.VerifyMismatchError: The password does not match the supplied hash
```

--------------------------------

### Quick start

Source: https://github.com/hynek/argon2-cffi

## Quick start

```python
from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError

ph = PasswordHasher()

# Hash a password (a random salt is generated for each call).
hash = ph.hash("correct horse battery staple")
# e.g. '$argon2id$v=19$m=65536,t=3,p=4$MIIRqgvgQbgj220jfp0MPA$YfwJSVjtjSU0zzV/P3S9nnQ/USre2wvJMjfCIjrTQbg'

# Verify a password. Raises instead of returning False.
assert ph.verify(hash, "correct horse battery staple") is True

try:
    ph.verify(hash, "Tr0ub4dor&3")
except VerifyMismatchError:
    print("wrong password")

# Rehash whenever the library's or your own parameters change.
if ph.check_needs_rehash(hash):
    new_hash = ph.hash("correct horse battery staple")
```

--------------------------------

### How to Hash a Password

Source: https://github.com/hynek/argon2-cffi/blob/main/docs/howto.md

Unless you have any special requirements, all you need to know is:

```python
>>> from argon2 import PasswordHasher
>>> ph = PasswordHasher()
>>> hash = ph.hash("correct horse battery staple")
>>> hash
'$argon2id$v=19$m=65536,t=3,p=4$MIIRqgvgQbgj220jfp0MPA$YfwJSVjtjSU0zzV/P3S9nnQ/USre2wvJMjfCIjrTQbg'
>>> ph.verify(hash, "correct horse battery staple")
True
>>> ph.check_needs_rehash(hash)
False
>>> ph.verify(hash, "Tr0ub4dor&3")
Traceback (most recent call last):
...
argon2.exceptions.VerifyMismatchError: The password does not match the supplied hash
```
