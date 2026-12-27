# cryptography — pbkdf2 scrypt key derivation x509 certificate

- Category: Network_WebSockets_Security
- Library ID: /pyca/cryptography
- Source: Context7 MCP

### PBKDF2HMAC(algorithm, length, salt, iterations)

Source: https://github.com/pyca/cryptography/blob/main/docs/hazmat/primitives/key-derivation-functions.rst

PBKDF2 (Password Based Key Derivation Function 2) is typically used for deriving a cryptographic key from a password. It may also be used for key storage, but an alternate key storage KDF such as Scrypt is generally considered a better solution. This class conforms to the KeyDerivationFunction interface.

```APIDOC
## PBKDF2HMAC(algorithm, length, salt, iterations)

### Description
PBKDF2 (Password Based Key Derivation Function 2) is typically used for deriving a cryptographic key from a password. It may also be used for key storage, but an alternate key storage KDF such as Scrypt is generally considered a better solution. This class conforms to the KeyDerivationFunction interface.

### Parameters
- **algorithm** - Required - An instance of `HashAlgorithm`.
- **length** (int) - Required - The desired length of the derived key in bytes. Maximum is (2^32 - 1) * `algorithm.digest_size`.
- **salt** (bytes) - Required - A salt. Secure values are 128-bits (16 bytes) or longer and randomly generated.
- **iterations** (int) - Required - The number of iterations to perform of the hash function. This can be used to control the length of time the operation takes. Higher numbers help mitigate brute force attacks against derived keys.

### Raises
- **TypeError** - Raised if `salt` is not `bytes`.

### Request Example
```pycon
>>> import os
>>> from cryptography.hazmat.primitives import hashes
>>> from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
>>> # Salts should be randomly generated
>>> salt = os.urandom(16)
>>> # derive
>>> kdf = PBKDF2HMAC(
...     algorithm=hashes.SHA256(),
...     length=32,
...     salt=salt,
...     iterations=1_200_000,
... )
>>> key = kdf.derive(b"my great password")
>>> # verify
>>> kdf = PBKDF2HMAC(
...     algorithm=hashes.SHA256(),
...     length=32,
...     salt=salt,
...     iterations=1_200_000,
... )
>>> kdf.verify(b"my great password", key)
```
```

--------------------------------

### Scrypt KDF derive and verify example

Source: https://github.com/pyca/cryptography/blob/main/docs/hazmat/primitives/key-derivation-functions.rst

Shows how to derive a key and verify a password using Scrypt with a random salt. The example uses n=2**14, r=8, p=1, and length=32. Note that n must be a power of 2 and greater than 1; r and p must be at least 1.

```pycon
>>> import os
>>> from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
>>> salt = os.urandom(16)
>>> # derive
>>> kdf = Scrypt(
...     salt=salt,
...     length=32,
...     n=2**14,
...     r=8,
...     p=1,
... )
>>> key = kdf.derive(b"my great password")
>>> # verify
>>> kdf = Scrypt(
...     salt=salt,
...     length=32,
...     n=2**14,
...     r=8,
...     p=1,
... )
>>> kdf.verify(b"my great password", key)
```

--------------------------------

### Scrypt

Source: https://github.com/pyca/cryptography/blob/main/docs/hazmat/primitives/key-derivation-functions.rst

Scrypt is a KDF designed for password storage by Colin Percival to be resistant against hardware-assisted attackers by having a tunable memory cost. It is described in RFC 7914. This class conforms to the KeyDerivationFunction interface.

```APIDOC
## Scrypt

### Description
Scrypt is a KDF designed for password storage by Colin Percival to be resistant against hardware-assisted attackers by having a tunable memory cost. It is described in RFC 7914. This class conforms to the KeyDerivationFunction interface.

### Parameters
- **salt** (bytes) - Required - A salt.
- **length** (int) - Required - The desired length of the derived key in bytes.
- **n** (int) - Required - CPU/Memory cost parameter. It must be larger than 1 and be a power of 2.
- **r** (int) - Required - Block size parameter.
- **p** (int) - Required - Parallelization parameter.

### Raises
- **cryptography.exceptions.UnsupportedAlgorithm** - If Scrypt is not supported by the OpenSSL version cryptography is using.
- **TypeError** - This exception is raised if salt is not bytes.
- **ValueError** - This exception is raised if n is less than 2, if n is not a power of 2, if r is less than 1 or if p is less than 1.

### Request Example
```pycon
>>> import os
>>> from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
>>> salt = os.urandom(16)
>>> # derive
>>> kdf = Scrypt(
...     salt=salt,
...     length=32,
...     n=2**14,
...     r=8,
...     p=1,
... )
>>> key = kdf.derive(b"my great password")
>>> # verify
>>> kdf = Scrypt(
...     salt=salt,
...     length=32,
...     n=2**14,
...     r=8,
...     p=1,
... )
>>> kdf.verify(b"my great password", key)
```
```

--------------------------------

### Scrypt

Source: https://github.com/pyca/cryptography/blob/main/docs/hazmat/primitives/key-derivation-functions.rst

#### Versionadded
Added in version 1.6.

Scrypt is a KDF designed for password storage by Colin Percival to be
resistant against hardware-assisted attackers by having a tunable memory
cost. It is described in [**RFC 7914**](https://datatracker.ietf.org/doc/html/rfc7914.html).

This class conforms to the
[`KeyDerivationFunction`](#cryptography.hazmat.primitives.kdf.KeyDerivationFunction)
interface.

--------------------------------

### PBKDF2HMAC derive and verify

Source: https://github.com/pyca/cryptography/blob/main/docs/hazmat/primitives/key-derivation-functions.rst

Derives a key from a password using PBKDF2 with SHA256 and verifies it. Salt should be randomly generated; iterations control cost. Raises TypeError if salt is not bytes.

```pycon
>>> import os
>>> from cryptography.hazmat.primitives import hashes
>>> from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
>>> # Salts should be randomly generated
>>> salt = os.urandom(16)
>>> # derive
>>> kdf = PBKDF2HMAC(
...     algorithm=hashes.SHA256(),
...     length=32,
...     salt=salt,
...     iterations=1_200_000,
... )
>>> key = kdf.derive(b"my great password")
>>> # verify
>>> kdf = PBKDF2HMAC(
...     algorithm=hashes.SHA256(),
...     length=32,
...     salt=salt,
...     iterations=1_200_000,
... )
>>> kdf.verify(b"my great password", key)
```
