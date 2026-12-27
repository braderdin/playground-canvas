# cryptography — rsa ed25519 signing

- Category: Network_WebSockets_Security
- Library ID: /pyca/cryptography
- Source: Context7 MCP

### Ed25519PrivateKey.sign

Source: https://github.com/pyca/cryptography/blob/main/docs/hazmat/primitives/asymmetric/ed25519.rst

Signs the given data and returns the 64-byte signature.

```APIDOC
## Ed25519PrivateKey.sign

### Description
Signs the given data and returns the signature.

### Method
sign(data)

### Parameters
- **data** (bytes-like) - Required - The data to sign.

### Returns
bytes - The 64 byte signature.

### Example
```pycon
>>> from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
>>> private_key = Ed25519PrivateKey.generate()
>>> signature = private_key.sign(b"my authenticated message")
```
```

--------------------------------

### Ed25519 signing > Key interfaces > cryptography.hazmat.primitives.asymmetric.ed25519.Ed25519PrivateKey

Source: https://github.com/pyca/cryptography/blob/main/docs/hazmat/primitives/asymmetric/ed25519.rst

#### sign(data)

* **Parameters:**
  **data** ([bytes-like](../../../glossary.md#term-bytes-like)) – The data to sign.
* **Returns bytes:**
  The 64 byte signature.

--------------------------------

### Sign and verify with Ed25519PrivateKey

Source: https://github.com/pyca/cryptography/blob/main/docs/hazmat/primitives/asymmetric/ed25519.rst

Generates an Ed25519 private key, signs a message, and verifies the signature with the public key. Verification raises InvalidSignature if the signature is invalid.

```pycon
>>> from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
>>> private_key = Ed25519PrivateKey.generate()
>>> signature = private_key.sign(b"my authenticated message")
>>> public_key = private_key.public_key()
>>> # Raises InvalidSignature if verification fails
>>> public_key.verify(signature, b"my authenticated message")
```

--------------------------------

### private_key.sign()

Source: https://github.com/pyca/cryptography/blob/main/docs/hazmat/primitives/asymmetric/rsa.rst

Signs a message using RSA with a specified padding and hash function. The private key must be an RSA private key. Valid paddings are PSS and PKCS1v15, with PSS recommended for new protocols.

```APIDOC
## private_key.sign()

### Description
Signs a message using RSA with a specified padding and hash function. The private key must be an RSA private key. Valid paddings are PSS and PKCS1v15, with PSS recommended for new protocols.

### Method
sign

### Parameters
- **data** (bytes) - Required - The message to sign.
- **padding** (padding.PSS or padding.PKCS1v15) - Required - The padding scheme to use.
- **algorithm** (hashes.HashAlgorithm or utils.Prehashed) - Required - The hash algorithm to use.

### Response
Returns the signature as bytes.

### Request Example
```pycon
>>> from cryptography.hazmat.primitives import hashes
>>> from cryptography.hazmat.primitives.asymmetric import padding
>>> message = b"A message I want to sign"
>>> signature = private_key.sign(
...     message,
...     padding.PSS(
...         mgf=padding.MGF1(hashes.SHA256()),
...         salt_length=padding.PSS.MAX_LENGTH
...     ),
...     hashes.SHA256()
... )
```

### Request Example (Prehashed)
```pycon
>>> from cryptography.hazmat.primitives.asymmetric import utils
>>> chosen_hash = hashes.SHA256()
>>> hasher = hashes.Hash(chosen_hash)
>>> hasher.update(b"data & ")
>>> hasher.update(b"more data")
>>> digest = hasher.finalize()
>>> sig = private_key.sign(
...     digest,
...     padding.PSS(
...         mgf=padding.MGF1(hashes.SHA256()),
...         salt_length=padding.PSS.MAX_LENGTH
...     ),
...     utils.Prehashed(chosen_hash)
... )
```
```

--------------------------------

### Sign a message with RSA using PSS padding

Source: https://github.com/pyca/cryptography/blob/main/docs/hazmat/primitives/asymmetric/rsa.rst

Signs a message with a private key using RSA and PSS padding with SHA256. PSS is recommended for new protocols; PKCS1v15 is only for legacy support.

```pycon
>>> from cryptography.hazmat.primitives import hashes
>>> from cryptography.hazmat.primitives.asymmetric import padding
>>> message = b"A message I want to sign"
>>> signature = private_key.sign(
...     message,
...     padding.PSS(
...         mgf=padding.MGF1(hashes.SHA256()),
...         salt_length=padding.PSS.MAX_LENGTH
...     ),
...     hashes.SHA256()
... )
```
