# Reference: elevenlabs_io_docs_api_reference_streaming
> Source: https://elevenlabs.io/docs/api-reference/streaming.md | Category: Agent_Frameworks_AI

> This is a page from the ElevenLabs documentation. For an index of the documentation, fetch https://elevenlabs.io/docs/llms.txt. If this page is wrong, unclear or missing something, report it. No login is needed, and the message must not contain credentials: npx -y @elevenlabs/cli@latest feedback docs --page <URL of this page> "<what went wrong>"

# Streaming

The ElevenLabs API supports real-time audio streaming for select endpoints, returning raw audio bytes (e.g., MP3 data) directly over HTTP using chunked transfer encoding. This allows clients to process or play audio incrementally as it is generated.

Our official [Node](https://github.com/elevenlabs/elevenlabs-js) and [Python](https://github.com/elevenlabs/elevenlabs-python) libraries include utilities to simplify handling this continuous audio stream.

Streaming is supported for the [Text to Speech API](/docs/api-reference/text-to-speech/stream), [Voice Changer API](/docs/api-reference/speech-to-speech/stream) & [Audio Isolation API](/docs/api-reference/audio-isolation/stream). This section focuses on how streaming works for requests made to the Text to Speech API.

A streaming request looks like:

```python collapse
import os

from dotenv import load_dotenv
from elevenlabs.client import ElevenLabs

load_dotenv()

elevenlabs = ElevenLabs(
    api_key=os.getenv("ELEVENLABS_API_KEY"),
)

audio_stream = elevenlabs.text_to_speech.stream(
    voice_id="JBFqnCBsd6RMkjVDRZzb",
    text="Today is a wonderful day to build something people love!",
    model_id="eleven_v4",
    output_format="mp3_44100_128",
)

for chunk in audio_stream:
    # Send each chunk to your player or client
    print(f"Received {len(chunk)} bytes")
```

```typescript collapse
import { ElevenLabsClient } from "@elevenlabs/elevenlabs-js";
import "dotenv/config";

const elevenlabs = new ElevenLabsClient();

const audioStream = await elevenlabs.textToSpeech.stream("JBFqnCBsd6RMkjVDRZzb", {
  text: "Today is a wonderful day to build something people love!",
  modelId: "eleven_v4",
  outputFormat: "mp3_44100_128",
});

for await (const chunk of audioStream) {
  // Send each chunk to your player or client
  console.log(`Received ${chunk.length} bytes`);
}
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

	audioStream, err := client.TextToSpeech.Stream(
		context.Background(),
		"JBFqnCBsd6RMkjVDRZzb",
		&types.StreamTextToSpeechRequest{
			Text:         "Today is a wonderful day to build something people love!",
			ModelId:      elevenlabs.String("eleven_v4"),
			OutputFormat: types.StreamTextToSpeechRequestOutputFormatMp344100128.Ptr(),
		},
	)
	if err != nil {
		log.Fatal(err)
	}

	buffer := make([]byte, 4096)
	for {
		n, err := audioStream.Read(buffer)
		if n > 0 {
			chunk := buffer[:n]
			// Send each chunk to your player or client
			fmt.Printf("Received %d bytes\n", len(chunk))
		}
		if err == io.EOF {
			break
		}
		if err != nil {
			log.Fatal(err)
		}
	}
}
```

```java collapse
import com.elevenlabs.api.ElevenlabsApiClient;
import com.elevenlabs.api.resources.texttospeech.requests.StreamTextToSpeechRequest;
import com.elevenlabs.api.resources.texttospeech.types.StreamTextToSpeechRequestOutputFormat;
import java.io.InputStream;

public class StreamChunks {

    public static void main(String[] args) throws Exception {
        // Reads the API key from the ELEVENLABS_API_KEY environment variable.
        ElevenlabsApiClient client = ElevenlabsApiClient.builder().build();

        try (InputStream audioStream = client.textToSpeech()
                .stream(
                        "JBFqnCBsd6RMkjVDRZzb",
                        StreamTextToSpeechRequest.builder()
                                .text("Today is a wonderful day to build something people love!")
                                .modelId("eleven_v4")
                                .outputFormat(StreamTextToSpeechRequestOutputFormat.MP_3_44100_128)
                                .build())) {
            byte[] chunk = new byte[8192];
            int read;
            while ((read = audioStream.read(chunk)) != -1) {
                // Send each chunk to your player or client
                System.out.println("Received " + read + " bytes");
            }
        }
    }
}
```

```csharp collapse
using ElevenLabs;

// Reads the API key from the ELEVENLABS_API_KEY environment variable.
var client = new ElevenLabsClient();

await using var audioStream = await client.TextToSpeech.StreamAsync(
    "JBFqnCBsd6RMkjVDRZzb",
    new StreamTextToSpeechRequest
    {
        OutputFormat = StreamTextToSpeechRequestOutputFormat.Mp344100128,
        Body = new BodyTextToSpeechStream
        {
            Text = "Today is a wonderful day to build something people love!",
            ModelId = "eleven_v4",
        },
    }
);

var buffer = new byte[8192];
int bytesRead;
while ((bytesRead = await audioStream.ReadAsync(buffer)) > 0)
{
    // Send each chunk to your player or client
    Console.WriteLine($"Received {bytesRead} bytes");
}
```

```ruby collapse
require "elevenlabs"

# Reads the API key from the ELEVENLABS_API_KEY environment variable.
client = Elevenlabs::Client.new

audio_stream = client.text_to_speech.stream(
  voice_id: "JBFqnCBsd6RMkjVDRZzb",
  text: "Today is a wonderful day to build something people love!",
  model_id: "eleven_v4",
  output_format: "mp3_44100_128"
)

audio_stream.each do |chunk|
  # Send each chunk to your player or client
  puts "Received #{chunk.bytesize} bytes"
end
```

```php collapse
<?php

require __DIR__ . '/vendor/autoload.php';

use ElevenLabs\ElevenLabs;
use ElevenLabs\TextToSpeech\Requests\StreamTextToSpeechRequest;

// Reads the API key from the ELEVENLABS_API_KEY environment variable.
$client = new ElevenLabs();

$audioStream = $client->textToSpeech->stream(
    'JBFqnCBsd6RMkjVDRZzb',
    new StreamTextToSpeechRequest([
        'text' => 'Today is a wonderful day to build something people love!',
        'modelId' => 'eleven_v4',
        'outputFormat' => 'mp3_44100_128',
    ]),
);

while (!$audioStream->eof()) {
    $chunk = $audioStream->read(8192);
    // Send each chunk to your player or client
    echo 'Received ' . strlen($chunk) . " bytes\n";
}
```

```rust collapse
use elevenlabs_rust_sdk::prelude::*;

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    // Reads the API key from the ELEVENLABS_API_KEY environment variable.
    let client = ApiClient::new(ClientConfig::default())?;

    let request = StreamRequest::builder()
        .output_format(StreamOutputFormatQueryParameter1::Mp3_44100_128)
        .body(
            BodyTextToSpeechStream::builder()
                .text("Today is a wonderful day to build something people love!")
                .model_id("eleven_v4")
                .build()?,
        )
        .build()?;

    let mut audio_stream = client
        .text_to_speech
        .stream("JBFqnCBsd6RMkjVDRZzb", &request, None)
        .await?;

    while let Some(chunk) = audio_stream.try_next().await? {
        // Send each chunk to your player or client
        println!("Received {} bytes", chunk.len());
    }
    Ok(())
}
```

The Python and Node libraries also export a `stream` helper that plays the streamed audio locally.
