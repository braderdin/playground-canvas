# faster-whisper — transcribe vad_filter timestamps model size

- Category: Audio_STT_TTS_FFmpeg
- Library ID: /systran/faster-whisper
- Source: Context7 MCP

### WhisperModel.transcribe

Source: https://github.com/systran/faster-whisper

Transcribes audio using the Whisper model. Returns a tuple containing a generator over transcribed segments and a TranscriptionInfo instance. Raises ValueError when prompt plus max_new_tokens exceeds the model's max_length.

```APIDOC
## WhisperModel.transcribe

### Description
Transcribes audio using the Whisper model. Returns a tuple containing a generator over transcribed segments and a TranscriptionInfo instance. Raises ValueError when prompt plus max_new_tokens exceeds the model's max_length.

### Method
Not applicable (Python method)

### Parameters
#### Parameters
- **suppress_tokens** (Optional[List[int]]) - Optional - List of token IDs to suppress. -1 will suppress a default set of symbols as defined in `tokenizer.non_speech_tokens()`.
- **without_timestamps** (bool) - Optional - Only sample text tokens.
- **max_initial_timestamp** (float) - Optional - The initial timestamp cannot be later than this.
- **word_timestamps** (bool) - Optional - Extract word-level timestamps using the cross-attention pattern and dynamic time warping, and include the timestamps for each word in each segment.
- **prepend_punctuations** (str) - Optional - If word_timestamps is True, merge these punctuation symbols with the next word.
- **append_punctuations** (str) - Optional - If word_timestamps is True, merge these punctuation symbols with the previous word.
- **multilingual** (bool) - Optional - Perform language detection on every segment.
- **vad_filter** (bool) - Optional - Enable the voice activity detection (VAD) to filter out parts of the audio without speech. This step is using the Silero VAD model <https://github.com/snakers4/silero-vad>.
- **vad_parameters** (Optional[Union[dict, VadOptions]]) - Optional - Dictionary of Silero VAD parameters or VadOptions class (see available parameters and default values in the class `VadOptions`).
- **max_new_tokens** (Optional[int]) - Optional - Maximum number of new tokens to generate per-chunk. If not set, the maximum will be set by the default max_length.
- **chunk_length** (Optional[int]) - Optional - The length of audio segments in seconds. If it is not None, it will overwrite the default chunk_length of the FeatureExtractor. Note: primarily intended for models that specify a particular chunk length for inference, such as Distil models.
- **clip_timestamps** (Union[str, List[float]]) - Optional - Comma-separated list start,end,start,end,... timestamps (in seconds) of clips to process. The last end timestamp defaults to the end of the file. vad_filter will be ignored if clip_timestamps is used.
- **hallucination_silence_threshold** (Optional[float]) - Optional - When word_timestamps is True, skip silent periods longer than this threshold (in seconds) when a possible hallucination is detected.
- **hotwords** (Optional[str]) - Optional - Hotwords/hint phrases to provide the model with. Has no effect if prefix is not None.
- **language_detection_threshold** (float) - Optional - If the maximum probability of the language tokens is higher than this value, the language is detected.
- **language_detection_segments** (int) - Optional - Number of segments to consider for the language detection.

### Response
#### Success Response
Returns a tuple with: a generator over transcribed segments, and an instance of TranscriptionInfo. The segments are `Segment` objects; when `word_timestamps=True`, each segment carries `words` (a list of `Word`).

#### Error Handling
Raises `ValueError` when the prompt plus `max_new_tokens` exceeds the model's `max_length` of 448 (from `generate_with_fallback`); logs warnings (no exception) when a language or `multilingual` flag is incompatible with an English-only model. See [errors.md](../errors.md).

### Request Example
```python
from faster_whisper import WhisperModel

model = WhisperModel("base", device="cpu", compute_type="int8")
segments, info = model.transcribe("audio.flac", beam_size=5, word_timestamps=True)
for segment in segments:
    print("[%.2fs -> %.2fs] %s" % (segment.start, segment.end, segment.text))
    for word in segment.words:
        print("  %s: %.2fs -> %.2fs (p=%.2f)" % (word.word, word.start, word.end, word.probability))
```

### Request Example
```python
from faster_whisper import WhisperModel

model = WhisperModel("small.en")
try:
    segments, info = model.transcribe(
        "noisy.wav",
        temperature=[0.0, 0.4, 0.8, 1.0],  # retry with higher temperatures on failure
        vad_filter=True,
        vad_parameters=dict(min_silence_duration_ms=500),
        condition_on_previous_text=False,
        max_new_tokens=200,
    )
    transcript = " ".join(s.text for s in segments)  # run in a for loop / list()
