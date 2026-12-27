# soundfile — read write audio numpy float32 sample rate

- Category: Audio_STT_TTS_FFmpeg
- Library ID: /websites/python-soundfile_readthedocs_io_en
- Source: Context7 MCP

### soundfile.read()

Source: https://python-soundfile.readthedocs.io/en/0.13.1/

Reads audio data from a sound file and returns it as a NumPy array along with the sample rate. Supports reading the whole file or a specified range of frames.

```APIDOC
## soundfile.read()

### Description
Reads audio data from a sound file and returns it as a NumPy array along with the sample rate. Supports reading the whole file or a specified range of frames.

### Method
Function call

### Signature
soundfile.read(file, frames=-1, start=0, stop=None, dtype='float64', always_2d=False, fill_value=None, out=None, samplerate=None, channels=None, format=None, subtype=None, endian=None, closefd=True)

### Parameters
- **file** (str or int or file-like object) - Required - The file to read from.
- **frames** (int, optional) - The number of frames to read. If negative, reads the whole rest of the file. Not allowed if stop is given.
- **start** (int, optional) - Where to start reading. A negative value counts from the end.
- **stop** (int, optional) - The index after the last frame to be read. A negative value counts from the end. Not allowed if frames is given.
- **dtype** ({'float64', 'float32', 'int32', 'int16'}, optional) - Data type of the returned array, default 'float64'.
- **always_2d** (bool, optional) - If True, always return a two-dimensional array.
- **fill_value** (float, optional) - If more frames are requested than available, fill the rest with this value.
- **out** (numpy.ndarray or subclass, optional) - If specified, write data into this array instead of creating a new one.
- **samplerate** - See SoundFile.
- **channels** - See SoundFile.
- **format** - See SoundFile.
- **subtype** - See SoundFile.
- **endian** - See SoundFile.
- **closefd** - See SoundFile.

### Returns
- **audiodata** (numpy.ndarray or type(out)) - A two-dimensional (frames x channels) array, or one-dimensional for mono files unless always_2d=True.
- **samplerate** (int) - The sample rate of the audio file.

### Request Example
```python
>>> import soundfile as sf
>>> data, samplerate = sf.read('stereo_file.wav')
>>> data
array([[ 0.71329652,  0.06294799],
       [-0.26450912, -0.38874483],
       ...
       [ 0.67398441, -0.11516333]])
>>> samplerate
44100
```
```

--------------------------------

### Source code for soundfile > write

Source: https://python-soundfile.readthedocs.io/en/0.13.1/_modules/soundfile.html

Write data to a sound file.

    .. note:: If *file* exists, it will be truncated and overwritten!

    Parameters
    ----------
    file : str or int or file-like object
        The file to write to.  See `SoundFile` for details.
    data : array_like
        The data to write.  Usually two-dimensional (frames x channels),
        but one-dimensional *data* can be used for mono files.
        Only the data types ``'float64'``, ``'float32'``, ``'int32'``
        and ``'int16'`` are supported.

        .. note:: The data type of *data* does **not** select the data
                  type of the written file. Audio data will be
                  converted to the given *subtype*. Writing int values
                  to a float file will *not* scale the values to
                  [-1.0, 1.0). If you write the value ``np.array([42],
                  dtype='int32')``, to a ``subtype='FLOAT'`` file, the
                  file will then contain ``np.array([42.],
                  dtype='float32')``.

    samplerate : int
        The sample rate of the audio data.
    subtype : str, optional
        See `default_subtype()` for the default value and
        `available_subtypes()` for all possible values.

    Other Parameters
    ----------------
    format, endian, closefd, compression_level, bitrate_mode
        See `SoundFile`.

--------------------------------

### sf.read(file, frames=-1, start=0, stop=None, dtype='float64', always_2d=False, fill_value=None, out=None, samplerate=None, channels=None, format=None, subtype=None, endian=None, closefd=True)

Source: https://python-soundfile.readthedocs.io/en/0.13.1/_modules/soundfile.html

