# Reference: elevenlabs_io_docs_overview_intro
> Source: https://elevenlabs.io/docs/overview/intro.md | Category: Agent_Frameworks_AI

> This is a page from the ElevenLabs documentation. For an index of the documentation, fetch https://elevenlabs.io/docs/llms.txt. If this page is wrong, unclear or missing something, report it. No login is needed, and the message must not contain credentials: npx -y @elevenlabs/cli@latest feedback docs --page <URL of this page> "<what went wrong>"

# ElevenLabs Documentation

> ElevenLabs API docs for text to speech, speech to text and voice agents, with Python and TypeScript SDKs, model guides, quickstarts and API reference.

> **Tip**
>
> Get started with your coding agent. No account or API key needed beforehand.
>
> Paste this into Claude Code, Grok Build or Codex. It signs you in or creates an account, creates a key, and adds the SDK to your project.
>
> Add ElevenLabs to my project: run `npx -y @elevenlabs/cli@latest onboard init` and follow what it prints.
>
> [See how it works](/docs/eleven-api/quickstart#set-up-with-your-coding-agent), or read the [`onboard` command's source](https://github.com/elevenlabs/cli/tree/main/cli/elevenlabs/workflow/onboard) to see exactly what it tells your agent.

## How does ElevenLabs work?

ElevenLabs provides AI voice infrastructure: text-to-speech, speech-to-text, voice cloning, voice agents, and generative audio. You can use it in four ways, suited to different audiences.

**[ElevenCreative](/docs/eleven-creative)** is a no-code web application where creators, producers, and editors generate voiceovers, music, dubs, and studio projects directly in the browser.

**[ElevenAgents](/docs/eleven-agents)** is the platform for designing and operating voice agents, with a visual builder for non-technical users and full programmatic control for developers.

**[ElevenAPI](/docs/eleven-api)** exposes every capability as a REST interface with official Python and TypeScript SDKs, so developers can embed voice into their own applications and workflows.

**[Reception.ai](/docs/reception-ai)** is a ready-to-deploy AI phone receptionist for small and medium businesses that answers calls, books appointments, and manages day-to-day operations from a single dashboard.

## Choose your path

[![](/docs/_fern-files/_img/12097a437e55f60c199946cf59c9528eb8349d110142394833d67fe93b50e68d.webp)](/docs/eleven-creative/overview)

### ElevenCreative

Learn how to use the ElevenCreative platform with step-by-step guides

[![](/docs/_fern-files/_img/7375358c43ac5dd1a170937123f0874e01b3d8b6cf178c282805588a11d39593.webp)](/docs/eleven-agents/overview)

### ElevenAgents

Learn how to build, launch, and scale agents with ElevenLabs

[![](/docs/_fern-files/_img/002b2432fa6ab18befc9f1a6e7fadf348f46506a5a5a72a2358ba1e7f92d8ded.webp)](/docs/eleven-api/quickstart)

### ElevenAPI

Learn how to integrate with the ElevenLabs API with examples and tutorials

## Concepts

**Voices** are the speech persona used in audio generation. Each voice has a unique ID — for example, `JBFqnCBsd6RMkjVDRZzb` — that you select in the dashboard or pass in API requests. ElevenLabs maintains a [library of 10,000+ voices](https://elevenlabs.io/app/voice-library). You can also clone a voice from an audio recording or generate one from a text description.

**Models** control the quality, latency, and language coverage of generated audio. [`eleven_v4`](/docs/overview/models) produces the most expressive output across 90+ languages. [`eleven_v4_turbo`](/docs/overview/models) targets real-time use at a median latency of \~100ms. Each capability — speech-to-text, music, sound effects — has its own dedicated model. [Eleven Realtime](/docs/overview/models#eleven-realtime) models are complete voice agents behind a single model ID. See [Which model should I use?](#which-model-should-i-use) to pick one.

## How does pricing work?

**Credits** are the unit of consumption shared across every product. Text-to-speech costs one credit per character of input text. Other operations are charged per second of audio processed. Credits reset monthly and unused credits roll over for up to two months. See [pricing](https://elevenlabs.io/pricing/api) for a full breakdown.

To use the API without a monthly subscription, [Pay As You Go](/docs/overview/administration/pay-as-you-go) lets you prepay a balance that is drawn down as you use ElevenLabs, after any subscription credits are used up. Purchase credits from [**Subscription** > **ElevenAPI**](https://elevenlabs.io/app/subscription/api).

## Built for production

### How fast is ElevenLabs text to speech?

Eleven v4 Turbo and Eleven Flash v2.5 both return the first audio with a median latency of \~100ms. Scribe v2 Realtime returns committed transcripts with a median latency of \~150ms. These figures exclude application and network latency, so the time until your users hear audio is higher. [How latency is measured](/docs/eleven-api/concepts/latency-methodology) explains what the figures cover, and [Latency optimization](/docs/eleven-api/guides/how-to/best-practices/latency-optimization) covers how to reduce end-to-end latency.

### How does ElevenLabs handle scale?

Your plan sets how many requests are processed at the same time. A concurrency limit is not a cap on simultaneous conversations: as a rule of thumb, a limit of 5 can typically support around 100 simultaneous audio broadcasts, depending on the voices used and the use case. Enterprise plans have elevated limits. See [Concurrency and priority](/docs/overview/models#concurrency-and-priority) for per-plan limits and load testing guidance, and the [concurrency estimator](/docs/overview/administration/workspaces/concurrency-estimator) to estimate the limit your traffic needs.

### Enterprise controls

* **[Private deployments](/docs/overview/capabilities/private-deployment)** run ElevenAgents, Text to Speech and Speech to Text inside your own cloud account, so text, audio and transcripts stay in your network.
* **[Data residency](/docs/overview/administration/data-residency)** stores your data in isolated environments in the EU, India or Singapore instead of the default U.S. location. It is an Enterprise feature.
* **[Workspaces](/docs/overview/administration/workspaces/overview)** centralize billing, shared resources, team access and API key management. Enterprise workspaces add [SSO](/docs/overview/administration/workspaces/sso) over SAML 2.0 or OIDC, and [audit logs](/docs/overview/administration/workspaces/audit-logs) of administrative actions in the OCSF schema.

## Generate your first audio

Install the SDK, set your API key as an environment variable, and convert text to an MP3 file in a single request. To have your coding agent do this setup instead, see [Set up with your coding agent](/docs/eleven-api/quickstart#set-up-with-your-coding-agent).

#### Install the SDK

```python
pip install elevenlabs python-dotenv
```

```typescript
npm install @elevenlabs/elevenlabs-js dotenv
```

```go
go mod init example && go get github.com/elevenlabs/elevenlabs-go
```

```java
// build.gradle
dependencies {
    implementation 'io.elevenlabs:elevenlabs-java:1.0.0'
}
```

```csharp
dotnet new console -o example && cd example && dotnet add package ElevenLabs.Net
```

```ruby
gem install elevenlabs-ruby-sdk
```

```php
composer require elevenlabs/elevenlabs-php guzzlehttp/guzzle
```

```rust
cargo new example && cd example && cargo add elevenlabs-rust-sdk tokio --features tokio/macros,tokio/rt-multi-thread
```

#### Set your API key

[Create an API key](https://elevenlabs.io/app/developers/api-keys) and add it to a `.env` file in your project directory. Python and TypeScript load it from there; for the other SDKs, also export it in your shell (`export ELEVENLABS_API_KEY=...`).

**`.env`**

```bash title=".env"
ELEVENLABS_API_KEY=<your_api_key_here>
```

#### Generate and save audio

```python collapse
import os

from dotenv import load_dotenv
from elevenlabs.client import ElevenLabs

load_dotenv()

elevenlabs = ElevenLabs(
    api_key=os.getenv("ELEVENLABS_API_KEY"),
)

audio = elevenlabs.text_to_speech.convert(
    text="The first move is what sets everything in motion.",
    voice_id="JBFqnCBsd6RMkjVDRZzb",  # "George" - browse voices at elevenlabs.io/app/voice-library
    model_id="eleven_v4",
    output_format="mp3_44100_128",
)

with open("output.mp3", "wb") as f:
    for chunk in audio:
        f.write(chunk)
```

```typescript collapse
import { ElevenLabsClient } from "@elevenlabs/elevenlabs-js";
import "dotenv/config";
import { writeFile } from "node:fs/promises";

const elevenlabs = new ElevenLabsClient();
const audio = await elevenlabs.textToSpeech.convert(
  "JBFqnCBsd6RMkjVDRZzb", // "George" - browse voices at elevenlabs.io/app/voice-library
  {
    text: "The first move is what sets everything in motion.",
    modelId: "eleven_v4",
    outputFormat: "mp3_44100_128",
  }
);

await writeFile("output.mp3", Buffer.from(await new Response(audio).arrayBuffer()));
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
	"github.com/elevenlabs/elevenlabs-go/types"
)

func main() {
	// Reads the API key from the ELEVENLABS_API_KEY environment variable.
	client := elevenlabsclient.NewClient()

	audio, err := client.TextToSpeech.Convert(
		context.Background(),
		"JBFqnCBsd6RMkjVDRZzb", // "George" - browse voices at elevenlabs.io/app/voice-library
		&types.BodyTextToSpeechFull{
			Text:         "The first move is what sets everything in motion.",
			ModelId:      elevenlabs.String("eleven_v4"),
			OutputFormat: types.ConvertTextToSpeechRequestOutputFormatMp344100128.Ptr(),
		},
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
import com.elevenlabs.api.resources.texttospeech.requests.BodyTextToSpeechFull;
import com.elevenlabs.api.resources.texttospeech.types.ConvertTextToSpeechRequestOutputFormat;
import java.io.InputStream;
import java.nio.file.Files;
import java.nio.file.Paths;
import java.nio.file.StandardCopyOption;

public class TtsQuickstartSave {

    public static void main(String[] args) throws Exception {
        // Reads the API key from the ELEVENLABS_API_KEY environment variable.
        ElevenlabsApiClient client = ElevenlabsApiClient.builder().build();

        // The returned InputStream owns the HTTP response: close it with try-with-resources.
        try (InputStream audio = client.textToSpeech()
                .convert(
                        "JBFqnCBsd6RMkjVDRZzb", // "George" - browse voices at elevenlabs.io/app/voice-library
                        BodyTextToSpeechFull.builder()
                                .text("The first move is what sets everything in motion.")
                                .modelId("eleven_v4")
                                .outputFormat(ConvertTextToSpeechRequestOutputFormat.MP_3_44100_128)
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
    "JBFqnCBsd6RMkjVDRZzb", // "George" - browse voices at elevenlabs.io/app/voice-library
    new ConvertTextToSpeechRequest
    {
        OutputFormat = ConvertTextToSpeechRequestOutputFormat.Mp344100128,
        Body = new BodyTextToSpeechFull
        {
            Text = "The first move is what sets everything in motion.",
            ModelId = "eleven_v4",
        },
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
  voice_id: "JBFqnCBsd6RMkjVDRZzb", # "George" - browse voices at elevenlabs.io/app/voice-library
  text: "The first move is what sets everything in motion.",
  model_id: "eleven_v4",
  output_format: "mp3_44100_128"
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
    'JBFqnCBsd6RMkjVDRZzb', // "George" - browse voices at elevenlabs.io/app/voice-library
    new BodyTextToSpeechFull([
        'text' => 'The first move is what sets everything in motion.',
        'modelId' => 'eleven_v4',
        'outputFormat' => 'mp3_44100_128',
    ]),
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
        .output_format(ConvertOutputFormatQueryParameter1::Mp3_44100_128)
        .body(
            BodyTextToSpeechFull::builder()
                .text("The first move is what sets everything in motion.")
                .model_id("eleven_v4")
                .build()?,
        )
        .build()?;

    let audio = client
        .text_to_speech
        // "George" - browse voices at elevenlabs.io/app/voice-library
        .convert("JBFqnCBsd6RMkjVDRZzb", &request, None)
        .await?;

    std::fs::write("output.mp3", audio.collect().await?)?;
    Ok(())
}
```

**`CLI`**

```bash title="CLI"
elevenlabs text-to-speech convert \
  --voice-id JBFqnCBsd6RMkjVDRZzb \
  --model-id eleven_v4 \
  --text "The first move is what sets everything in motion." \
  --output-format mp3_44100_128 \
  --output output.mp3
```

**`cURL`**

```bash title="cURL"
curl -X POST "https://api.elevenlabs.io/v1/text-to-speech/JBFqnCBsd6RMkjVDRZzb?output_format=mp3_44100_128" \
  -H "xi-api-key: $ELEVENLABS_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "text": "The first move is what sets everything in motion.",
    "model_id": "eleven_v4"
  }' \
  --output output.mp3
```

Run the script, then open `output.mp3`. The CLI and cURL tabs make the same request from the terminal; the CLI needs the [ElevenLabs CLI](/docs/eleven-api/quickstart) installed.

The [ElevenAPI quickstart](/docs/eleven-api/quickstart) covers the same request in more detail, including the command to run the script in each language, CLI setup and playing audio through your speakers.

## What can I build with ElevenAgents?

ElevenAgents combines speech recognition, an LLM of your choice, text to speech and turn-taking into a single voice agent that you configure in the dashboard or through the SDKs. To skip choosing those components, select a [Realtime model](/docs/eleven-agents/customization/realtime-models) and ElevenLabs manages them for you.

* **Customer support**: answer questions from your own documentation by attaching a [knowledge base](/docs/eleven-agents/customization/knowledge-base) to the agent.
* **Phone lines**: connect a Twilio number with the [native integration](/docs/eleven-agents/phone-numbers/twilio-integration/native-integration) to handle inbound and outbound calls, or bring your existing phone system over SIP trunking.
* **Outbound campaigns**: place many outbound calls at once with [batch calling](/docs/eleven-agents/phone-numbers/batch-calls).
* **Websites and apps**: embed an agent that handles both voice and text with the [widget](/docs/eleven-agents/customization/widget).

The [ElevenAgents quickstart](/docs/eleven-agents/quickstart) builds a first agent end to end.

## Which model should I use?

Start from your use case. Each model ID below is the value to pass as `model_id` in API requests. Realtime models are the exception: set them as `realtime_model` on an [ElevenAgents agent](/docs/eleven-agents/customization/realtime-models), or as the session `model` in the [Realtime API](/docs/eleven-agents/guides/openai-realtime-compatibility).

| Use case                           | Recommended model       | Model ID                  | Why                                                                                                                                                                                                          |
| ---------------------------------- | ----------------------- | ------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Voice agents, natural conversation | Eleven Realtime v1 Mini | `eleven_realtime_v1_mini` | A complete voice agent from one model ID: speech recognition, turn-taking, LLM and voice, tuned to work as one system. Suited to AI assistants, tutors and interactive characters.                           |
| Voice agents, complex tasks        | Eleven Realtime v1 Max  | `eleven_realtime_v1_max`  | Reasons before it responds, for long or complex instructions and multi-step tool calls. Suited to customer support, lead qualification and multi-step workflows.                                             |
| Real-time text to speech           | Eleven v4 Turbo         | `eleven_v4_turbo`         | Median latency of \~100ms† with the most expressive real-time delivery. Use it when you build your own voice agent pipeline. `eleven_flash_v2_5` has a similar median latency.                               |
| Expressive or long-form narration  | Eleven v4               | `eleven_v4`               | The most expressive model, suited to audiobooks and character voiceovers. Up to 100,000 characters (\~100 minutes of audio) per request. For the most stable long-form output, use `eleven_multilingual_v2`. |
| Multilingual content               | Eleven v4               | `eleven_v4`               | 90+ languages with consistent voice quality across language switches. `eleven_v4_turbo` covers the same languages in real time.                                                                              |
| Lowest cost                        | Eleven Flash v2.5       | `eleven_flash_v2_5`       | 50% lower price per character for API generations, 32 languages, and up to 40,000 characters per request.                                                                                                    |
| Speech to text, batch              | Scribe v3               | `scribe_v3`               | Our most accurate transcription model, in 90+ languages with word-level timestamps, speaker diarization for up to 32 speakers, and keyterm prompting. Use `scribe_v2_medical` for clinical audio.            |
| Speech to text, realtime           | Scribe v3 Live          | `scribe_v3_live`          | Our most accurate real-time transcription model, in 90+ languages, with turn prediction to commit transcripts when the speaker finishes.                                                                     |

See [Choosing the right model](/docs/eleven-api/choosing-the-right-model) for more use cases and the [models reference](/docs/overview/models) for full specifications.

#### [Eleven v4](/docs/overview/models#eleven-v4)

Our most emotive, high quality speech synthesis model

Exceptional voice cloning capabilities

90+ languages supported

100,000 character limit

Support for natural multi-speaker dialogue

#### [Eleven v4 Turbo](/docs/overview/models#eleven-v4-turbo)

Our most emotive, real-time speech synthesis model

Ultra-low latency (median latency of \~100ms†)

Exceptional voice cloning capabilities

90+ languages supported

Audio tags for fine-grained control

#### [Eleven v3](/docs/overview/models#eleven-v3)

Our emotionally rich, expressive speech synthesis model

Dramatic delivery and performance

70+ languages supported

5,000 character limit

Support for natural multi-speaker dialogue

#### [Eleven v3 Conversational](/docs/overview/models#eleven-v3-conversational)

Our expressive, realtime speech synthesis model

Low latency (\~165ms†)

Dramatic delivery and performance

70+ languages supported

Audio tags for fine-grained control

#### [Eleven Multilingual v2](/docs/overview/models#multilingual-v2)

Lifelike, consistent quality speech synthesis model

Natural-sounding output

29 languages supported

10,000 character limit

Most stable on long-form generations

#### [Eleven Flash v2.5](/docs/overview/models#flash-v25)

Our fast, affordable speech synthesis model

Ultra-low latency (\~100ms†)

32 languages supported

40,000 character limit

Faster model, 50% lower price per character for API generations

#### [Scribe v3](/docs/overview/models#scribe-v3)

Our most accurate speech recognition model for recorded audio

27% fewer word errors than Scribe v2 on FLEURS

Speaker diarization, up to 32 speakers

Speaker names inferred from the conversation

Numbers as digits or words

Secondary languages for mixed-language audio

Keyterm prompting, up to 1,000 terms

Entity detection and transcript editing

Precise word-level timestamps

#### [Scribe v3 Live](/docs/overview/models#scribe-v3-live)

Our most accurate real-time speech recognition model

44% lower semantic WER than Scribe v2 Realtime on FLEURS

Turn prediction from conversation context

Multilingual mode for mid-sentence language switches

Keyterm library, up to 10,000 terms

Entity detection and transcript editing

Precise word-level timestamps

Entity detection, 65 entity types

Entity redaction

Transcript editing with natural-language instructions

#### [Scribe v2 Medical](/docs/overview/models#scribe-v2-medical)

Speech recognition fine-tuned for clinical audio

35% fewer transcription errors on clinical audio than Scribe v2

Same accuracy on everyday speech as Scribe v2

Same features, languages, pricing, and API as Scribe v2

#### [Scribe v3 Live Medical](/docs/overview/models#scribe-v3-live-medical)

Real-time speech recognition for healthcare voice agents

Available in ElevenAgents only

Built for patient, member and provider calls

Support for 90+ languages

Turn prediction from conversation context

ASR keywords for provider, clinic and drug names

#### [Eleven Realtime v1 Mini](/docs/overview/models#eleven-realtime)

Our Realtime model for fast, natural conversation

Complete voice agent with speech recognition, turn-taking, LLM, and voice, tuned as one
system

Optimized for speed and natural conversational flow

Natural turn-taking and interruption handling

90+ languages supported

Available in ElevenAgents and via the OpenAI-compatible Realtime API

#### [Eleven Realtime v1 Max](/docs/overview/models#eleven-realtime)

Our Realtime model for complex tasks

Complete voice agent with speech recognition, turn-taking, LLM, and voice, tuned as one
system

Optimized for precise, thoughtful responses across multi-step tasks

Tool calling for lookups and actions during a conversation

90+ languages supported

Available in ElevenAgents and via the OpenAI-compatible Realtime API

[Explore all](/docs/overview/models)

† Median, excluding application & network latency. See [how latency is measured](/docs/eleven-api/concepts/latency-methodology).

## Browse by capability

Text to Speech

Convert text into lifelike speech

Speech to Text

Transcribe spoken audio into text

Realtime

Build voice agents from a single model

Music

Generate music from text

Text to Dialogue

Create natural-sounding dialogue from text

Image & Video

Generate images and videos from text

Voice changer

Modify and transform voices

Voice isolator

Isolate voices from background noise

Dubbing

Dub audio and videos seamlessly

Lipsync

Sync speakers' lips to original or replacement audio

Sound effects

Create cinematic sound effects

Voices

Clone and design custom voices

Voice Remixing

Transform and enhance existing voices

Forced Alignment

Align text to audio

Speech Engine

Add voice to anything

ElevenAgents

Deploy intelligent voice agents

Private deployments

Run ElevenLabs in your own cloud
