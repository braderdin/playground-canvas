# mdn-web-docs — web crypto api subtle digest sha256 aes-gcm hmac

- Category: Web_Frontend_TS_MDN
- Library ID: /mdn/content
- Source: Context7 MCP

### SubtleCrypto.prototype.digest()

Source: https://github.com/mdn/content/blob/main/files/en-us/web/api/subtlecrypto/digest/index.md

Generates a digest of the given data using a specified hash function. Returns a Promise that fulfills with an ArrayBuffer containing the resulting digest.

```APIDOC
## SubtleCrypto.prototype.digest()

### Description
Generates a digest of the given data using the specified hash function. The entire input must be read into memory before calling this method as streaming input is not supported.

### Syntax
```javascript
digest(algorithm, data)
```

### Parameters
- **algorithm** (string | object) - Identifier for the hash function to use. Can be a string or an object with a `name` string property. Supported values:
  - `"SHA-1"` (not recommended for cryptographic applications)
  - `"SHA-256"`
  - `"SHA-384"`
  - `"SHA-512"`
- **data** (ArrayBuffer | TypedArray | DataView) - An `ArrayBuffer`, a `TypedArray`, or a `DataView` object containing the data to be digested.

### Return Value
- **Promise<ArrayBuffer>** - A Promise that fulfills with an `ArrayBuffer` containing the digest.
```

--------------------------------

### Calculate SHA-256 digest using SubtleCrypto.digest()

Source: https://github.com/mdn/content/blob/main/files/en-us/web/api/subtlecrypto/digest/index.md

Encodes a text message into UTF-8 bytes, calculates its SHA-256 hash digest with window.crypto.subtle.digest, and logs the byte length of the resulting ArrayBuffer.

```javascript
const text =
  "An obscure body in the S-K System, your majesty. The inhabitants refer to it as the planet Earth.";

async function digestMessage(message) {
  const encoder = new TextEncoder();
  const data = encoder.encode(message);
  const hash = await window.crypto.subtle.digest("SHA-256", data);
  return hash;
}

digestMessage(text).then((digestBuffer) =>
  console.log(digestBuffer.byteLength),
);
```

--------------------------------

### Generate AES-GCM key

Source: https://github.com/mdn/content/blob/main/files/en-us/web/api/subtlecrypto/generatekey/index.md

Generates an AES-GCM encryption key with a length of 256 bits. The key is extractable and usable for encryption and decryption.

```javascript
let key = await window.crypto.subtle.generateKey(
  {
    name: "AES-GCM",
    length: 256,
  },
  true,
  ["encrypt", "decrypt"],
);
```

--------------------------------

### JavaScript to hash files with SubtleCrypto digest()

Source: https://github.com/mdn/content/blob/main/files/en-us/web/api/web_crypto_api/non-cryptographic_uses_of_subtle_crypto/index.md

Reads selected files as ArrayBuffers, computes SHA-256 hashes using crypto.subtle.digest, and displays them as hexadecimal strings. Requires the HTML file input and output elements to be present.

```js
const output = document.querySelector("output");
const file = document.getElementById("file");

// Run the hashing function when the user selects one or more file
file.addEventListener("change", hashTheseFiles);

// The digest function is asynchronous, it returns a promise
// We use the async/await syntax to simplify the code.
async function fileHash(file) {
  const arrayBuffer = await file.arrayBuffer();

  // Use the subtle crypto API to perform a SHA256 Sum of the file's
  // Array Buffer. The resulting hash is stored in an array buffer
  const hashAsArrayBuffer = await crypto.subtle.digest("SHA-256", arrayBuffer);

  // To display it as a string we will get the hexadecimal value of
  // each byte of the array buffer. This gets us an array where each byte
  // of the array buffer becomes one item in the array
  const uint8ViewOfHash = new Uint8Array(hashAsArrayBuffer);
  if (uint8ViewOfHash.toHex) {
    // The logic below is equivalent to the toHex() method, introduced in 2025.
    return uint8ViewOfHash.toHex();
  }
  // We then convert it to a regular array so we can convert each item
  // to hexadecimal strings, where characters of 0-9 or a-f represent
  // a number between 0 and 15, containing 4 bits of information,
  // so 2 of them is 8 bits (1 byte).
  const hashAsString = Array.from(uint8ViewOfHash)
    .map((b) => b.toString(16).padStart(2, "0"))
    .join("");
  return hashAsString;
}

async function hashTheseFiles(e) {
  let outHTML = "";
  // iterate over each file in file select input
  for (const file of this.files) {
    // calculate its hash and list it in the output element.
    outHTML += `${file.name}    ${await fileHash(file)}\n`;
  }
  output.innerText = outHTML;
}
```

--------------------------------

### Sign data using HMAC

Source: https://github.com/mdn/content/blob/main/files/en-us/web/api/subtlecrypto/sign/index.md

Encodes message text and generates an HMAC signature using a symmetric secret key.

```javascript
/*
Fetch the contents of the "message" textbox, and encode it
in a form we can use for the sign operation.
*/
function getMessageEncoding() {
  const messageBox = document.querySelector(".hmac #message");
  let message = messageBox.value;
  let enc = new TextEncoder();
  return enc.encode(message);
}

let encoded = getMessageEncoding();
let signature = await window.crypto.subtle.sign("HMAC", key, encoded);
```