Read audio data from a sound file. Returns a tuple of audio data as a NumPy array and the sample rate. Supports various parameters for reading specific frames, data types, and output handling.

```APIDOC
## sf.read(file, frames=-1, start=0, stop=None, dtype='float64', always_2d=False, fill_value=None, out=None, samplerate=None, channels=None, format=None, subtype=None, endian=None, closefd=True)

### Description
Read audio data from a sound file. Returns a tuple of audio data as a NumPy array and the sample rate. Supports various parameters for reading specific frames, data types, and output handling.

### Parameters
#### Path Parameters
- **file** (str or int or file-like object) - Required - The file to read from. See `SoundFile` for details.

#### Query Parameters
- **frames** (int) - Optional - The number of frames to read. If *frames* is negative, the whole rest of the file is read. Not allowed if *stop* is given.
- **start** (int) - Optional - Where to start reading. A negative value counts from the end.
- **stop** (int) - Optional - The index after the last frame to be read. A negative value counts from the end. Not allowed if *frames* is given.
- **dtype** ({'float64', 'float32', 'int32', 'int16'}) - Optional - Data type of the returned array, by default ``'float64'``. Floating point audio data is typically in the range from ``-1.0`` to ``1.0``. Integer data is in the range from ``-2**15`` to ``2**15-1`` for ``'int16'`` and from ``-2**31`` to ``2**31-1`` for ``'int32'``.

#### Request Body
- **always_2d** (bool) - Optional - By default, reading a mono sound file will return a one-dimensional array. With ``always_2d=True``, audio data is always returned as a two-dimensional array, even if the audio file has only one channel.
- **fill_value** (float) - Optional - If more frames are requested than available in the file, the rest of the output is be filled with *fill_value*. If *fill_value* is not specified, a smaller array is returned.
- **out** (numpy.ndarray or subclass) - Optional - If *out* is specified, the data is written into the given array instead of creating a new array. In this case, the arguments *dtype* and *always_2d* are silently ignored! If *frames* is not given, it is obtained from the length of *out*.
- **samplerate, channels, format, subtype, endian, closefd** - Optional - See `SoundFile`.

### Response
#### Success Response (200)
- **audiodata** (numpy.ndarray or type(out)) - A two-dimensional (frames x channels) NumPy array is returned. If the sound file has only one channel, a one-dimensional array is returned. Use ``always_2d=True`` to return a two-dimensional array anyway. If *out* was specified, it is returned. If *out* has more frames than available in the file (or if *frames* is smaller than the length of *out*) and no *fill_value* is given, then only a part of *out* is overwritten and a view containing all valid frames is returned.
- **samplerate** (int) - The sample rate of the audio file.

### Request Example
```python
>>> import soundfile as sf
>>> data, samplerate = sf.read('stereo_file.wav')
>>> data
array([[ 0.71329652,  0.06294799],
       [-0.26450912, -0.38874483],
       ...
       [ 0.67398441, -0.11516333]])
>>> samplerate
44100
```
```

--------------------------------

### Read WAV and write FLAC with soundfile.read() and soundfile.write()

Source: https://python-soundfile.readthedocs.io/en/0.13.1/

Reads an existing WAV file and writes the data to a new FLAC file. The data and samplerate returned by soundfile.read() are passed directly to soundfile.write().

```python
import soundfile as sf

data, samplerate = sf.read('existing_file.wav')
sf.write('new_file.flac', data, samplerate)
```

--------------------------------

### Write stereo WAV file with soundfile.write

Source: https://python-soundfile.readthedocs.io/en/0.13.1/_modules/soundfile.html

Shows how to write a stereo WAV file using soundfile.write with a NumPy array, sample rate, and subtype. The example writes random data to 'stereo_file.wav'.

```python
>>> import numpy as np
>>> import soundfile as sf
>>> sf.write('stereo_file.wav', np.random.randn(10, 2), 44100, 'PCM_24')
```
