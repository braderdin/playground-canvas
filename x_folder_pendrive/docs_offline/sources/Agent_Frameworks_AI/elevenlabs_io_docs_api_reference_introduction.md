# Reference: elevenlabs_io_docs_api_reference_introduction
> Source: https://elevenlabs.io/docs/api-reference/introduction.md | Category: Agent_Frameworks_AI

> This is a page from the ElevenLabs documentation. For an index of the documentation, fetch https://elevenlabs.io/docs/llms.txt. If this page is wrong, unclear or missing something, report it. No login is needed, and the message must not contain credentials: npx -y @elevenlabs/cli@latest feedback docs --page <URL of this page> "<what went wrong>"

# Introduction

## Installation

You can interact with the API through HTTP or Websocket requests from any language, via our official Python bindings or our official Node.js libraries.

To install the official Python bindings, run the following command:

```bash
pip install elevenlabs
```

To install the official Node.js library, run the following command in your Node.js project directory:

```bash
npm install @elevenlabs/elevenlabs-js
```

## Tracking generation costs

Access response headers to retrieve generation metadata including character costs.

```python collapse
import os

from dotenv import load_dotenv
from elevenlabs.client import ElevenLabs

load_dotenv()

elevenlabs = ElevenLabs(
    api_key=os.getenv("ELEVENLABS_API_KEY"),
)

# Get the raw response with headers
with elevenlabs.text_to_speech.with_raw_response.convert(
    voice_id="JBFqnCBsd6RMkjVDRZzb",
    text="Hello, world!",
    model_id="eleven_v4",
) as response:
    # Access character cost from headers
    char_cost = response.headers.get("character-cost")

    # Optionally store these for debugging
    request_id = response.headers.get("request-id")
    trace_id = response.headers.get("x-trace-id")

    audio_data = b"".join(response.data)

print(char_cost, request_id, trace_id, len(audio_data))
```

```typescript collapse
import { ElevenLabsClient } from "@elevenlabs/elevenlabs-js";
import "dotenv/config";

const elevenlabs = new ElevenLabsClient();

// Get the raw response with headers
const { data, rawResponse } = await elevenlabs.textToSpeech
  .convert("JBFqnCBsd6RMkjVDRZzb", {
    text: "Hello, world!",
    modelId: "eleven_v4",
  })
  .withRawResponse();

// Access character cost from headers
const charCost = rawResponse.headers.get("character-cost");

// Optionally store these for debugging
const requestId = rawResponse.headers.get("request-id");
const traceId = rawResponse.headers.get("x-trace-id");

const audioData = Buffer.from(await new Response(data).arrayBuffer());

console.log(charCost, requestId, traceId, audioData.length);
```

```go collapse
package main

import (
	"context"
	"fmt"
	"io"
	"log"

	elevenlabs "github.com/elevenlabs/elevenlabs-go"
	elevenlabsclient "github.com/elevenlabs/elevenlabs-go/client"
	"github.com/elevenlabs/elevenlabs-go/types"
)

func main() {
	// Reads the API key from the ELEVENLABS_API_KEY environment variable.
	client := elevenlabsclient.NewClient()

	// Get the raw response with headers
	response, err := client.TextToSpeech.WithRawResponse.Convert(
		context.Background(),
		"JBFqnCBsd6RMkjVDRZzb",
		&types.BodyTextToSpeechFull{
			Text:    "Hello, world!",
			ModelId: elevenlabs.String("eleven_v4"),
		},
	)
	if err != nil {
		log.Fatal(err)
	}

	// Access character cost from headers
	charCost := response.Header.Get("character-cost")

	// Optionally store these for debugging
	requestID := response.Header.Get("request-id")
	traceID := response.Header.Get("x-trace-id")

	audioData, err := io.ReadAll(response.Body)
	if err != nil {
		log.Fatal(err)
	}

	fmt.Println(charCost, requestID, traceID, len(audioData))
}
```

```java collapse
import com.elevenlabs.api.ElevenlabsApiClient;
import com.elevenlabs.api.core.ElevenlabsApiHttpResponse;
import com.elevenlabs.api.resources.texttospeech.requests.BodyTextToSpeechFull;
import java.io.InputStream;
import java.util.List;
import java.util.Map;

public class ResponseHeaders {

    public static void main(String[] args) throws Exception {
        // Reads the API key from the ELEVENLABS_API_KEY environment variable.
        ElevenlabsApiClient client = ElevenlabsApiClient.builder().build();

        // Get the raw response with headers
        ElevenlabsApiHttpResponse<InputStream> response = client.textToSpeech()
                .withRawResponse()
                .convert(
                        "JBFqnCBsd6RMkjVDRZzb",
                        BodyTextToSpeechFull.builder()
                                .text("Hello, world!")
                                .modelId("eleven_v4")
                                .build());

        try (InputStream audio = response.getData()) {
            Map<String, List<String>> headers = response.headers();

            // Access character cost from headers
            String charCost = String.join(",", headers.getOrDefault("character-cost", List.of()));

            // Optionally store these for debugging
            String requestId = String.join(",", headers.getOrDefault("request-id", List.of()));
            String traceId = String.join(",", headers.getOrDefault("x-trace-id", List.of()));

            byte[] audioData = audio.readAllBytes();

            System.out.println(charCost + " " + requestId + " " + traceId + " " + audioData.length);
        }
    }
}
```

```csharp collapse
using ElevenLabs;

// Reads the API key from the ELEVENLABS_API_KEY environment variable.
var client = new ElevenLabsClient();

// Get the raw response with headers
var response = await client
    .TextToSpeech.ConvertAsync(
        "JBFqnCBsd6RMkjVDRZzb",
        new ConvertTextToSpeechRequest
        {
            Body = new BodyTextToSpeechFull { Text = "Hello, world!", ModelId = "eleven_v4" },
        }
    )
    .WithRawResponse();

// Access character cost from headers
response.RawResponse.Headers.TryGetValue("character-cost", out var charCost);

// Optionally store these for debugging
response.RawResponse.Headers.TryGetValue("request-id", out var requestId);
response.RawResponse.Headers.TryGetValue("x-trace-id", out var traceId);

await using var audio = response.Data;
using var audioData = new MemoryStream();
await audio.CopyToAsync(audioData);

Console.WriteLine($"{charCost} {requestId} {traceId} {audioData.Length}");
```

```rust collapse
use elevenlabs_rust_sdk::prelude::*;

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    // Reads the API key from the ELEVENLABS_API_KEY environment variable.
    let client = ApiClient::new(ClientConfig::default())?;

    let request = TextToSpeechConvertRequest::builder()
        .body(
            BodyTextToSpeechFull::builder()
                .text("Hello, world!")
                .model_id("eleven_v4")
                .build()?,
        )
        .build()?;

    // Get the response with headers
    let response = client
        .text_to_speech
        .convert("JBFqnCBsd6RMkjVDRZzb", &request, None)
        .await?;
    let headers = response.headers().clone();

    // Access character cost from headers
    let char_cost = headers.get("character-cost");

    // Optionally store these for debugging
    let request_id = headers.get("request-id");
    let trace_id = headers.get("x-trace-id");

    let audio_data = response.collect().await?;

    println!(
        "{char_cost:?} {request_id:?} {trace_id:?} {}",
        audio_data.len()
    );
    Ok(())
}
```

The raw response provides access to:

* Response data - The actual API response content
* HTTP headers - Metadata including character costs and request IDs
