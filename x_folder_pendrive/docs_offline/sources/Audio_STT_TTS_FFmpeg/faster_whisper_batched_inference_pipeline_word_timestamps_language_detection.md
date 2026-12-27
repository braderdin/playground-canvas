# faster-whisper — batched inference pipeline word timestamps language detection

- Category: Audio_STT_TTS_FFmpeg
- Library ID: /systran/faster-whisper
- Source: Context7 MCP

### BatchedInferencePipeline.transcribe

Source: https://github.com/systran/faster-whisper

Transcribes audio using batched inference. Accepts an audio file path, file-like object, or waveform, and returns a generator of segments and transcription info.

```APIDOC
## BatchedInferencePipeline.transcribe

### Description
Transcribes audio using batched inference. Accepts an audio file path, file-like object, or waveform, and returns a generator of segments and transcription info.

### Parameters
#### Path Parameters
None

#### Query Parameters
None

#### Request Body
- `audio` (Union[str, BinaryIO, np.ndarray]) - Required - Path to the input file (or a file-like object), or the audio waveform.
- `language` (Optional[str]) - Optional - The language spoken in the audio. It should be a language code such as "en" or "fr". If not set, the language will be detected in the first 30 seconds of audio.
- `task` (str) - Optional - Task to execute (transcribe or translate). Default: `"transcribe"`
- `log_progress` (bool) - Optional - Whether to show progress bar or not. Default: `False`
- `beam_size` (int) - Optional - Beam size to use for decoding. Default: `5`
- `best_of` (int) - Optional - Number of candidates when sampling with non-zero temperature. Default: `5`
- `patience` (float) - Optional - Beam search patience factor. Default: `1`
- `length_penalty` (float) - Optional - Exponential length penalty constant. Default: `1`
- `repetition_penalty` (float) - Optional - Penalty applied to the score of previously generated tokens (set > 1 to penalize). Default: `1`
- `no_repeat_ngram_size` (int) - Optional - Prevent repetitions of ngrams with this size (set 0 to disable). Default: `0`
- `temperature` (Union[float, List[float], Tuple[float, ...]]) - Optional - Temperature for sampling. If a list or tuple is passed, only the first value is used. Default: `[0.0, 0.2, 0.4, 0.6, 0.8, 1.0]`
- `initial_prompt` (Optional[str]) - Optional - Optional text string to provide as a prompt for each window. Default: `None`
- `suppress_blank` (bool) - Optional - Suppress blank outputs at the beginning of the sampling. Default: `True`
- `suppress_tokens` (Optional[List[int]]) - Optional - List of token IDs to suppress. -1 will suppress a default set of symbols as defined in `tokenizer.non_speech_tokens()`. Default: `[-1]`
- `without_timestamps` (bool) - Optional - Only sample text tokens. Default: `True`
- `word_timestamps` (bool) - Optional - Extract word-level timestamps using the cross-attention pattern and dynamic time warping, and include the timestamps for each word in each segment. Default: `False`
- `prepend_punctuations` (str) - Optional - If word_timestamps is True, merge these punctuation symbols with the next word. Default: `"'“¿([{-`
- `append_punctuations` (str) - Optional - If word_timestamps is True, merge these punctuation symbols with the previous word. Default: `"'.。,，!！?？:：”)]}、`
- `multilingual` (bool) - Optional - Perform language detection on every segment. Default: `False`
- `vad_filter` (bool) - Optional - Enable the voice activity detection (VAD) to filter out parts of the audio without speech. This step is using the Silero VAD model <https://github.com/snakers4/silero-vad>. Note: enabled by default for batched transcription. Default: `True`
- `vad_parameters` (Optional[Union[dict, VadOptions]]) - Optional - Dictionary of Silero VAD parameters or VadOptions class. When `None`, defaults to `VadOptions(max_speech_duration_s=chunk_length, min_silence_duration_ms=160)`. A dict may not contain the key `max_speech_duration_s`, which is always set from `chunk_length`. Default: `None`
- `max_new_tokens` (Optional[int]) - Optional - Maximum number of new tokens to generate per-chunk. If not set, the maximum will be set by the default max_length. Default: `None`
- `chunk_length` (Optional[int]) - Optional - The length of audio segments. If it is not None, it will overwrite the default chunk_length of the FeatureExtractor. Primarily intended for models that specify a particular chunk length for inference, such as Distil models. Default: `None`
- `clip_timestamps` (Optional[List[dict]]) - Optional - Optionally provide list of dictionaries each containing "start" and "end" keys (in seconds) that specify the start and end of the voiced region within `chunk_length` boundary. vad_filter will be ignored if clip_timestamps is used. Default: `None`
- `batch_size` (int) - Optional - The maximum number of parallel requests to model for decoding. Default: `8`
- `hotwords` (Optional[str]) - Optional - Hotwords/hint phrases to the model. Has no effect if prefix is not None. Default: `None`
- `language_detection_threshold` (float) - Optional - If the maximum probability of the language tokens is higher than this value, the language is detected. Default: `0.5`
- `language_detection_segments` (int) - Optional - Number of segments to consider for the language detection. Default: `1`
- `compression_ratio_threshold`, `log_prob_threshold`, `no_speech_threshold`, `condition_on_previous_text`, `prompt_reset_on_temperature`, `prefix`, `max_initial_timestamp`, `hallucination_silence_threshold` - Optional - Unused arguments, accepted for API compatibility with `WhisperModel.transcribe` (see the source docstring: "Unused Arguments"). `condition_on_previous_text` is forced to `False` and `max_initial_timestamp` to `0.0` in the resulting `TranscriptionOptions`; `hallucination_silence_threshold` is forced to `None`.

