# cryptography — fernet symmetric encryption hmac sha256

- Category: Network_WebSockets_Security
- Library ID: /pyca/cryptography
- Source: Context7 MCP

### Implementation

Source: https://github.com/pyca/cryptography/blob/main/docs/fernet.rst

Fernet is built on top of a number of standard cryptographic primitives.
Specifically it uses:

* [`AES`](hazmat/primitives/symmetric-encryption.md#cryptography.hazmat.primitives.ciphers.algorithms.AES) in
  [`CBC`](hazmat/primitives/symmetric-encryption.md#cryptography.hazmat.primitives.ciphers.modes.CBC) mode with a
  128-bit key for encryption; using
  [`PKCS7`](hazmat/primitives/padding.md#cryptography.hazmat.primitives.padding.PKCS7) padding.
* [`HMAC`](hazmat/primitives/mac/hmac.md#cryptography.hazmat.primitives.hmac.HMAC) using
  [`SHA256`](hazmat/primitives/cryptographic-hashes.md#cryptography.hazmat.primitives.hashes.SHA256) for authentication.
* Initialization vectors are generated using a CSPRNG.

For complete details consult the [specification](https://github.com/fernet/spec/blob/master/Spec.md).

--------------------------------

### Symmetric encryption

Source: https://github.com/pyca/cryptography/blob/main/docs/hazmat/primitives/symmetric-encryption.rst

Symmetric encryption is a way to [encrypt](https://ssd.eff.org/en/module/what-should-i-know-about-encryption) or hide the contents of material
where the sender and receiver both use the same secret key. Note that symmetric
encryption is **not** sufficient for most applications because it only
provides secrecy but not authenticity. That means an attacker can’t see the
message but an attacker can create bogus messages and force the application to
decrypt them. In many contexts, a lack of authentication on encrypted messages
can result in a loss of secrecy as well.

For this reason in nearly all contexts it is necessary to combine encryption
with a message authentication code, such as
[HMAC](mac/hmac.md), in an “encrypt-then-MAC”
formulation as [described by Colin Percival](https://www.daemonology.net/blog/2009-06-11-cryptographic-right-answers.html). `cryptography` includes a
recipe named [Fernet (symmetric encryption)](../../fernet.md) that does this for you. **To minimize the risk of
security issues you should evaluate Fernet to see if it fits your needs before
implementing anything using this module.** If [Fernet (symmetric encryption)](../../fernet.md) is not
appropriate for your use-case then you may still benefit from
[Authenticated encryption](aead.md) which combines encryption and authentication
securely.

--------------------------------

### Encrypt and decrypt with Fernet symmetric encryption

Source: https://github.com/pyca/cryptography/blob/main/docs/index.rst

High-level symmetric encryption recipe using the Fernet module. Generates a key, encrypts a message, and decrypts it. The key should be stored safely.

```pycon
>>> from cryptography.fernet import Fernet
>>> # Put this somewhere safe!
>>> key = Fernet.generate_key()
>>> f = Fernet(key)
>>> token = f.encrypt(b"A really secret message. Not for prying eyes.")
>>> token
b'...'
>>> f.decrypt(token)
b'A really secret message. Not for prying eyes.'
```

--------------------------------

### Fernet encryption and decryption example

Source: https://github.com/pyca/cryptography/blob/main/docs/fernet.rst

Shows basic usage of the Fernet class: generate a key, encrypt a message, and decrypt the token. The key must be kept secret; anyone with it can create and read messages.

```pycon
>>> from cryptography.fernet import Fernet
>>> key = Fernet.generate_key()
>>> f = Fernet(key)
>>> token = f.encrypt(b"my deep dark secret")
>>> token
b'...'
>>> f.decrypt(token)
b'my deep dark secret'
```

--------------------------------

### Create and finalize HMAC with SHA256

Source: https://github.com/pyca/cryptography/blob/main/docs/hazmat/primitives/mac/hmac.rst

Initializes an HMAC with a key and SHA256, updates with a message, and finalizes to obtain the signature. The key should be randomly generated and kept secret.

```pycon
>>> from cryptography.hazmat.primitives import hashes, hmac
>>> key = b'test key. Beware! A real key should use os.urandom or TRNG to generate'
>>> h = hmac.HMAC(key, hashes.SHA256())
>>> h.update(b"message to hash")
>>> signature = h.finalize()
>>> signature
b'k\xd9\xb29\xefS\xf8\xcf\xec\xed\xbf\x95\xe6\x97X\x18\x9e%\x11DU1\x9fq}\x9a\x9c\xe0)y`='
```
