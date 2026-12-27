# openai-whisper — load_model transcribe timestamps language python

- Category: IDE_LLM_Agents_Audio_Vision
- Library ID: /openai/whisper
- Source: Context7 MCP

### Basic transcription with whisper.load_model and model.transcribe

Source: https://github.com/openai/whisper

Loads the 'turbo' model and transcribes 'audio.mp3', printing the full text and per-segment timestamps. Language is auto-detected from the first 30 seconds unless overridden.

```python
import whisper

model = whisper.load_model("turbo")
result = model.transcribe("audio.mp3")
print(result["text"])
for seg in result["segments"]:
    print(f"[{seg['start']:.2f} -> {seg['end']:.2f}] {seg['text']}")
```

--------------------------------

### transcribe

Source: https://github.com/openai/whisper

Transcribes audio using the Whisper model. Language is auto-detected from the first 30 seconds unless specified, and fp16 is used by default on GPU. Temperature fallback adjusts decoding options, and warnings are emitted for certain configurations.

```APIDOC
## transcribe

### Description
Transcribes audio using the Whisper model. Language is auto-detected from the first 30 seconds unless specified, and fp16 is used by default on GPU. Temperature fallback adjusts decoding options, and warnings are emitted for certain configurations.

### Method
Not applicable (Python method)

### Endpoint
`model.transcribe(audio, **decode_options)`

### Parameters
#### Path Parameters
None

#### Query Parameters
None

#### Request Body
- **audio** (str or ndarray) - Required - Path to audio file or audio array
- **task** (str) - Optional - Task type: "transcribe" or "translate"
- **language** (str) - Optional - Language code; if None, auto-detected
- **temperature** (float or list) - Optional - Sampling temperature; fallback behavior applies
- **beam_size** (int) - Optional - Beam size for decoding
- **best_of** (int) - Optional - Number of candidates when temperature > 0
- **condition_on_previous_text** (bool) - Optional - Whether to condition on previous text
- **initial_prompt** (str) - Optional - Initial prompt for decoding
- **word_timestamps** (bool) - Optional - Whether to include word-level timestamps
- **fp16** (bool) - Optional - Whether to use fp16; defaults to True, downgraded to fp32 on CPU
- **clip_timestamps** (str) - Optional - Comma-separated timestamps for clipping
- **verbose** (bool) - Optional - Whether to print progress

### Response
#### Success Response (200)
- **text** (str) - Full transcribed text
- **segments** (list) - List of segment objects with start, end, and text

### Request Example
```python
import whisper

model = whisper.load_model("turbo")
result = model.transcribe("audio.mp3")
print(result["text"])
for seg in result["segments"]:
    print(f"[{seg['start']:.2f} -> {seg['end']:.2f}] {seg['text']}")
```

### Request Example (advanced)
```python
import whisper

model = whisper.load_model("medium")

try:
    result = model.transcribe(
        "japanese.wav",
        task="translate",
        language="ja",
        temperature=0.0,
        beam_size=5,
        condition_on_previous_text=False,
        initial_prompt="Umi, 海岸, 津波",
        word_timestamps=True,
        fp16=False,
        clip_timestamps="0,30,60,90",
        verbose=False,
    )
except ValueError as e:
    print(e)  # e.g. beam_size and best_of can't be given together
```

### Error Handling
- **RuntimeError** - from `load_audio` (bad file)
- **ValueError** - from invalid `DecodingOptions` combinations propagated through `model.decode`
- **KeyError** - for unknown language in the tokenizer path
```

--------------------------------

### Advanced transcription options with error handling

Source: https://github.com/openai/whisper

Transcribes a Japanese file with translation to English, using beam search, word timestamps, and fp16 disabled. Catches ValueError for invalid option combinations, e.g., beam_size and best_of together.

```python
import whisper

model = whisper.load_model("medium")

try:
    result = model.transcribe(
        "japanese.wav",
        task="translate",
        language="ja",
        temperature=0.0,
        beam_size=5,
        condition_on_previous_text=False,
        initial_prompt="Umi, 海岸, 津波",
        word_timestamps=True,
        fp16=False,
        clip_timestamps="0,30,60,90",
        verbose=False,
    )
except ValueError as e:
    print(e)  # e.g. beam_size and best_of can't be given together
```

--------------------------------

### model.transcribe

Source: https://github.com/openai/whisper

Transcribes an audio file using the model. Forwards decoding options and supports word timestamps via the word_timestamps parameter.

```APIDOC
## model.transcribe

### Description
Transcribes an audio file using the model. Forwards decoding options and supports word timestamps via the word_timestamps parameter.

### Method
Function call

### Parameters
- **audio** (string) - Required - Path to audio file
- **language** (string) - Optional - Language code
- **condition_on_previous_text** (bool) - Optional - Whether to condition on previous text
- **word_timestamps** (bool) - Optional - Enable word-level timestamps
- ****decode_options** - Optional - Additional decoding options forwarded to decode

### Response
Returns a transcription result object.

### Request Example
```python
out = model.transcribe("speech.mp3", language="en", condition_on_previous_text=False)
```
```

--------------------------------

### Whisper decode with DecodingOptions and transcribe

Source: https://github.com/openai/whisper

Shows how to use whisper.decode with a DecodingOptions object, pass the same fields as kwargs, and forward decode options via model.transcribe. Requires a loaded model and mel spectrogram. The options include task, language, beam_size, patience, length_penalty, without_timestamps, fp16, suppress_tokens, and max_initial_timestamp.

```python
import whisper
from whisper.decoding import DecodingOptions

model = whisper.load_model("large-v3", device="cuda", in_memory=True)

# options object
opts = DecodingOptions(
    task="translate", language="ja", beam_size=5, patience=2.0,
    length_penalty=0.4, without_timestamps=False, fp16=True,
    suppress_tokens="-1,6,7", max_initial_timestamp=2.0,
)
result = whisper.decode(model, mel, opts)

# same fields via kwargs
result = whisper.decode(model, mel, task="translate", beam_size=5, fp16=False)

# transcribe forwards **decode_options
out = model.transcribe("speech.mp3", language="en", condition_on_previous_text=False)
```
