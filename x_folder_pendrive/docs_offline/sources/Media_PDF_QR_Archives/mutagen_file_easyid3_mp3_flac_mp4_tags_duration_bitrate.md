# mutagen — File EasyID3 MP3 FLAC MP4 tags duration bitrate

- Category: Media_PDF_QR_Archives
- Library ID: /quodlibet/mutagen
- Source: Context7 MCP

### StreamInfo class

Source: https://github.com/quodlibet/mutagen/blob/main/docs/api/flac.rst

The StreamInfo class provides information about the audio data in a FLAC file, such as sample rate, channels, bit depth, and duration.

```APIDOC
## StreamInfo class

### Description
FLAC stream information. Contains information about the audio data in the FLAC file. Changes to this object will be rewritten to the file when saved. Unless you are actually changing the audio stream itself, don't change any attributes of this block.

### Attributes
- **min_blocksize** (int) - Minimum audio block size.
- **max_blocksize** (int) - Maximum audio block size.
- **sample_rate** (int) - Audio sample rate in Hz.
- **channels** (int) - Audio channels (1 for mono, 2 for stereo).
- **bits_per_sample** (int) - Bits per sample.
- **total_samples** (int) - Total samples in file.
- **length** (float) - Audio length in seconds.
- **bitrate** (int) - Bitrate in bits per second.

### Methods

#### pprint()
- **Description**: Print stream information.
- **Returns**: A text representation of the stream information.
- **Return type**: text
```

--------------------------------

### Retrieve MP3 file information

Source: https://github.com/quodlibet/mutagen/blob/main/docs/user/gettingstarted.rst

Extracts and prints the length and bitrate of an MP3 file using the mutagen.mp3 module.

```python
from mutagen.mp3 import MP3

audio = MP3("example.mp3")
print(audio.info.length)
print(audio.info.bitrate)
```

--------------------------------

### MP4Info

Source: https://github.com/quodlibet/mutagen/blob/main/docs/api/index.rst

Provides detailed information about an MP4 audio stream, including bitrate, length, channels, sample rate, and codec details.

```APIDOC
## MP4Info

### Description
Provides detailed information about an MP4 audio stream, including bitrate, length, channels, sample rate, and codec details.

### Properties
- **bitrate** (int) - Bitrate in bits per second.
- **length** (float) - Duration in seconds.
- **channels** (int) - Number of audio channels.
- **sample_rate** (int) - Sample rate in Hz.
- **bits_per_sample** (int) - Bits per sample.
- **codec** (string) - Codec identifier.
- **codec_description** (string) - Description of the codec.

### Methods
#### pprint()
- **Returns** - string - A formatted string describing the audio information.
```

--------------------------------

### FLAC StreamInfo: blocksize attributes and md5_signature

Source: https://github.com/quodlibet/mutagen/blob/main/mutagen/flac.py

StreamInfo is the object returned by FLAC.info. Its docstring documents the audio block size as min_blocksize/max_blocksize, and its load() method reads those values as well as the 16-byte md5_signature from the FLAC stream information block.

```python
class StreamInfo(MetadataBlock, mutagen.StreamInfo):
    """StreamInfo()

    FLAC stream information.

    This contains information about the audio data in the FLAC file.
    Unlike most stream information objects in Mutagen, changes to this
    one will rewritten to the file when it is saved. Unless you are
    actually changing the audio stream itself, don't change any
    attributes of this block.

    Attributes:
        min_blocksize (`int`): minimum audio block size
        max_blocksize (`int`): maximum audio block size
        sample_rate (`int`): audio sample rate in Hz
        channels (`int`): audio channels (1 for mono, 2 for stereo)
        bits_per_sample (`int`): bits per sample
        total_samples (`int`): total samples in file
        length (`float`): audio length in seconds
        bitrate (`int`): bitrate in bits per second, as an int
    """

    code = 0
    bitrate = 0
# ...
    def load(self, data):
        self.min_blocksize = int(to_int_be(data.read(2)))
        self.max_blocksize = int(to_int_be(data.read(2)))
        self.min_framesize = int(to_int_be(data.read(3)))
        self.max_framesize = int(to_int_be(data.read(3)))
        # first 16 bits of sample rate
        sample_first = to_int_be(data.read(2))
        # last 4 bits of sample rate, 3 of channels, first 1 of bits/sample
        sample_channels_bps = to_int_be(data.read(1))
        # last 4 of bits/sample, 36 of total samples
        bps_total = to_int_be(data.read(5))

        sample_tail = sample_channels_bps >> 4
        self.sample_rate = int((sample_first << 4) + sample_tail)
        if not self.sample_rate:
            raise error("A sample rate value of 0 is invalid")
        self.channels = int(((sample_channels_bps >> 1) & 7) + 1)
        bps_tail = bps_total >> 36
        bps_head = (sample_channels_bps & 1) << 4
        self.bits_per_sample = int(bps_head + bps_tail + 1)
        self.total_samples = bps_total & 0xFFFFFFFFF
        self.length = self.total_samples / float(self.sample_rate)

        self.md5_signature = to_int_be(data.read(16))
```

--------------------------------

### FLAC > StreamInfo

Source: https://github.com/quodlibet/mutagen/blob/main/docs/api/flac.rst

bitrate

bitrate in bits per second, as an int

* **Type:**
  `int`
