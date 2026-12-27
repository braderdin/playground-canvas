# pytesseract — image_to_string image_to_data config psm oem

- Category: Computer_Vision_ONNX_OCR
- Library ID: /madmaze/pytesseract
- Source: Context7 MCP

### image_to_string with error handling, timeout, and custom config

Source: https://github.com/madmaze/pytesseract/blob/master/_autodocs/api-reference/image-to-string.md

Demonstrates using lang='eng+fra', config='--oem 3 --psm 6', timeout=10, and output_type=Output.DICT. Catches TesseractNotFoundError, TesseractError (with status and message attributes), and RuntimeError for timeouts.

```python
import pytesseract

try:
    result = pytesseract.image_to_string(
        'scan.jpg',
        lang='eng+fra',
        config='--oem 3 --psm 6',
        timeout=10,
        output_type=pytesseract.Output.DICT,
    )
    print(result['text'])
except pytesseract.TesseractNotFoundError:
    print('tesseract binary not found — set pytesseract.pytesseract.tesseract_cmd')
except pytesseract.TesseractError as e:
    print(f'tesseract failed with status {e.status}: {e.message}')
except RuntimeError:
    print('OCR timed out')

```

--------------------------------

### Custom configuration with --oem and --psm

Source: https://github.com/madmaze/pytesseract/blob/master/README.rst

Shows how to pass custom tesseract configuration options like oem and psm using the config keyword. Example uses '--oem 3 --psm 6'.

```python
# Example of adding any additional options
custom_oem_psm_config = r'--oem 3 --psm 6'
pytesseract.image_to_string(image, config=custom_oem_psm_config)
```

--------------------------------

### image_to_string

Source: https://github.com/madmaze/pytesseract/blob/master/_autodocs/api-reference/image-to-string.md

Runs Tesseract OCR on the provided image and returns the recognized text as a string, bytes, or a single-key dict depending on the output_type parameter. This is the primary function for OCR in pytesseract.

```APIDOC
## image_to_string

### Description
Runs Tesseract OCR on the provided image and returns the recognized text as a string, bytes, or a single-key dict depending on the output_type parameter. This is the primary function for OCR in pytesseract.

### Signature
```python
def image_to_string(
    image,
    lang=None,
    config='',
    nice=0,
    output_type=Output.STRING,
    timeout=0,
):
```

### Parameters
- **image** (PIL Image | numpy.ndarray | str) - Required - Image to process. PIL image or NumPy array are implicitly converted (ndarray → PIL, then alpha replaced with white RGB background); a string is treated as a file path (or a text file listing image paths, per tesseract's batch feature) and passed straight to tesseract.
- **lang** (str) - Optional - Tesseract language code(s), e.g. `'eng'` or `'eng+fra'`. `None` lets tesseract use its default (`eng`).
- **config** (str) - Optional - Additional tesseract command-line flags, e.g. `'--oem 3 --psm 6'`.
- **nice** (int) - Optional - Unix niceness adjustment, emitted as `nice -n <nice>` before the tesseract command. Ignored on Windows. Non-zero values only.
- **output_type** (Output) - Optional - One of `Output.STRING`, `Output.BYTES`, `Output.DICT`.
- **timeout** (int | float) - Optional - Seconds before the tesseract subprocess is killed. `0` disables the timeout.

### Return
Depends on `output_type` — the value is dispatched via this dict (`pytesseract.py:481-486`):

```python
{
    Output.BYTES: lambda: run_and_get_output(*(args + [True])),
    Output.DICT: lambda: {'text': run_and_get_output(*args)},
    Output.STRING: lambda: run_and_get_output(*args),
}[output_type]()
```

| `output_type` | Returns |
|---------------|---------|
| `Output.STRING` (`'string'`) | `str` — the recognized text, unmodified from tesseract's `txt` output. |
| `Output.BYTES` (`'bytes'`) | `bytes` — the raw txt output file contents. |
| `Output.DICT` (`'dict'`) | `dict` — `{'text': <str>}`. |

Unknown `output_type` values cause a `KeyError` from the dispatch dict.

Internally the txt extension is passed as `run_and_get_output(image, 'txt', lang, config, nice, timeout)` (`pytesseract.py:478`).

### Throws
| Error | Condition |
|-------|-----------|
| `TesseractNotFoundError` | `tesseract_cmd` is not installed / not in PATH (subprocess raises `OSError` with `errno == ENOENT`) |
| `OSError` | Other subprocess spawn failures (re-raised, e.g. permission errors) |
| `TesseractError` | tesseract exits non-zero; carries `status` and `message` attributes |
| `RuntimeError` | Timeout expired (`'Tesseract process timeout'`) |
| `TypeError` | `image` is not a PIL image, ndarray, or string (`'Unsupported image object'`); or image format not in `SUPPORTED_FORMATS` (`'Unsupported image format/type'`) |

### Examples
Basic call, PIL image and file path:

```python
from PIL import Image
import pytesseract

text = pytesseract.image_to_string(Image.open('test.png'))
print(text)

# File paths bypass pytesseract's image conversion entirely
text = pytesseract.image_to_string('test.png', lang='eng')
```

Error handling and options — timeout plus custom config:

```python
import pytesseract

try:
    result = pytesseract.image_to_string(
        'scan.jpg',
        lang='eng+fra',
        config='--oem 3 --psm 6',
        timeout=10,
        output_type=pytesseract.Output.DICT,
    )
    print(result['text'])
except pytesseract.TesseractNotFoundError:
    print('tesseract binary not found — set pytesseract.pytesseract.tesseract_cmd')
except pytesseract.TesseractError as e:
    print(f'tesseract failed with status {e.status}: {e.message}')
except RuntimeError:
    print('OCR timed out')
```

Getting raw bytes output:

```python
raw = pytesseract.image_to_string('test.png', output_type=pytesseract.Output.BYTES)
assert isinstance(raw, bytes)
```
```

--------------------------------

### image_to_string > Examples

Source: https://github.com/madmaze/pytesseract/blob/master/_autodocs/api-reference/image-to-string.md

Error handling and options — timeout plus custom config:

```python
import pytesseract

try:
    result = pytesseract.image_to_string(
        'scan.jpg',
        lang='eng+fra',
        config='--oem 3 --psm 6',
        timeout=10,
        output_type=pytesseract.Output.DICT,
    )
    print(result['text'])
except pytesseract.TesseractNotFoundError:
    print('tesseract binary not found — set pytesseract.pytesseract.tesseract_cmd')
except pytesseract.TesseractError as e:
    print(f'tesseract failed with status {e.status}: {e.message}')
except RuntimeError:
    print('OCR timed out')
```

--------------------------------

### Python Tesseract > USAGE > Quickstart

Source: https://github.com/madmaze/pytesseract/blob/master/README.rst

If you need custom configuration like `oem`/`psm`, use the **config** keyword.

.. code-block:: python

    # Example of adding any additional options
    custom_oem_psm_config = r'--oem 3 --psm 6'
    pytesseract.image_to_string(image, config=custom_oem_psm_config)
