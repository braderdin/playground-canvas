# resend — Emails.send html attachments batch webhook python

- Category: Email_SMTP_Notifications
- Library ID: /resend/resend-python
- Source: Context7 MCP

### Batch.send and send_async classmethods

Source: https://github.com/resend/resend-python

Classmethods for sending up to 100 emails in one request to `POST /emails/batch`. `params` is a list of up to 100 email payloads (same shape as `Emails.SendParams`), serialized as a JSON array; `options` is optional. Returns `Batch.SendResponse`; raises `resend.exceptions.ResendError` subclasses on API errors (e.g., `ValidationError` in strict mode).

```python
@classmethod
def send(
    cls, params: List[Emails.SendParams], options: Optional[SendOptions] = None
) -> SendResponse:

@classmethod
async def send_async(
    cls, params: List[Emails.SendParams], options: Optional[SendOptions] = None
) -> SendResponse:
```

--------------------------------

### Attachment and RemoteAttachment TypedDicts

Source: https://github.com/resend/resend-python

Defines email attachment payloads. Attachment accepts bytes as int list or string content; content_type is derived from filename when unset. RemoteAttachment uses a hosted URL path.

```python
# resend/emails/_attachment.py
class Attachment(TypedDict):
    content: Union[List[int], str]     # bytes as int list, or a string
    filename: str
    path: NotRequired[str]
    content_type: NotRequired[str]     # derived from filename when unset
    inline_content_id: NotRequired[str]
    content_id: NotRequired[str]

class RemoteAttachment(TypedDict):
    path: str                          # hosted URL
    filename: NotRequired[str]
    inline_content_id: NotRequired[str]
    content_id: NotRequired[str]
```

--------------------------------

### Emails.send

Source: https://github.com/resend/resend-python

Sends an email using the Resend API. Accepts a SendParams object with recipient, subject, body, and optional settings.

```APIDOC
## [POST] /emails

### Description
Sends an email using the Resend API.

### Method
POST

### Endpoint
/emails

### Parameters
#### Request Body
- **from** (string) - Optional - Sender email address.
- **to** (string or array of strings) - Required - Recipient address(es).
- **subject** (string) - Optional - Email subject.
- **bcc** (array of strings or string) - Optional - Bcc recipients.
- **cc** (array of strings or string) - Optional - Cc recipients.
- **reply_to** (array of strings or string) - Optional - Reply-to address(es).
- **html** (string) - Optional - HTML body.
- **text** (string) - Optional - Plain-text body.
- **headers** (object) - Optional - Custom headers added to the email.
- **attachments** (array of Attachment or RemoteAttachment) - Optional - Attachments.
- **tags** (array of Tag) - Optional - Tags (name + optional value).
- **scheduled_at** (string) - Optional - ISO 8601 send time.
- **template** (object) - Optional - Send via a published React template.
- **topic_id** (string) - Optional - Scope the email to a topic's opt-in rules.

### Response
#### Success Response (200)
- **id** (string) - The ID of the sent email.

```

--------------------------------

### Batch.send / Batch.send_async

Source: https://github.com/resend/resend-python

Sends up to 100 emails in a single request to POST /emails/batch. The send method is synchronous, while send_async is asynchronous. Both accept a list of email payloads and optional batch options.

```APIDOC
## [POST] /emails/batch

### Description
Sends up to 100 emails in a single request. The `send` method is synchronous, `send_async` is asynchronous.

### Method
POST

### Endpoint
/emails/batch

### Parameters
#### Request Body
- **params** (List[Emails.SendParams]) - Required - Up to 100 email payloads (same shape as `Emails.SendParams`). Serialized as a JSON array.
- **options** (Optional[Batch.SendOptions]) - Optional - Idempotency key and/or batch validation mode.

#### SendOptions Fields
- **idempotency_key** (str) - Optional - Sent as the `Idempotency-Key` header.
- **batch_validation** (Literal["strict", "permissive"]) - Optional - Default: "strict" - Validation mode. Sent as the `x-batch-validation` header on the POST request.

### Response
#### Success Response (200)
- **data** (List[SendEmailResponse]) - List of sent email objects, each with an `id` field.
- **errors** (List[BatchValidationError]) - Optional - Present only in permissive mode. Each error has `index` (int) and `message` (str).

### Request Example
```python
import resend
resend.api_key = "re_yourkey"

batch: resend.Batch.SendResponse = resend.Batch.send(
    [
        {
            "from": "onboarding@resend.dev",
            "to": ["delivered@resend.dev"],
            "subject": "one",
            "html": "<p>one</p>",
        },
        {
            "from": "onboarding@resend.dev",
            "to": ["other@resend.dev"],
            "subject": "two",
            "html": "<p>two</p>",
        },
    ],
    options={"batch_validation": "permissive", "idempotency_key": "abc"},
)

if "errors" in batch:
    for err in batch["errors"]:
        print(f"email #{err['index']} failed: {err['message']}")
print([e["id"] for e in batch["data"]])
```
```

--------------------------------

### Batch > Methods > send / send_async

Source: https://github.com/resend/resend-python

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| `params` | `List[Emails.SendParams]` | Yes | — | Up to 100 email payloads (same shape as `Emails.SendParams`). Serialized as a JSON array. |
| `options` | `Optional[Batch.SendOptions]` | No | `None` | Idempotency key and/or batch validation mode. |
