# python-barcode — get ImageWriter SVGWriter save code128 ean13

- Category: Media_PDF_QR_Archives
- Library ID: /whynothugo/python-barcode
- Source: Context7 MCP

### Generate SVG with EAN13

Source: https://github.com/whynothugo/python-barcode/blob/main/docs/getting-started.rst

Generates an EAN-13 barcode as SVG using the SVGWriter. It works with file-like objects (BytesIO) and real files. Checksums are computed automatically; the add_checksum option is available for Code 39.

```python
from io import BytesIO

from barcode import EAN13
from barcode.writer import SVGWriter

# Write to a file-like object:
rv = BytesIO()
EAN13("100000902922", writer=SVGWriter()).write(rv)

# Or to an actual file:
with open("somefile.svg", "wb") as f:
    EAN13(str(100000011111), writer=SVGWriter()).write(f)
```

--------------------------------

### Interactive PNG generation and generate() helper

Source: https://github.com/whynothugo/python-barcode/blob/main/docs/getting-started.rst

Interactive Python session showing how to generate a PNG barcode with ImageWriter, save to a file, write to a BytesIO object, and use the generate() function for both SVG and image outputs. Note that write() with ImageWriter produces RAW format, not a standard image.

```pycon
>>> import barcode
>>> from barcode.writer import ImageWriter
>>> EAN = barcode.get_barcode_class('ean13')
>>> my_ean = EAN('5901234123457', writer=ImageWriter())
>>> fullname = my_ean.save('ean13_barcode')
>>> fullname
'ean13_barcode.png'
>>> from io import BytesIO
>>> fp = BytesIO()
>>> my_ean.write(fp)
>>> my_ean
<EuropeanArticleNumber13('5901234123457')>
>>> with open("path/to/file", "wb") as f:
...     my_ean.write(f)  # Pillow (ImageWriter) produces RAW format here
...
>>> from barcode import generate
>>> name = generate('EAN13', '5901234123457', output='barcode_svg')
>>> name
'barcode_svg.svg'
>>> fp = BytesIO()
>>> generate('EAN13', '5901234123457', writer=ImageWriter(), output=fp)
>>>
```

--------------------------------

### Generate image with EAN13

Source: https://github.com/whynothugo/python-barcode/blob/main/docs/getting-started.rst

Generates an EAN-13 barcode as a raster image (e.g., JPEG) using the ImageWriter. Requires the 'images' extras. The documentation warns that SVG is vectorized and scales better; use images only if SVG is not supported.

```python
from io import BytesIO

from barcode import EAN13
from barcode.writer import ImageWriter

# Write to a file-like object:
rv = BytesIO()
EAN13(str(100000902922), writer=ImageWriter()).write(rv)

# Or to an actual file:
with open("somefile.jpeg", "wb") as f:
    EAN13("100000011111", writer=ImageWriter()).write(f)
```

--------------------------------

### Barcode.save(filename, options)

Source: https://github.com/whynothugo/python-barcode/blob/main/docs/writers.rst

Saves a barcode to a file with configurable writer options.

```APIDOC
## [SAVE] Barcode.save(filename, options)

### Description
Saves the barcode to a file using the specified writer options. The options are passed as keyword arguments to `Barcode.save(filename, options)`.

### Method
SAVE

### Endpoint
Barcode.save(filename, options)

### Parameters
#### Path Parameters
- **filename** (string) - Required - The filename to save the barcode to.

#### Request Body
- **options** (dictionary) - Optional - A dictionary of writer options. See Common Writer Options for details.

### Request Example
```python
options = dict(compress=True)
filename = ean.save('ean13', options)
```

### Response
#### Success Response
- **filename** (string) - The filename of the saved barcode file.

#### Response Example
```python
'ean13.svgz'
```
```

--------------------------------

### Creating compressed SVGs with barcode.save()

Source: https://github.com/whynothugo/python-barcode/blob/main/docs/writers.rst

Shows how to generate an EAN-13 barcode and save it as an SVG, then save a compressed SVGZ by passing a dictionary with `compress=True` to `save()`. The output filenames are `ean13.svg` and `ean13.svgz`.

```pycon
>>> import barcode
>>> ean = barcode.get('ean13', '123456789102')
# Now we look if the checksum was added
>>> ean.get_fullcode()
'1234567891026'
>>> filename = ean.save('ean13')
>>> filename
'ean13.svg'
>>> options = dict(compress=True)
>>> filename = ean.save('ean13', options)
>>> filename
'ean13.svgz'
```