except ValueError as exc:
    # Raised e.g. when prompt tokens + max_new_tokens exceed the model max_length (448)
    print("Transcription failed:", exc)
```
```

--------------------------------

### WhisperModel.transcribe

Source: https://github.com/systran/faster-whisper

| `suppress_tokens` | `Optional[List[int]]` | no | `[-1]` | List of token IDs to suppress. -1 will suppress a default set of symbols as defined in `tokenizer.non_speech_tokens()`. |
| `without_timestamps` | `bool` | no | `False` | Only sample text tokens. |
| `max_initial_timestamp` | `float` | no | `1.0` | The initial timestamp cannot be later than this. |
| `word_timestamps` | `bool` | no | `False` | Extract word-level timestamps using the cross-attention pattern and dynamic time warping, and include the timestamps for each word in each segment. |
| `prepend_punctuations` | `str` | no | `"'“¿([{-` | If word_timestamps is True, merge these punctuation symbols with the next word. |
| `append_punctuations` | `str` | no | `"'.。,，!！?？:：”)]}、` | If word_timestamps is True, merge these punctuation symbols with the previous word. |
| `multilingual` | `bool` | no | `False` | Perform language detection on every segment. |
| `vad_filter` | `bool` | no | `False` | Enable the voice activity detection (VAD) to filter out parts of the audio without speech. This step is using the Silero VAD model <https://github.com/snakers4/silero-vad>. |
| `vad_parameters` | `Optional[Union[dict, VadOptions]]` | no | `None` | Dictionary of Silero VAD parameters or VadOptions class (see available parameters and default values in the class `VadOptions`). |
| `max_new_tokens` | `Optional[int]` | no | `None` | Maximum number of new tokens to generate per-chunk. If not set, the maximum will be set by the default max_length. |
| `chunk_length` | `Optional[int]` | no | `None` | The length of audio segments in seconds. If it is not None, it will overwrite the default chunk_length of the FeatureExtractor. Note: primarily intended for models that specify a particular chunk length for inference, such as Distil models. |
| `clip_timestamps` | `Union[str, List[float]]` | no | `"0"` | Comma-separated list start,end,start,end,... timestamps (in seconds) of clips to process. The last end timestamp defaults to the end of the file. vad_filter will be ignored if clip_timestamps is used. |
| `hallucination_silence_threshold` | `Optional[float]` | no | `None` | When word_timestamps is True, skip silent periods longer than this threshold (in seconds) when a possible hallucination is detected. |
| `hotwords` | `Optional[str]` | no | `None` | Hotwords/hint phrases to provide the model with. Has no effect if prefix is not None. |
| `language_detection_threshold` | `float` | no | `0.5` | If the maximum probability of the language tokens is higher than this value, the language is detected. |
| `language_detection_segments` | `int` | no | `1` | Number of segments to consider for the language detection. |

--------------------------------

### Guide: VAD filtering > Enabling the filter

Source: https://github.com/systran/faster-whisper

- In `WhisperModel.transcribe` the filter is **disabled by default**
  (`vad_filter: bool = False`).
- In `BatchedInferencePipeline.transcribe` the filter is **enabled by default**
  (`vad_filter: bool = True`).

When the filter is on, `TranscriptionInfo.duration_after_vad` reports the duration of
the audio after filtering; the logger (`faster_whisper`, INFO level) prints how much
audio "VAD filter removed". The default behavior is conservative and only removes
silence longer than 2 seconds.

--------------------------------

### Guide: VAD filtering > Interaction with other options

Source: https://github.com/systran/faster-whisper

- `clip_timestamps` overrides VAD: when explicit clips are provided,
  "vad_filter will be ignored if clip_timestamps is used".
- If the audio is shorter than `chunk_length` and neither VAD nor clips are active, the
  whole file is used as a single clip; otherwise the batched pipeline raises
  `RuntimeError("No clip timestamps found. Set 'vad_filter' to True or provide
  'clip_timestamps'.")` — see [errors.md](../errors.md).
- With `word_timestamps=True`, segment and word timestamps are mapped back to the
  original (unfiltered) timeline via `restore_speech_timestamps` /
  `SpeechTimestampsMap`, so timestamps remain correct relative to the input file.

--------------------------------

### Enable VAD filter in WhisperModel.transcribe

Source: https://github.com/systran/faster-whisper

Enables Silero VAD filtering during transcription. The filter is disabled by default in WhisperModel.transcribe (vad_filter=False). When enabled, TranscriptionInfo.duration_after_vad reports the filtered duration and the logger prints how much audio was removed.

```python
from faster_whisper import WhisperModel

model = WhisperModel("small")
segments, _ = model.transcribe("audio.mp3", vad_filter=True)
```
