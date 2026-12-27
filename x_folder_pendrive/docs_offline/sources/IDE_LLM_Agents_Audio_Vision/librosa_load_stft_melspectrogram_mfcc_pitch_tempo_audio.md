# librosa — load stft melspectrogram mfcc pitch tempo audio

- Category: IDE_LLM_Agents_Audio_Vision
- Library ID: /librosa/librosa
- Source: Context7 MCP

### stft

Source: https://github.com/librosa/librosa/blob/main/docs/api/core_spectral.rst

Compute the short-time Fourier transform (STFT) of an audio signal. This function returns a complex-valued matrix representing the magnitude and phase of the signal's frequency content over time.

```APIDOC
## stft

### Description
Compute the short-time Fourier transform (STFT) of an audio signal.

### Method
Function call

### Endpoint
`librosa.stft`

### Parameters
- **y** (np.ndarray) - Required - Audio time series
- **n_fft** (int) - Optional - FFT window size
- **hop_length** (int) - Optional - Number of samples between successive frames
- **win_length** (int) - Optional - Window length
- **window** (str or tuple) - Optional - Window function
- **center** (bool) - Optional - Whether to pad the signal symmetrically
- **pad_mode** (str) - Optional - Padding mode

### Returns
- **D** (np.ndarray) - Complex STFT matrix
```

--------------------------------

### load

Source: https://github.com/librosa/librosa/blob/main/docs/api/core_audio.rst

Load an audio file and return the audio time series and sampling rate.

```APIDOC
## load

### Description
Load an audio file and return the audio time series and sampling rate.

### Method
load

### Endpoint
load

### Parameters
No parameters documented.

### Response
No response fields documented.
```

--------------------------------

### tempo

Source: https://github.com/librosa/librosa/blob/main/docs/api/feature_rhythm.rst

Estimates the tempo (beats per minute) from an audio time series or a tempogram. This function is part of the librosa.feature module and is used for rhythm analysis.

```APIDOC
## tempo

### Description
Estimates the tempo (beats per minute) from an audio time series or a tempogram.

### Method
Function call

### Endpoint
librosa.feature.tempo

### Parameters
- **y** (np.ndarray) - Required - Audio time series
- **sr** (number) - Required - Sampling rate of y
- **hop_length** (int) - Optional - Hop length for STFT
- **onset_envelope** (np.ndarray) - Optional - Pre-computed onset envelope
- **tempo** (number or iterable) - Optional - Tempo range for estimation
- **aggregate** (callable or None) - Optional - Aggregation function for tempo estimates
- **std** (bool) - Optional - Return standard deviation of tempo estimates

### Returns
- **tempo** (float or np.ndarray) - Estimated tempo(s) in BPM
```

--------------------------------

### MFCC computation core: mel spectrogram to DCT with liftering

Source: https://github.com/librosa/librosa/blob/main/librosa/feature/spectral.py

The implementation body of `mfcc`: when no spectrogram is given, it computes the log-power mel spectrogram from the audio via `melspectrogram` and `power_to_db`, then applies a discrete cosine transform over the mel axis and keeps the first `n_mfcc` coefficients; optional liftering (cepstral filtering) is applied when `lifter > 0`.

```python
    if S is None:
        # multichannel behavior may be different due to relative noise floor differences between channels
        S = power_to_db(
            melspectrogram(y=y, sr=sr, norm=mel_norm, **kwargs),
            ref=ref,
            top_db=top_db,
        )

    import scipy.fft

    M: np.ndarray = scipy.fft.dct(S, axis=-2, type=dct_type, norm=norm)[..., :n_mfcc, :]

    if lifter > 0:
        # shape lifter for broadcasting
        LI = np.sin(np.pi * np.arange(1, 1 + n_mfcc, dtype=M.dtype) / lifter)
        LI = util.expand_to(LI, ndim=S.ndim, axes=-2)

        M *= 1 + (lifter / 2) * LI
        return M
    elif lifter == 0:
        return M
    else:
        raise ParameterValueError(f"MFCC lifter={lifter} must be a non-negative number")
```

--------------------------------

### MFCC feature extraction entry point

Source: https://github.com/librosa/librosa/blob/main/librosa/feature/spectral.py

The `librosa.feature.mfcc` function signature and docstring — the primary API for extracting Mel-frequency cepstral coefficients from either an audio time series `y` or a pre-computed (log-power) mel spectrogram `S`, with parameters for the number of coefficients, DCT type, normalization, and liftering.

```python
def mfcc(
    *,
    y: np.ndarray | None = None,
    sr: float = 22050,
    S: np.ndarray | None = None,
    n_mfcc: int = 20,
    dct_type: _DCTType = 2,
    norm: _DCTNorm | None = "ortho",
    lifter: float = 0,
    mel_norm: Literal["slaney"] | float | None = "slaney",
    ref: float | Callable = 1.0,
    top_db: float | None = 80.0,
    **kwargs: Any,
) -> np.ndarray:
    """Mel-frequency cepstral coefficients (MFCCs)
```
