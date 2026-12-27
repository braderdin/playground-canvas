# @upstash/qstash — publishJSON schedule verify signature webhook retry

- Category: Cloud_DB_DuckDB_LanceDB
- Library ID: /websites/upstash_qstash
- Source: Context7 MCP

### Receiver.verify (TypeScript)

Source: https://upstash.com/docs/qstash/howto/signature

Verifies the QStash signature using the official TypeScript SDK. This method checks the JWT signature and claims to confirm the request came from QStash.

```APIDOC
## Receiver.verify (TypeScript)

### Description
Verifies the QStash signature using the official TypeScript SDK. This method checks the JWT signature and claims to confirm the request came from QStash.

### Method
verify

### Parameters
#### Constructor Parameters
- **currentSigningKey** (string) - Required - Your current signing key
- **nextSigningKey** (string) - Required - Your next signing key for key rotation

#### verify Parameters
- **body** (string) - Required - The raw request body as a string
- **signature** (string) - Required - The signature from the `Upstash-Signature` header
- **url** (string) - Required - Your site URL

### Response
Returns a boolean indicating whether the signature is valid.

### Request Example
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
```

--------------------------------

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

### publishJSON - Configure number of retries

Source: https://upstash.com/docs/qstash/sdks/ts/examples/publish

Publishes a JSON message with a custom number of retry attempts. The maximum number of retries depends on the QStash plan.

```APIDOC
## publishJSON

### Description
Publishes a JSON message with a custom number of retry attempts. The maximum number of retries depends on the QStash plan.

### Method
publishJSON

### Parameters
#### Request Body
- **url** (string) - Required - The destination URL for the message
- **body** (object) - Required - The JSON payload to send
- **retries** (number) - Optional - Number of retry attempts (max depends on plan)

### Response
#### Success Response
- **messageId** (string) - The ID of the published message

### Request Example
```typescript
import { Client } from "@upstash/qstash";

const client = new Client({ token: "<QSTASH_TOKEN>" });
const res = await client.publishJSON({
  url: "https://my-api...",
  body: { hello: "world" },
  retries: 1,
});
```
```

--------------------------------

### Verify Signatures > Verifying > Manual verification

Source: https://upstash.com/docs/qstash/howto/signature

If you don't want to use the SDKs, you can implement your own verifier either by using an open-source library or by manually processing the JWT. 

The exact implementation depends on the language of your choice and the library if you use one.
Instead here are the steps you need to follow:

1. Split the JWT into its header, payload and signature
2. Verify the signature
3. Decode the payload and verify the claims
   - `iss`: The issuer must be`Upstash`.
   - `sub`: The subject must be the url of your API. This is the destination
     URL you published to, even if QStash followed a redirect to reach your
     endpoint.
   - `exp`: Verify the token has not expired yet.
   - `nbf`: Verify the token is already valid.
   - `body`: Hash the raw request body using `SHA-256` and compare it with the
     `body` claim.

You can also reference the implementation in our
[Typescript SDK](https://github.com/upstash/sdk-qstash-ts/blob/main/src/receiver.ts#L82).

After you have verified the signature and the claims, you can be sure the
request came from Upstash and process it accordingly.

--------------------------------

### Set retries with TypeScript using @upstash/qstash

Source: https://upstash.com/docs/qstash/features/retry

Use the `retries` option in `publishJSON` to override the default 3 retries. The example sets retries to 2.

```typescript
import { Client } from "@upstash/qstash";

const client = new Client({ token: "<QSTASH_TOKEN>" });
const res = await client.publishJSON({
  url: "https://my-api...",
  body: { hello: "world" },
  retries: 2,
});
```
