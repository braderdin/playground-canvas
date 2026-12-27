# pynacl — SigningKey VerifyKey SecretBox Box Ed25519

- Category: Validation_Text_Crypto_Utils
- Library ID: /pyca/pynacl
- Source: Context7 MCP

### nacl.signing.VerifyKey

Source: https://github.com/pyca/pynacl/blob/main/docs/signing.rst

The public key counterpart to an Ed25519 SigningKey for producing digital signatures. The key is not modified when verifying signatures.

```APIDOC
## VerifyKey

### Description
The public key counterpart to an Ed25519 SigningKey for producing digital signatures. The key is not modified when verifying signatures. A single VerifyKey instance can be reused to verify any number of messages signed by the corresponding SigningKey.

### Constructor
- **key** (bytes) - Required - A serialized Ed25519 public key.
- **encoder** - Required - A class that is able to decode the key.

### Methods

#### verify(smessage, signature, encoder)
Verifies the signature of a signed message.

**Parameters:**
- **smessage** (bytes) - Required - The signed message to verify. This is either the original message or the concatenated signature and message.
- **signature** (bytes) - Optional - The signature of the message to verify against. If the value of smessage is the concatenated signature and message, this parameter can be None.
- **encoder** - Required - A class that is able to decode the secret message and signature.

**Returns:** The message if successfully verified.

**Raises:** nacl.exceptions.BadSignatureError - This is raised if the signature is invalid.
```

--------------------------------

### nacl.signing.SigningKey

Source: https://github.com/pyca/pynacl/blob/main/docs/signing.rst

Private key for producing digital signatures using the Ed25519 algorithm. Signing keys are produced from a 32-byte random seed value.

```APIDOC
## SigningKey

### Description
Private key for producing digital signatures using the Ed25519 algorithm. Signing keys are produced from a 32-byte (256-bit) random seed value. This value can be passed into the SigningKey as a bytes() whose length is 32. Neither the private nor the public key is modified when signing. A single SigningKey instance can be reused to sign as many messages as needed in any order.

### Constructor
- **seed** (bytes) - Required - Random 32-byte value (i.e. private key).
- **encoder** - Required - A class that is able to decode the seed.

### Attributes
- **verify_key** - An instance of VerifyKey (i.e. public key) that corresponds with the signing key.

### Methods

#### generate()
Generates a random SigningKey object.

**Returns:** An instance of SigningKey.

#### sign(message, encoder)
Sign a message using this key.

**Parameters:**
- **message** (bytes) - Required - The data to be signed.
- **encoder** - Required - A class that is able to decode the signed message.

**Returns:** An instance of SignedMessage.
```

--------------------------------

### Digital Signatures > Reference > *class* nacl.signing.VerifyKey(key, encoder)

Source: https://github.com/pyca/pynacl/blob/main/docs/signing.rst

The public key counterpart to an Ed25519 [`SigningKey`](#nacl.signing.SigningKey)
for producing digital signatures.

The key is not modified when verifying signatures. A single
[`VerifyKey`](#nacl.signing.VerifyKey) instance can be reused to verify any
number of messages signed by the corresponding
[`SigningKey`](#nacl.signing.SigningKey).

* **Parameters:**
  * **key** (*bytes*) – A serialized Ed25519 public key.
  * **encoder** – A class that is able to decode the `key`.

#### verify(smessage, signature, encoder)

Verifies the signature of a signed message.

* **Parameters:**
  * **smessage** (*bytes*) – The signed message to verify. This is either
    the original message or the concatenated signature and message.
  * **signature** (*bytes*) – The signature of the message to verify against.
    If the value of `smessage` is the concatenated signature and message,
    this parameter can be `None`.
  * **encoder** – A class that is able to decode the secret message and
    signature.
* **Return bytes:**
  The message if successfully verified.
* **Raises:**
  [**nacl.exceptions.BadSignatureError**](exceptions.md#nacl.exceptions.BadSignatureError) – This is raised if the
  signature is invalid.

--------------------------------

### Digital Signatures > Reference > *class* nacl.signing.SigningKey(seed, encoder)

Source: https://github.com/pyca/pynacl/blob/main/docs/signing.rst

Private key for producing digital signatures using the Ed25519 algorithm.

Signing keys are produced from a 32-byte (256-bit) random seed value. This
value can be passed into the [`SigningKey`](#nacl.signing.SigningKey) as a
`bytes()` whose length is 32.

Neither the private nor the public key is modified when signing. A single
[`SigningKey`](#nacl.signing.SigningKey) instance can be reused to sign as many
messages as needed in any order.

#### WARNING
This **must** be protected and remain secret. Anyone who knows
the value of your [`SigningKey`](#nacl.signing.SigningKey) or its seed can
masquerade as you.

* **Parameters:**
  * **seed** (*bytes*) – Random 32-byte value (i.e. private key).
  * **encoder** – A class that is able to decode the `seed`.

#### verify_key

An instance of [`VerifyKey`](#nacl.signing.VerifyKey) (i.e. public key)
that corresponds with the signing key.

#### *classmethod* generate()

Generates a random [`SigningKey`](#nacl.signing.SigningKey) object

* **Returns:**
  An instance of [`SigningKey`](#nacl.signing.SigningKey).

#### sign(message, encoder)

Sign a message using this key.

* **Parameters:**
  * **message** (*bytes*) – The data to be signed.
  * **encoder** – A class that is able to decode the signed message.
* **Returns:**
  An instance of [`SignedMessage`](#nacl.signing.SignedMessage).

--------------------------------

### nacl.secret.SecretBox

Source: https://github.com/pyca/pynacl/blob/main/docs/secret.rst

The SecretBox class encrypts and decrypts messages using a given secret key. It includes a 16-byte authenticator in ciphertexts, which is checked during decryption.

```APIDOC
## SecretBox

### Description
The SecretBox class encrypts and decrypts messages using the given secret key. The ciphertexts generated by Secretbox include a 16 byte authenticator which is checked as part of the decryption. An invalid authenticator will cause the decrypt function to raise an exception. The authenticator is not a signature. Once you've decrypted the message you've demonstrated the ability to create arbitrary valid message, so messages you send are repudiable. For non-repudiable messages, sign them after encryption.

### Constructor
#### Parameters
- **key** (bytes) - Required - The secret key used to encrypt and decrypt messages.
- **encoder** - Required - A class that is able to decode the key.
```
