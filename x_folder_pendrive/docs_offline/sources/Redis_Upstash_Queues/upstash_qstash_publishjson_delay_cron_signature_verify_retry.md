# @upstash/qstash — publishJSON delay cron signature verify retry

- Category: Redis_Upstash_Queues
- Library ID: /websites/upstash_qstash
- Source: Context7 MCP

### Verify signature with QStash Receiver in TypeScript

Source: https://upstash.com/docs/qstash/howto/signature

Uses the @upstash/qstash Receiver to verify a request signature. Requires current and next signing keys, and the raw request body string. The url parameter should be your site URL.

```typescript
import { Receiver } from "@upstash/qstash";

const receiver = new Receiver({
  currentSigningKey: "YOUR_CURRENT_SIGNING_KEY",
  nextSigningKey: "YOUR_NEXT_SIGNING_KEY",
});

// ... in your request handler, with a Fetch API `request`

const signature = request.headers.get("upstash-signature") ?? "";
const body = await request.text(); // the raw body, not parsed JSON

const isValid = await receiver.verify({
  body,
  signature,
  url: "YOUR-SITE-URL",
});
```

--------------------------------

### Verify signature with QStash Receiver in Python

Source: https://upstash.com/docs/qstash/howto/signature

Uses the qstash Receiver to verify a request signature. Requires current and next signing keys, and the raw request body string. The url parameter should be your site URL.

```python
from qstash import Receiver

receiver = Receiver(
    current_signing_key="YOUR_CURRENT_SIGNING_KEY",
    next_signing_key="YOUR_NEXT_SIGNING_KEY",
)

# ... in your request handler

signature, body = req.headers["Upstash-Signature"], req.body

receiver.verify(
    body=body,
    signature=signature,
    url="YOUR-SITE-URL",
)
```

--------------------------------

### Verify signature with QStash Receiver in Golang

Source: https://upstash.com/docs/qstash/howto/signature

Uses the qstash-go Receiver to verify a request signature. Requires current and next signing keys, and the raw request body string. The url parameter is optional.

```go
import "github.com/qstash/qstash-go"

receiver := qstash.NewReceiver("<CURRENT_SIGNING_KEY>", "NEXT_SIGNING_KEY")

// ... in your request handler

signature := req.Header.Get("Upstash-Signature")
body, err := io.ReadAll(req.Body)
// handle err

err := receiver.Verify(qstash.VerifyOptions{
    Signature: signature,
    Body:      string(body),
    Url:       "YOUR-SITE-URL", // optional
})
// handle err
```

--------------------------------

### Receiver.Verify (Golang)

Source: https://upstash.com/docs/qstash/howto/signature

Verifies the QStash signature using the official Go SDK. This method checks the JWT signature and claims to confirm the request came from QStash.

```APIDOC
## Receiver.Verify (Golang)

### Description
Verifies the QStash signature using the official Go SDK. This method checks the JWT signature and claims to confirm the request came from QStash.

### Method
Verify

### Parameters
#### Constructor Parameters
- **currentSigningKey** (string) - Required - Your current signing key
- **nextSigningKey** (string) - Required - Your next signing key for key rotation

#### VerifyOptions Parameters
- **Signature** (string) - Required - The signature from the `Upstash-Signature` header
- **Body** (string) - Required - The raw request body as a string
- **Url** (string) - Optional - Your site URL

### Response
Returns an error if verification fails, or nil if successful.

### Request Example
```go
import "github.com/qstash/qstash-go"

receiver := qstash.NewReceiver("<CURRENT_SIGNING_KEY>", "NEXT_SIGNING_KEY")

// ... in your request handler

signature := req.Header.Get("Upstash-Signature")
body, err := io.ReadAll(req.Body)
// handle err

err := receiver.Verify(qstash.VerifyOptions{
    Signature: signature,
    Body:      string(body),
    Url:       "YOUR-SITE-URL", // optional
})
// handle err
```
```

--------------------------------

### Publish message with custom retry delay using TypeScript

Source: https://upstash.com/docs/qstash/features/retry

Use the retryDelay option in publishJSON to set a custom delay expression. The expression can use mathematical functions and the variable 'retried' (starting from 0).

```typescript
import { Client } from "@upstash/qstash";

const client = new Client({ token: "<QSTASH_TOKEN>" });
const res = await client.publishJSON({
  url: "https://my-api...",
  body: { hello: "world" },
  retries: 3,
  retryDelay: "pow(2, retried) * 1000", // 2^retried * 1000ms
});
```
