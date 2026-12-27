# svix — webhook verify headers timestamp signature replay protection

- Category: Automation_Cron_Webhooks
- Library ID: /svix/svix-webhooks
- Source: Context7 MCP

### Webhook signature verification with signing secret and Svix headers

Source: https://github.com/svix/svix-webhooks/blob/main/javascript/src/webhook.ts

The Svix JavaScript Webhook class: construct with the signing secret (and optional raw format), then verify a webhook payload against the svix-id, svix-timestamp, and svix-signature headers. Raw payloads are supported via the 'raw' format option, and the verify method passes jsonParse:false so the raw payload is used for HMAC verification. Svix header names (svix-*) are normalized to the internal webhook-* names used by the underlying standardwebhooks library.

```typescript
import { Webhook as StdWh } from "standardwebhooks";
export { WebhookVerificationError } from "standardwebhooks";

export interface WebhookRequiredHeaders {
  "svix-id": string;
  "svix-timestamp": string;
  "svix-signature": string;
}

export interface WebhookUnbrandedRequiredHeaders {
  "webhook-id": string;
  "webhook-timestamp": string;
  "webhook-signature": string;
}

export interface WebhookOptions {
  format?: "raw";
}

export class Webhook {
  private readonly inner: StdWh;

  constructor(secret: string | Uint8Array, options?: WebhookOptions) {
    this.inner = new StdWh(secret, options);
  }

  public verify(
    payload: string | Buffer,
    headers_:
      | WebhookRequiredHeaders
      | WebhookUnbrandedRequiredHeaders
      | Record<string, string>
  ): undefined {
    const headers: Record<string, string> = {};
    for (const key of Object.keys(headers_)) {
      headers[key.toLowerCase()] = (headers_ as Record<string, string>)[key];
    }

    headers["webhook-id"] = headers["svix-id"] ?? headers["webhook-id"] ?? "";
    headers["webhook-signature"] =
      headers["svix-signature"] ?? headers["webhook-signature"] ?? "";
    headers["webhook-timestamp"] =
      headers["svix-timestamp"] ?? headers["webhook-timestamp"] ?? "";

    this.inner.verify(payload, headers, { jsonParse: false });
  }

  public sign(msgId: string, timestamp: Date, payload: string | Buffer): string {
    return this.inner.sign(msgId, timestamp, payload);
  }
}
```

--------------------------------

### Asymmetric signatures > Signature scheme

Source: https://github.com/svix/svix-webhooks/blob/main/README.md

Svix uses `ed25519(m)` for signing the webhook messages, and it constructs `m` the same way as it does for the symmetric signatures.

When verifying the message you should also ensure that the timestamp is recent enough in order to limit the potential of replay attacks as noted in [the symmetric verification docs](https://docs.svix.com/receiving/verifying-payloads/why).

--------------------------------

### WebhookVerificationException thrown on verification failures

Source: https://github.com/svix/svix-webhooks/blob/main/php/src/Exception/WebhookVerificationException.php

The exception type raised by Webhook::verify() for all signature/timestamp/header verification failures (missing headers, timestamp out of tolerance, or no matching signature), as referenced by the @throws annotation and thrown throughout verify().

```php
<?php

namespace Svix\Exception;

class WebhookVerificationException extends \Exception
{
    public function __construct($message, $code = 0, ?\Throwable $previous = null)
    {
        parent::__construct($message, $code, $previous);
    }
}
```

--------------------------------

### Changelog > Version 2.11.0

Source: https://github.com/svix/svix-webhooks/blob/main/ChangeLog.md

## Version 2.11.0
* Libs/C#: Improve retry logic (retry on HTTP 423)
* Libs/Go: Improve retry logic (retry on HTTP 423)
* Libs/Java: Use maven instead of gradle, publish proper docs jar on release
* Libs/Kotlin: `Webhook` constructors now throw `EmptyWebhookSecretException` for an empty secret, like the Java SDK
* Libs/PHP: Improve retry logic (retry on HTTP 423)
* Libs/Ruby: Retry HTTP 423 Locked responses, like the other SDKs
* Libs/Ruby, Libs/PHP: Webhook verification now lowercases the header names
  before looking them up, so header sets like `Svix-Id` (as returned by PHP's
  `getallheaders()` and by Rack) verify instead of failing with
  "Missing required headers"
* Libs/Rust: Improve retry logic (retry on HTTP 423)
* Libs/All: Update to latest Svix Cloud spec

--------------------------------

### Version 0.39.0

Source: https://github.com/svix/svix-webhooks/blob/main/ChangeLog.md

## Version 0.39.0
* Ruby: Upgrade to bundler 2 🆕
* Ruby: Fix endpoint.update parameters 🐞 (thanks [sevensidedmarble](https://github.com/sevensidedmarble)!)
* Go: Add ability to verify webhook payloads while ignoring timestamp enforcement ❌🕝
* Go: Regenerate OpenAPI Spec