### Response
#### Success Response
Returns: "A tuple with: a generator over transcribed segments, and an instance of TranscriptionInfo."
```

--------------------------------

### word_timestamps triggers add_word_timestamps; initial_prompt seeds the prompt for every batch chunk

Source: https://github.com/systran/faster-whisper/blob/master/faster_whisper/transcribe.py

In forward(), when options.word_timestamps is True, word-level timestamps are added to each subsegment via the model's dynamic-time-warping method; in generate_segment_batched(), options.initial_prompt is tokenizer-encoded and used as previous_tokens so the prompt is fed to every chunk decoded in the batch.

```python
        if options.word_timestamps:
            self.last_speech_timestamp = self.model.add_word_timestamps(
                segmented_outputs,
                tokenizer,
                encoder_output,
                segment_sizes,
                options.prepend_punctuations,
                options.append_punctuations,
                self.last_speech_timestamp,
            )
        # ...
        prompt = self.model.get_prompt(
            tokenizer,
            previous_tokens=(
                tokenizer.encode(options.initial_prompt)
                if options.initial_prompt is not None
                else []
            ),
            without_timestamps=options.without_timestamps,
            hotwords=options.hotwords,
        )
```

--------------------------------

### Major features

Source: https://github.com/systran/faster-whisper

## Major features

- **Batched transcription** — `BatchedInferencePipeline.transcribe` is a drop-in
  replacement for `WhisperModel.transcribe` that processes up to `batch_size` chunks in
  parallel. See [api-reference/batched-inference-pipeline.md](api-reference/batched-inference-pipeline.md).
- **VAD filtering** — the Silero VAD model removes non-speech audio before transcription
  (`vad_filter=True`; enabled by default in batched mode). See
  [guides/vad-filter.md](guides/vad-filter.md) and
  [api-reference/vad.md](api-reference/vad.md).
- **Word-level timestamps** — `word_timestamps=True` extracts word timings using
  cross-attention and dynamic time warping. See [guides/word-timestamps.md](guides/word-timestamps.md).
- **Language detection** — `WhisperModel.detect_language()` and automatic detection in
  `transcribe()`; language detection can be performed per segment with `multilingual=True`.
- **Distil-Whisper support** — distil checkpoints (`distil-small.en`, `distil-medium.en`,
  `distil-large-v2`, `distil-large-v3`, `distil-large-v3.5`) load like any other model.
- **Model conversion** — convert OpenAI/Transformers Whisper models to CTranslate2 format
  with `ct2-transformers-converter` (see the repository README, "Model conversion").

--------------------------------

### BatchedInferencePipeline > BatchedInferencePipeline.forward

Source: https://github.com/systran/faster-whisper

Description: Runs the batched pipeline for one batch of features: calls
`generate_segment_batched`, splits each chunk's decoded tokens into subsegments
(`_split_segments_by_timestamps`), decodes text, computes compression ratios, and — when
`options.word_timestamps` is set — applies `add_word_timestamps`. Returns a list of
segment dictionaries per chunk.

--------------------------------

### BatchedInferencePipeline.forward

Source: https://github.com/systran/faster-whisper

Runs the batched pipeline for one batch of features: calls generate_segment_batched, splits each chunk's decoded tokens into subsegments, decodes text, computes compression ratios, and applies word timestamps when options.word_timestamps is set. Returns a list of segment dictionaries per chunk.

```APIDOC
## BatchedInferencePipeline.forward

### Description
Runs the batched pipeline for one batch of features: calls generate_segment_batched, splits each chunk's decoded tokens into subsegments, decodes text, computes compression ratios, and applies word timestamps when options.word_timestamps is set. Returns a list of segment dictionaries per chunk.

### Method
Not specified (Python method)

### Endpoint
Not applicable (Python SDK)

### Parameters
#### Path Parameters
None

#### Query Parameters
None

#### Request Body
- **features** (object) - Required - Input features for the batch.
- **tokenizer** (object) - Required - Tokenizer used for decoding.
- **chunks_metadata** (list) - Required - Metadata for each chunk.
- **options** (object) - Required - Options for transcription, including word_timestamps.

### Response
#### Success Response
- **segments** (list) - List of segment dictionaries per chunk.

### Signature
```python
def forward(self, features, tokenizer, chunks_metadata, options):
```
```
