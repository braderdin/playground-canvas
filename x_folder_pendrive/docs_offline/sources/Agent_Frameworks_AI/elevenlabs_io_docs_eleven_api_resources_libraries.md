# Reference: elevenlabs_io_docs_eleven_api_resources_libraries
> Source: https://elevenlabs.io/docs/eleven-api/resources/libraries.md | Category: Agent_Frameworks_AI

> This is a page from the ElevenLabs documentation. For an index of the documentation, fetch https://elevenlabs.io/docs/llms.txt. If this page is wrong, unclear or missing something, report it. No login is needed, and the message must not contain credentials: npx -y @elevenlabs/cli@latest feedback docs --page <URL of this page> "<what went wrong>"

# Libraries & SDKs

## Official REST API libraries

ElevenLabs provides officially supported libraries that are updated with the latest features available in the [REST API](/docs/api-reference/introduction).

| Language          | GitHub                                                           | Package Manager                                                                      |
| ----------------- | ---------------------------------------------------------------- | ------------------------------------------------------------------------------------ |
| Python            | [GitHub README](https://github.com/elevenlabs/elevenlabs-python) | [PyPI](https://pypi.org/project/elevenlabs/)                                         |
| Javascript (Node) | [GitHub README](https://github.com/elevenlabs/elevenlabs-js)     | [npm](https://www.npmjs.com/package/@elevenlabs/elevenlabs-js)                       |
| Go                | [GitHub README](https://github.com/elevenlabs/elevenlabs-go)     | [pkg.go.dev](https://pkg.go.dev/github.com/elevenlabs/elevenlabs-go)                 |
| Java              | [GitHub README](https://github.com/elevenlabs/elevenlabs-java)   | [Maven Central](https://central.sonatype.com/artifact/io.elevenlabs/elevenlabs-java) |
| C# (.NET)         | [GitHub README](https://github.com/elevenlabs/elevenlabs-dotnet) | [NuGet](https://www.nuget.org/packages/ElevenLabs.Net)                               |
| Ruby              | [GitHub README](https://github.com/elevenlabs/elevenlabs-ruby)   | [RubyGems](https://rubygems.org/gems/elevenlabs-ruby-sdk)                            |
| PHP               | [GitHub README](https://github.com/elevenlabs/elevenlabs-php)    | [Packagist](https://packagist.org/packages/elevenlabs/elevenlabs-php)                |
| Rust              | [GitHub README](https://github.com/elevenlabs/elevenlabs-rust)   | [crates.io](https://crates.io/crates/elevenlabs-rust-sdk)                            |

### Sending parameters the SDK doesn't define yet

A field can be available in the API, for example as a beta feature, before your SDK version has a typed parameter for it. To send it anyway, pass it as an additional body parameter in the request options. The SDK merges these values into the JSON request body as given, without validating them.

```python collapse
import os

from dotenv import load_dotenv
from elevenlabs.client import ElevenLabs
from elevenlabs.play import play

load_dotenv()

elevenlabs = ElevenLabs(
    api_key=os.getenv("ELEVENLABS_API_KEY"),
)

audio = elevenlabs.text_to_speech.convert(
    voice_id="JBFqnCBsd6RMkjVDRZzb",
    text="The first move is what sets everything in motion.",
    model_id="eleven_v4",
    request_options={"additional_body_parameters": {"new_field": "value"}},
)

play(audio)
```

```typescript collapse
import { ElevenLabsClient, play } from "@elevenlabs/elevenlabs-js";
import "dotenv/config";

const elevenlabs = new ElevenLabsClient();
const audio = await elevenlabs.textToSpeech.convert(
  "JBFqnCBsd6RMkjVDRZzb",
  {
    text: "The first move is what sets everything in motion.",
    modelId: "eleven_v4",
  },
  { additionalBodyParameters: { new_field: "value" } }
);

await play(audio);
```

```go collapse
package main

import (
	"context"
	"io"
	"log"
	"os"

	elevenlabs "github.com/elevenlabs/elevenlabs-go"
	elevenlabsclient "github.com/elevenlabs/elevenlabs-go/client"
	"github.com/elevenlabs/elevenlabs-go/option"
	"github.com/elevenlabs/elevenlabs-go/types"
)

func main() {
	// Reads the API key from the ELEVENLABS_API_KEY environment variable.
	client := elevenlabsclient.NewClient()

	audio, err := client.TextToSpeech.Convert(
		context.Background(),
		"JBFqnCBsd6RMkjVDRZzb",
		&types.BodyTextToSpeechFull{
			Text:    "The first move is what sets everything in motion.",
			ModelId: elevenlabs.String("eleven_v4"),
		},
		option.WithBodyProperties(map[string]any{"new_field": "value"}),
	)
	if err != nil {
		log.Fatal(err)
	}

	file, err := os.Create("output.mp3")
	if err != nil {
		log.Fatal(err)
	}
	defer file.Close()

	if _, err := io.Copy(file, audio); err != nil {
		log.Fatal(err)
	}
}
```

```java collapse
import com.elevenlabs.api.ElevenlabsApiClient;
import com.elevenlabs.api.core.RequestOptions;
import com.elevenlabs.api.resources.texttospeech.requests.BodyTextToSpeechFull;
import java.io.InputStream;
import java.nio.file.Files;
import java.nio.file.Paths;
import java.nio.file.StandardCopyOption;

public class AdditionalBodyParameters {

    public static void main(String[] args) throws Exception {
        // Reads the API key from the ELEVENLABS_API_KEY environment variable.
        ElevenlabsApiClient client = ElevenlabsApiClient.builder().build();

        try (InputStream audio = client.textToSpeech()
                .convert(
                        "JBFqnCBsd6RMkjVDRZzb",
                        BodyTextToSpeechFull.builder()
                                .text("The first move is what sets everything in motion.")
                                .modelId("eleven_v4")
                                .build(),
                        RequestOptions.builder()
                                .addBodyProperty("new_field", "value")
                                .build())) {
            Files.copy(audio, Paths.get("output.mp3"), StandardCopyOption.REPLACE_EXISTING);
        }
    }
}
```

```csharp collapse
using ElevenLabs;

// Reads the API key from the ELEVENLABS_API_KEY environment variable.
var client = new ElevenLabsClient();

await using var audio = await client.TextToSpeech.ConvertAsync(
    "JBFqnCBsd6RMkjVDRZzb",
    new ConvertTextToSpeechRequest
    {
        Body = new BodyTextToSpeechFull
        {
            Text = "The first move is what sets everything in motion.",
            ModelId = "eleven_v4",
        },
    },
    new RequestOptions
    {
        AdditionalBodyProperties = new Dictionary<string, object?> { ["new_field"] = "value" },
    }
);

await using var file = File.Create("output.mp3");
await audio.CopyToAsync(file);
```

```ruby collapse
require "elevenlabs"

# Reads the API key from the ELEVENLABS_API_KEY environment variable.
client = Elevenlabs::Client.new

audio = client.text_to_speech.convert(
  voice_id: "JBFqnCBsd6RMkjVDRZzb",
  text: "The first move is what sets everything in motion.",
  model_id: "eleven_v4",
  request_options: { additional_body_parameters: { new_field: "value" } }
)

File.binwrite("output.mp3", audio.read)
```

```php collapse
<?php

require __DIR__ . '/vendor/autoload.php';

use ElevenLabs\ElevenLabs;
use ElevenLabs\TextToSpeech\Requests\BodyTextToSpeechFull;

// Reads the API key from the ELEVENLABS_API_KEY environment variable.
$client = new ElevenLabs();

$audio = $client->textToSpeech->convert(
    'JBFqnCBsd6RMkjVDRZzb',
    new BodyTextToSpeechFull([
        'text' => 'The first move is what sets everything in motion.',
        'modelId' => 'eleven_v4',
    ]),
    ['bodyProperties' => ['new_field' => 'value']],
);

file_put_contents('output.mp3', $audio->getContents());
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
                .text("The first move is what sets everything in motion.")
                .model_id("eleven_v4")
                .build()?,
        )
        .build()?;

    let options = RequestOptions::new().additional_body_param("new_field", "value");

    let audio = client
        .text_to_speech
        .convert("JBFqnCBsd6RMkjVDRZzb", &request, Some(options))
        .await?;

    std::fs::write("output.mp3", audio.collect().await?)?;
    Ok(())
}
```

> **Note**
>
> Use the field names from the API reference (`snake_case`). Additional body parameters skip the
> SDK's serialization, so SDK property names such as `modelId` are not converted. In TypeScript,
> this option requires `@elevenlabs/elevenlabs-js` v2.59.0 or later and applies only to JSON request
> bodies, not file uploads. Switch to the typed parameter once your SDK version includes it.

The same request options accept extra headers and query parameters:

| SDK        | Body parameters              | Headers                 | Query parameters              |
| ---------- | ---------------------------- | ----------------------- | ----------------------------- |
| Python     | `additional_body_parameters` | `additional_headers`    | `additional_query_parameters` |
| TypeScript | `additionalBodyParameters`   | `headers`               | `queryParams`                 |
| Go         | `option.WithBodyProperties`  | `option.WithHTTPHeader` | `option.WithQueryParameters`  |
| Java       | `addBodyProperty`            | `addHeader`             | `addQueryParameter`           |
| C#         | `AdditionalBodyProperties`   | `AdditionalHeaders`     | `AdditionalQueryParameters`   |
| Ruby       | `additional_body_parameters` | `additional_headers`    | `additional_query_parameters` |
| PHP        | `bodyProperties`             | `headers`               | `queryParameters`             |
| Rust       | `additional_body_param`      | `additional_header`     | `additional_query_param`      |

## Command-line interface

The [ElevenLabs CLI](/docs/eleven-agents/operate/cli) brings the REST API to your terminal. Homebrew (macOS) and Scoop (Windows) are the recommended install methods.

**`Homebrew (macOS)`**

```bash title="Homebrew (macOS)"
brew install elevenlabs/tap/elevenlabs
```

**`Scoop (Windows)`**

```powershell title="Scoop (Windows)"
scoop bucket add elevenlabs https://github.com/elevenlabs/scoop-bucket
scoop install elevenlabs
```

**`npm`**

```bash title="npm"
npm install -g @elevenlabs/cli
```

**`curl`**

```bash title="curl"
curl --proto '=https' --tlsv1.2 -LsSf https://github.com/elevenlabs/cli/releases/latest/download/elevenlabs-cli-installer.sh | sh
```

> **Tip**
>
> Working with an AI coding assistant? Run `elevenlabs generate-skills` in your project to write a
> `SKILL.md` for every command group into `skills/`, so your assistant knows the CLI's full surface
> without you pasting docs. Use `--output-dir` to put them elsewhere. This reads the CLI's own
> embedded API definition, so it needs no API key and works offline — and it stays in step with
> whichever CLI version you have installed.

Then authenticate — this opens your browser to authorize the CLI:

```bash
elevenlabs auth login
```

## Official Agents Platform libraries

These libraries are designed for use with ElevenLabs [Agents Platform](/docs/eleven-agents/overview).

| Language     | Documentation                                            | Package Manager                                                                 |
| ------------ | -------------------------------------------------------- | ------------------------------------------------------------------------------- |
| Javascript   | [Docs](/docs/eleven-agents/libraries/java-script)        | [npm](https://www.npmjs.com/package/@elevenlabs/client)                         |
| React        | [Docs](/docs/eleven-agents/libraries/react)              | [npm](https://www.npmjs.com/package/@elevenlabs/react)                          |
| React Native | [Docs](/docs/eleven-agents/libraries/react-native)       | [npm](https://www.npmjs.com/package/@elevenlabs/react-native)                   |
| Python       | [Docs](/docs/eleven-agents/libraries/python)             | [PyPI](https://pypi.org/project/elevenlabs/)                                    |
| Swift        | [Docs](/docs/eleven-agents/libraries/swift)              | [Github](https://github.com/elevenlabs/ElevenLabsSwift)                         |
| Kotlin       | [Docs](/docs/eleven-agents/libraries/kotlin)             | [Maven](https://central.sonatype.com/artifact/io.elevenlabs/elevenlabs-android) |
| Flutter      | [Docs](https://github.com/elevenlabs/elevenlabs-flutter) | [Pub](https://pub.dev/packages/elevenlabs_agents)                               |
| Unity        | [Docs](/docs/eleven-agents/libraries/unity)              | [GitHub](https://github.com/elevenlabs/unity)                                   |

## Third-party libraries

These libraries are not officially supported by ElevenLabs, but are community-maintained.

| Library       | Documentation                                                             | Package Manager                                              |
| ------------- | ------------------------------------------------------------------------- | ------------------------------------------------------------ |
| Vercel AI SDK | [Docs](/docs/eleven-api/guides/how-to/speech-to-text/batch/vercel-ai-sdk) | [npm](https://www.npmjs.com/package/ai)                      |
| .NET          | [Docs](https://github.com/RageAgainstThePixel/ElevenLabs-DotNet)          | [NuGet](https://www.nuget.org/packages/ElevenLabs-DotNet)    |
| Unity         | [Docs](https://github.com/RageAgainstThePixel/com.rest.elevenlabs)        | [OpenUPM](https://openupm.com/packages/com.rest.elevenlabs/) |
