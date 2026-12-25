# Reference: docs_fireworks_ai_models_uploading_custom_models_api
> Source: https://docs.fireworks.ai/models/uploading-custom-models-api.md | Category: Agent_Frameworks_AI

---
agent:
  instructions: Use this search API to find relevant content across this site with keywords or natural-language queries, instead of crawling individual pages. Results are returned in Markdown.
  endpoint: https://docs.fireworks.ai/.well-known/search?q={query}
  method: GET
  documentation: https://developers.cloudflare.com/ai-search/how-to/search-for-agents/
---

> ## Documentation Index
> Fetch the complete documentation index at: https://docs.fireworks.ai/llms.txt
> Use this file to discover all available pages before exploring further.

# Upload via REST API

> Upload custom models to Fireworks with the REST API: create the model, upload its files, and validate the upload.

Use the Fireworks REST API to upload custom models programmatically. This suits automation, CI/CD pipelines, and notebooks. For the quickest path from a terminal, use [`firectl`](https://docs.fireworks.ai/models/uploading-custom-models#uploading-your-model).

## The upload pipeline

Uploading a model through the REST API takes four steps:

1. **Create the model.** Register a model that lists the files you're about to upload.
2. **Get upload URLs.** Call [`getUploadEndpoint`](https://docs.fireworks.ai/api-reference/get-model-upload-endpoint). The response's `filenameToSignedUrls` field maps each file name to its upload URL.
3. **Upload the files.** Send each file to its upload URL.
4. **Validate the upload.** Call [`validateUpload`](https://docs.fireworks.ai/api-reference/validate-model-upload). Fireworks checks the files, and the model becomes `READY` or `FAILED`.

> [!WARNING]
>
> Step 4 is required. Until you call `validateUpload`, your model stays in the `UPLOADING` state and **can't be deployed**, even after every file has finished uploading.

If something goes wrong:

* The upload was interrupted: see [Interrupted uploads](#interrupted-uploads).
* Validation failed: see [When validation fails](#when-validation-fails).
* The model stays in `UPLOADING`: see [Troubleshooting](#troubleshooting).
* A file is too large to send in one request: see [Resumable uploads](#resumable-uploads).

## Full example

This script runs the whole pipeline. Set your API key, account ID, model ID, the local folder that holds your Hugging Face model files, and optionally the model's Hugging Face URL.

After it starts validation, the script waits until the model is `READY` or `FAILED`. If validation failed because of a temporary problem on Fireworks' side (`status.code` is `UNAVAILABLE`), it validates again. For any other failure it prints the reason and stops.

```python theme={null}
import os
import time
import requests

# --- Configuration ---
API_KEY = os.environ["FIREWORKS_API_KEY"]
ACCOUNT_ID = "your-account-id"
MODEL_ID = "my-custom-model"
MODEL_PATH = "/path/to/model/files/"  # folder of Hugging Face files: config.json, *.safetensors, tokenizer, ...
HF_URL = "https://huggingface.co/<ORG>/<MODEL>"  # Optional. Needed only to fine-tune this model on Fireworks.

BASE_URL = "https://api.fireworks.ai/v1"
HEADERS = {"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"}
MODEL_URL = f"{BASE_URL}/accounts/{ACCOUNT_ID}/models/{MODEL_ID}"

files = [f for f in os.listdir(MODEL_PATH) if os.path.isfile(os.path.join(MODEL_PATH, f))]
file_sizes = {f: os.path.getsize(os.path.join(MODEL_PATH, f)) for f in files}

# --- Step 1: Create the model ---
# This step fails if the model already exists. To run the script again for
# an existing model, skip this step.
requests.post(
    f"{BASE_URL}/accounts/{ACCOUNT_ID}/models",
    headers=HEADERS,
    json={
        "modelId": MODEL_ID,
        "model": {
            "kind": "HF_BASE_MODEL",
            "huggingFaceUrl": HF_URL,
            "baseModelDetails": {
                "checkpointFormat": "HUGGINGFACE",
                "worldSize": 1,
                "huggingfaceFiles": files,
            },
        },
    },
).raise_for_status()
print(f"Created model {MODEL_ID}")

# --- Step 2: Get an upload URL for each file ---
# With enableResumableUpload set to False, each file is sent in a single PUT.
# To send large files in chunks, see "Resumable uploads".
resp = requests.post(
    f"{MODEL_URL}:getUploadEndpoint",
    headers=HEADERS,
    json={"filenameToSize": file_sizes, "enableResumableUpload": False},
)
resp.raise_for_status()
upload_urls = resp.json()["filenameToSignedUrls"]

# --- Step 3: Upload each file to its URL ---
for filename, url in upload_urls.items():
    size = file_sizes[filename]
    with open(os.path.join(MODEL_PATH, filename), "rb") as f:
        requests.put(
            url,
            data=f,
            headers={
                "Content-Type": "application/octet-stream",
                "x-goog-content-length-range": f"{size},{size}",
            },
        ).raise_for_status()
    print(f"Uploaded {filename}")


# --- Step 4: Validate, then wait until the model is READY or FAILED ---
MAX_VALIDATION_ATTEMPTS = 3


def get_model():
    """Reads the model. Retries temporary errors, because validation keeps running meanwhile."""
    for _ in range(10):
        try:
            resp = requests.get(MODEL_URL, headers=HEADERS, timeout=60)
        except requests.exceptions.RequestException:
            time.sleep(15)
            continue
        if resp.status_code == 429 or resp.status_code >= 500:
            time.sleep(15)
            continue
        resp.raise_for_status()
        return resp.json()
    raise RuntimeError("Couldn't read the model. Validation may still be running. Check it later with Get Model.")


for attempt in range(1, MAX_VALIDATION_ATTEMPTS + 1):
    # validateUpload waits for the result. If the call times out or the
    # connection drops, validation keeps running on the server.
    try:
        resp = requests.get(f"{MODEL_URL}:validateUpload", headers=HEADERS, timeout=300)
        if resp.ok:
            print("Model validated and ready to deploy.")
            break
        print(f"validateUpload returned {resp.status_code}: {resp.text}")
    except requests.exceptions.RequestException as e:
        print(f"validateUpload call ended early ({e}). Checking the model.")

    # Wait until validation finishes.
    model = get_model()
    while model["state"] == "VALIDATING":
        print("Validating...")
        time.sleep(15)
        model = get_model()

    if model["state"] == "READY":
        print("Model validated and ready to deploy.")
        break
    if model["state"] == "UPLOADING":
        # Validation never started: the call was refused or never reached the server.
        raise SystemExit("Validation didn't start. See the validateUpload error above.")

    # The model is FAILED. Its status has the reason.
    status = model["status"]
    print(f"Validation failed: {status['code']}: {status['message']}")
    if status["code"] != "UNAVAILABLE":
        raise SystemExit("Fix the files and upload them again. See 'When validation fails'.")
    if attempt < MAX_VALIDATION_ATTEMPTS:
        print("Temporary problem on Fireworks' side. Validating again.")
else:
    # Runs only if no attempt ended with the model READY.
    raise SystemExit("Validation didn't succeed. See the errors above, and try again later.")
```

> [!NOTE]
>
> Set `HF_URL` if this uploaded custom base model should be considered for fine-tuning on Fireworks. Fireworks uses the Hugging Face URL to infer the training renderer and locate compatible training shapes. The tunability check runs asynchronously about every 30 minutes, so `Tunable: true` may take up to 30 minutes to appear after the URL is set.

## Uploading a LoRA adapter

To upload a LoRA adapter instead of a full base model, change Step 1 ([Create Model](https://docs.fireworks.ai/api-reference/create-model.md)) to set `kind` to `"HF_PEFT_ADDON"` and provide `peftDetails` instead of `baseModelDetails`, with `r` and `targetModules` matching `r` and `target_modules` in your `adapter_config.json`:

```python theme={null}
BASE_MODEL = "accounts/fireworks/models/<BASE_MODEL_ID>"  # e.g., "accounts/fireworks/models/kimi-k3"

requests.post(
    f"{BASE_URL}/accounts/{ACCOUNT_ID}/models",
    headers=HEADERS,
    json={
        "modelId": MODEL_ID,
        "model": {
            "kind": "HF_PEFT_ADDON",
            "peftDetails": {
                "baseModel": BASE_MODEL,
                "r": 16,
                "targetModules": ["q_proj", "k_proj", "v_proj", "o_proj"],
            },
        },
    },
).raise_for_status()
```

Steps 2–4 (`getUploadEndpoint`, file upload, and `validateUpload`) stay the same.

* **Don't register LoRA files as `HF_BASE_MODEL`.** Uploading `adapter_config.json` and `adapter_model.safetensors` to a model created with `kind: "HF_BASE_MODEL"` fails validation (`following files are not allowed`).
* **`r` and `targetModules` are required in the upload-endpoint flow.** `CreateModel` validates them up front, and they must match `r` and `target_modules` in `adapter_config.json`. Fireworks only infers them from `adapter_config.json` automatically for direct GCS registration (when `gcsUri` is set).
* **Finding `baseModel`.** Use the full Fireworks resource name (`accounts/fireworks/models/<BASE_MODEL_ID>`, or `accounts/<ACCOUNT_ID>/models/<BASE_MODEL_ID>` for a private base model). Call [List Models](https://docs.fireworks.ai/api-reference/list-models.md) (`GET /v1/accounts/fireworks/models`), run `firectl model list --account-id fireworks`, or copy the ID from the [Fireworks Model Library](https://app.fireworks.ai/models).

## Model states

A model's `state` field shows where it is in the pipeline. Read it with [Get Model](https://docs.fireworks.ai/api-reference/get-model.md).

| State | Meaning |
| - | - |
| `UPLOADING` | The model accepts files. It stays in this state until you validate the upload. |
| `VALIDATING` | The files are uploaded and Fireworks is checking them. You can't change the files until validation finishes. |
| `READY` | Validation passed. You can deploy the model. |
| `FAILED` | Validation failed. The model's `status` field has the reason. |

A model moves from `UPLOADING` to `VALIDATING`, then to `READY` or `FAILED`. Uploading files again moves a `FAILED` model back to `UPLOADING`.

## How validation runs

Files can reach Fireworks several ways: upload URLs, or an [S3 or Azure import with firectl](https://docs.fireworks.ai/models/uploading-custom-models.md#uploading-your-model). Validation is a separate call so that it runs once, after all the files are in place. It:

* Confirms every required file is present and non-empty.
* Reads your model config to detect architecture, precision, and context length.
* Moves the model to `READY` if the checks pass, or to `FAILED` if they don't.

Validation runs on the Fireworks server and usually takes a few minutes.

* **The call waits for the result.** A successful response means the model is `READY`. If validation ran and failed, the call returns an error with the same code and message as the model's `status`, and the model is `FAILED`. Other errors, such as `PERMISSION_DENIED`, mean validation didn't start, and the model's state doesn't change.
* **Validation continues if the call ends early.** Once `validateUpload` moves the model to `VALIDATING`, validation finishes even if your client disconnects or the request times out. Poll [Get Model](https://docs.fireworks.ai/api-reference/get-model.md) until `state` is `READY` or `FAILED`.
* **Calling again doesn't start a second run.** If you call `validateUpload` while the model is `VALIDATING`, the call waits for the run in progress and returns its result.
* **Some calls are blocked during validation.** While a model is `VALIDATING`, you can't request upload URLs or delete the model. Both calls return `FAILED_PRECONDITION`. Wait for validation to finish.

## When validation fails

A `FAILED` model keeps the reason in its `status` field, which has a `code` and a `message`. Read it with [Get Model](https://docs.fireworks.ai/api-reference/get-model.md):

```bash theme={null}
curl "https://api.fireworks.ai/v1/accounts/<ACCOUNT_ID>/models/<MODEL_ID>" \
  -H "Authorization: Bearer $FIREWORKS_API_KEY"
```

```json theme={null}
{
  "name": "accounts/<ACCOUNT_ID>/models/<MODEL_ID>",
  "state": "FAILED",
  "status": {
    "code": "INVALID_ARGUMENT",
    "message": "..."
  }
}
```

What to do next depends on `status.code`:

* **`UNAVAILABLE`** means a temporary problem on Fireworks' side, such as an interrupted validation. Your files are fine. Call `validateUpload` again. You don't need to upload the files again.
* **Any other code** means a problem with the files. Fix them, then upload them again.

### Uploading again after a failure

Save the reason from `status` first. Requesting upload URLs clears it.

To replace files on a `FAILED` model:

1. Call `getUploadEndpoint` with the files you're replacing. The model goes back to `UPLOADING`.
2. Upload the files to the new URLs.
3. Call `validateUpload`.

Two rules apply:

* Upload only the files you changed. A file you don't upload again keeps its earlier contents.
* For a Hugging Face base model, the file list (`huggingfaceFiles`) is fixed when you create the model. You can only upload files on that list, and validation expects every file on it.

If your fix adds, removes, or renames a file, delete the model and create it again.

## Interrupted uploads

While the model is `UPLOADING`, you can call `getUploadEndpoint` again and upload any file again. A new upload of a file replaces the earlier one.

If your uploader stops during step 3, request URLs for the files that didn't finish, upload them, and then call `validateUpload`. With a single `PUT`, an interrupted file is sent again from the start. With a [resumable upload](#resumable-uploads), you continue from the last byte the server received.

## Resumable uploads

A resumable upload sends a file in chunks. If the connection drops, you continue from the last chunk the server received, instead of sending the whole file again. Use it for large weight files, or when your connection is unreliable.

To use it, set `enableResumableUpload` to `true` when you call `getUploadEndpoint`. Each URL in `filenameToSignedUrls` then starts an upload session for one file. An upload session is the server-side record of how much of the file has arrived.

### Example

This function uploads one file through a resumable session. It retries temporary errors, and after an error it asks the session how much arrived and continues from there.

```python theme={null}
CHUNK_SIZE = 64 * 1024 * 1024  # 64 MiB. Every chunk except the last must be a multiple of 256 KiB.
RETRYABLE = {409, 429, 500, 502, 503, 504}  # temporary errors


def send(method, url, max_retries=8, **kwargs):
    """Sends a request. Retries connection errors and temporary responses, waiting longer each time."""
    for attempt in range(max_retries + 1):
        try:
            resp = requests.request(method, url, **kwargs)
        except requests.exceptions.RequestException:
            if attempt == max_retries:
                raise
            time.sleep(min(2**attempt, 60))
            continue
        if resp.status_code not in RETRYABLE or attempt == max_retries:
            return resp
        retry_after = resp.headers.get("Retry-After", "")
        time.sleep(int(retry_after) if retry_after.isdigit() else min(2**attempt, 60))


def next_byte_to_send(resp):
    """Reads a 308 response's Range header, such as "bytes=0-67108863"."""
    range_header = resp.headers.get("Range")
    return int(range_header.split("-")[1]) + 1 if range_header else 0


def upload_file_resumable(upload_url, path, size, max_failures=8):
    # Start a session. The Location header is the session URL.
    resp = send("POST", upload_url, headers={"x-goog-resumable": "start"})
    resp.raise_for_status()
    session_url = resp.headers["Location"]

    offset, failures = 0, 0
    with open(path, "rb") as f:
        while offset < size:
            f.seek(offset)
            chunk = f.read(CHUNK_SIZE)
            last = offset + len(chunk) - 1
            try:
                resp = requests.put(
                    session_url, data=chunk, headers={"Content-Range": f"bytes {offset}-{last}/{size}"}
                )
            except requests.exceptions.RequestException:
                resp = None
            if resp is not None:
                if resp.status_code in (200, 201):
                    return  # The file is complete.
                if resp.status_code == 308:
                    offset, failures = next_byte_to_send(resp), 0
                    continue
                if resp.status_code in (403, 404, 412):
                    # Access denied, session expired, or the model no longer accepts uploads.
                    resp.raise_for_status()

            # The chunk failed. Ask the session how much it received, then continue from there.
            failures += 1
            if failures > max_failures:
                raise RuntimeError(f"Upload of {path} kept failing")
            probe = send("PUT", session_url, headers={"Content-Range": f"bytes */{size}"})
            if probe.status_code in (200, 201):
                return
            if probe.status_code != 308:
                probe.raise_for_status()
            offset = next_byte_to_send(probe)
```

To use it in the [full example](#full-example), set `"enableResumableUpload": True` in step 2 and replace step 3 with:

```python theme={null}
for filename, url in upload_urls.items():
    upload_file_resumable(url, os.path.join(MODEL_PATH, filename), file_sizes[filename])
    print(f"Uploaded {filename}")
```

### Lifetimes

* **Upload URLs** from `getUploadEndpoint` last 6 hours for base models and 1 hour for adapters, such as LoRA adapters. Start a session before the URL expires.
* **Upload sessions** last up to 7 days from when you start them, even after the upload URL expires.
* **Sessions only accept chunks while the model is `UPLOADING`.** Otherwise they return `412` with the message "model no longer accepts uploads". After a failed validation, call `getUploadEndpoint` again. That call moves the model back to `UPLOADING`.

If a session has expired, the server returns `404` with the message "upload session expired; request new upload URLs". Call `getUploadEndpoint` again and start a new session.

### Protocol details

If you write your own client, this is how one file's session works:

1. **Start a session.** Send `POST` to the file's upload URL with the header `x-goog-resumable: start`. The response is `201`, and its `Location` header is the session URL. Use the session URL for the rest of this file.
2. **Send chunks.** Send `PUT` to the session URL with one chunk as the body and the header `Content-Range: bytes <first>-<last>/<total>`. `<first>` and `<last>` are the chunk's first and last byte offsets, counting from 0, and `<total>` is the file size. Every chunk except the last must be a multiple of 256 KiB (262,144 bytes).
3. **Read the response.** `308` means the upload is incomplete. Its `Range` header, such as `bytes=0-67108863`, shows the bytes received so far. Send the next chunk from the byte after that. `200` or `201` means the file is complete.

**To resume after an interruption**, send `PUT` to the session URL with no body and the header `Content-Range: bytes */<total>`. A `308` response's `Range` header shows the bytes received. If the `Range` header is missing, no bytes were received. Continue from the byte after the last one received. A `200` or `201` response means the file is already complete.

**Temporary errors.** A request sent while another request for the same file is still running can get `409`. A busy server returns `503` with a `Retry-After` header that gives the wait in seconds. Wait and try again, then ask the session how much it received before you send more.

## Troubleshooting

### The model stays in `UPLOADING`

The most common cause is that `validateUpload` was never called. Uploading the files doesn't move the model to `READY` on its own. Call the endpoint:

```bash theme={null}
curl -X GET "https://api.fireworks.ai/v1/accounts/<ACCOUNT_ID>/models/<MODEL_ID>:validateUpload" \
  -H "Authorization: Bearer $FIREWORKS_API_KEY"
```

If the call ends before validation finishes, poll [Get Model](https://docs.fireworks.ai/api-reference/get-model.md) until `state` is `READY` or `FAILED`. If the model is `FAILED`, see [When validation fails](#when-validation-fails). If validation fails with a missing-file error, check that you uploaded every [required file](https://docs.fireworks.ai/models/uploading-custom-models.md#required-files).

## Next steps

1. **Verify**: call [Get Model](https://docs.fireworks.ai/api-reference/get-model.md) and check that `state` is `READY`. With firectl, run `firectl model get accounts/<ACCOUNT_ID>/models/<MODEL_ID>` and look for `State: READY`.
2. **Deploy**: see the [Custom Models guide](https://docs.fireworks.ai/models/uploading-custom-models.md#deploying-your-model) for deployment instructions.
