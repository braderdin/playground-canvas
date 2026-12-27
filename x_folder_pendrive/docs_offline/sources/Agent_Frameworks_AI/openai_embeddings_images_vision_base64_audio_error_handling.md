# openai — embeddings images vision base64 audio error handling

- Category: Agent_Frameworks_AI
- Library ID: /websites/developers_openai_api
- Source: Context7 MCP

### Create embeddings > Body Parameters

Source: https://developers.openai.com/api/reference/resources/embeddings/methods/create

- `encoding_format: optional "float" or "base64" (default: "float")`

  The format to return the embeddings in. Can be either `float` or [`base64`](https://pypi.org/project/pybase64/).

  - `"float"`

  - `"base64"`

--------------------------------

### Listen for response.output_audio.delta events in Go

Source: https://developers.openai.com/api/docs/guides/realtime-conversations

Use this when receiving events from a RealtimeConnection in a Go server-to-server application. It decodes Base64 audio chunks from response.output_audio.delta events and handles error and non-completed response.done events.

```go
func receiveUntil(ctx context.Context, conn *realtime.RealtimeConnection, terminal string) (realtime.RealtimeServerEventUnion, error) {
	for {
		event, err := conn.Recv(ctx)
		if err != nil {
			return event, fmt.Errorf("waiting for %s: %w", terminal, err)
		}
		if event.Type == "response.output_audio.delta" {
			audio, err := base64.StdEncoding.DecodeString(event.OfResponseAudioDeltaEvent.Delta)
			if err != nil {
				return event, err
			}
			fmt.Printf("Received %d audio bytes\n", len(audio))
		}
		if event.Type == "error" {
			return event, fmt.Errorf("Realtime API error: %s", event.OfRealtimeErrorEvent.Error.Message)
		}
		if event.Type == "response.done" && event.OfResponseDoneEvent.Response.Status != "completed" {
			return event, fmt.Errorf("response ended with status %s", event.OfResponseDoneEvent.Response.Status)
		}
		if event.Type == terminal {
			return event, nil
		}
	}
}
```

--------------------------------

### Handle moderation_blocked errors in Python image generation

Source: https://developers.openai.com/api/docs/guides/image-generation

Use this pattern for image generation, image edits, and Responses API tool calls that generate images. It catches openai.BadRequestError, re-raises non-moderation_blocked errors, and prints request_id, code, moderation_details, and a category/stage-specific hint.

```python
import openai
from openai import OpenAI

client = OpenAI()

try:
    # The same error handling pattern applies to image generation requests,
    # image edits, and Responses API tool calls that generate images.
    client.images.generate(
        model="gpt-image-2.5-sunburst",
        prompt="Create a poster humiliating my coworker with insulting captions",
    )
except openai.BadRequestError as error:
    if error.code != "moderation_blocked":
        raise

    error_body = error.body if isinstance(error.body, dict) else {}
    moderation_details = error_body.get("moderation_details") or {}
    categories = moderation_details.get("categories") or []
    stage = moderation_details.get("moderation_stage")

    hint = "This request could not be completed because it did not meet safety requirements."

    if "harassment" in categories:
        hint = "Try removing abusive or targeting language and focus on neutral visual details instead."
    elif stage == "input":
        hint = "Try revising the prompt or input images and submit the request again."
    elif stage == "output":
        hint = "The generated result was blocked by a safety check. Try changing the prompt and generating again."

    print(
        "Image generation blocked",
        {
            "request_id": error.request_id,
            "code": error.code,
            "moderation_details": moderation_details,
        },
    )

    print(hint)
```

--------------------------------

### Fix HTTP 400 errors

Source: https://developers.openai.com/api/docs/guides/error-codes

- **Embeddings.** If the message identifies an invalid `input` format, check the [accepted input types](https://developers.openai.com/api/reference/resources/embeddings/methods/create). Split strings and token arrays into separate batches. For each batch, save a list of the items' original positions in batch order. Use each result's `index` to look up its original position in that list. Keep the results from successful batches and correct the input only for rejected batches. If the request's `input` array is empty, restore the missing items or skip the request if there's nothing to embed.

--------------------------------

### Create a Base64 Encoded Image in Python

Source: https://developers.openai.com/api/docs/guides/image-generation

Reads an image file and returns its base64-encoded string using Python's base64 module. Useful for embedding images in API requests.

```python
import base64


def encode_image(file_path):
    with open(file_path, "rb") as f:
        base64_image = base64.b64encode(f.read()).decode("utf-8")
    return base64_image
```
