# pydub — AudioSegment split silence export concat volume

- Category: IDE_LLM_Agents_Audio_Vision
- Library ID: /jiaaro/pydub
- Source: Context7 MCP

### split_on_silence(audio_segment, min_silence_len=1000, silence_thresh=-16, keep_silence=100, seek_step=1)

Source: https://github.com/jiaaro/pydub

Returns list of audio segments from splitting audio_segment on silent sections. Splitting is based on detect_nonsilent ranges expanded by keep_silence on both sides; overlapping expansions are cut at the midpoint so adjacent chunks do not share audio. Chunk boundaries are clamped to [0, len(audio_segment)] with max(start, 0) / min(end, len).

```APIDOC
## split_on_silence(audio_segment, min_silence_len=1000, silence_thresh=-16, keep_silence=100, seek_step=1)

### Description
Returns list of audio segments from splitting audio_segment on silent sections. Splitting is based on detect_nonsilent ranges expanded by keep_silence on both sides; overlapping expansions are cut at the midpoint so adjacent chunks do not share audio. Chunk boundaries are clamped to [0, len(audio_segment)] with max(start, 0) / min(end, len).

### Parameters
- **audio_segment** (AudioSegment) - Required - Segment to split.
- **min_silence_len** (int) - Optional, default=1000 - Minimum silence length (ms) that triggers a split.
- **silence_thresh** (float) - Optional, default=-16 - Silence threshold in dBFS.
- **keep_silence** (int / bool) - Optional, default=100 - Silence to keep on each side (ms). True keeps all silence, False keeps none.
- **seek_step** (int) - Optional, default=1 - Window step during detection (ms).

### Returns
- **list[AudioSegment]** - one segment per non-silent region

### Request Example
```python
from pydub.silence import split_on_silence

phrases = split_on_silence(recording, min_silence_len=700, silence_thresh=-40,
                           keep_silence=150)
for i, phrase in enumerate(phrases):
    phrase.export(f"phrase_{i}.wav", format="wav")

# keep all surrounding silence (or none)
loose = split_on_silence(recording, keep_silence=True)
tight = split_on_silence(recording, keep_silence=False)
```
```

--------------------------------

### AudioSegment operators and raw audio construction

Source: https://github.com/jiaaro/pydub/blob/master/API.markdown

AudioSegment objects are immutable and support operators like addition for volume, concatenation, repetition, slicing, and length. The advanced usage shows constructing an AudioSegment from raw bytes with sample width, frame rate, and channels.

```python
from pydub import AudioSegment
sound1 = AudioSegment.from_file("/path/to/sound.wav", format="wav")
sound2 = AudioSegment.from_file("/path/to/another_sound.wav", format="wav")

# sound1 6 dB louder, then 3.5 dB quieter
louder = sound1 + 6
quieter = sound1 - 3.5

# sound1, with sound2 appended
combined = sound1 + sound2

# sound1 repeated 3 times
repeated = sound1 * 3

# duration
duration_in_milliseconds = len(sound1)

# first 5 seconds of sound1
beginning = sound1[:5000]

# last 5 seconds of sound1
end = sound1[-5000:]

# split sound1 in 5-second slices
slices = sound1[::5000]

# Advanced usage, if you have raw audio data:
sound = AudioSegment(
    # raw audio data (bytes)
    data=b'…',

    # 2 byte (16 bit) samples
    sample_width=2,

    # 44.1 kHz frame rate
    frame_rate=44100,

    # stereo
    channels=2
)
```

--------------------------------

### split_on_silence

Source: https://github.com/jiaaro/pydub

## `split_on_silence`

```python
def split_on_silence(audio_segment, min_silence_len=1000, silence_thresh=-16, keep_silence=100,
                     seek_step=1):
    """
    Returns list of audio segments from splitting audio_segment on silent sections

    audio_segment - original pydub.AudioSegment() object

    min_silence_len - (in ms) minimum length of a silence to be used for
        a split. default: 1000ms

    silence_thresh - (in dBFS) anything quieter than this will be
        considered silence. default: -16dBFS

    keep_silence - (in ms or True/False) leave some silence at the beginning
        and end of the chunks. Keeps the sound from sounding like it
        is abruptly cut off.
        When the length of the silence is less than the keep_silence duration
        it is split evenly between the preceding and following non-silent
        segments.
        If True is specified, all the silence is kept, if False none is kept.
        default: 100ms

    seek_step - step size for interating over the segment in ms
    """
```

Source: `pydub/silence.py:112-164`.

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| `audio_segment` | `AudioSegment` | yes | — | Segment to split. |
| `min_silence_len` | `int` | no | `1000` | Minimum silence length (ms) that triggers a split. |
| `silence_thresh` | `float` | no | `-16` | Silence threshold in dBFS. |
| `keep_silence` | `int` / `bool` | no | `100` | Silence to keep on each side (ms). `True` keeps all silence, `False` keeps none. |
| `seek_step` | `int` | no | `1` | Window step during detection (ms). |

Splitting is based on `detect_nonsilent` ranges expanded by `keep_silence` on both sides; overlapping expansions are cut at the midpoint so adjacent chunks do not share audio. Chunk boundaries are clamped to `[0, len(audio_segment)]` with `max(start, 0)` / `min(end, len)`.

Returns `list[AudioSegment]` — one segment per non-silent region.

--------------------------------

### API Documentation > AudioSegment()

Source: https://github.com/jiaaro/pydub/blob/master/API.markdown

`AudioSegment` objects are immutable, and support a number of operators.

```python
from pydub import AudioSegment
sound1 = AudioSegment.from_file("/path/to/sound.wav", format="wav")
sound2 = AudioSegment.from_file("/path/to/another_sound.wav", format="wav")

# sound1 6 dB louder, then 3.5 dB quieter
louder = sound1 + 6
quieter = sound1 - 3.5

# sound1, with sound2 appended
combined = sound1 + sound2

# sound1 repeated 3 times
repeated = sound1 * 3

# duration
duration_in_milliseconds = len(sound1)

# first 5 seconds of sound1
beginning = sound1[:5000]

# last 5 seconds of sound1
end = sound1[-5000:]

# split sound1 in 5-second slices
slices = sound1[::5000]

# Advanced usage, if you have raw audio data:
sound = AudioSegment(
    # raw audio data (bytes)
    data=b'…',

    # 2 byte (16 bit) samples
    sample_width=2,

    # 44.1 kHz frame rate
    frame_rate=44100,

    # stereo
    channels=2
)
```

Any operations that combine multiple `AudioSegment` objects in *any* way will first ensure that they have the same number of channels, frame rate, sample rate, bit depth, etc. When these things do not match, the lower quality sound is modified to match the quality of the higher quality sound so that quality is not lost: mono is converted to stereo, bit depth and frame rate/sample rate are increased as needed. If you do not want this behavior, you may explicitly reduce the number of channels, bits, etc using the appropriate `AudioSegment` methods.

--------------------------------

### split_on_silence usage example

Source: https://github.com/jiaaro/pydub

Example of splitting a recording into phrases and exporting each as WAV. Also shows keep_silence=True/False to keep all or none of the surrounding silence.

```python
from pydub.silence import split_on_silence

phrases = split_on_silence(recording, min_silence_len=700, silence_thresh=-40,
                           keep_silence=150)
for i, phrase in enumerate(phrases):
    phrase.export(f"phrase_{i}.wav", format="wav")

# keep all surrounding silence (or none)
loose = split_on_silence(recording, keep_silence=True)
tight = split_on_silence(recording, keep_silence=False)
```
