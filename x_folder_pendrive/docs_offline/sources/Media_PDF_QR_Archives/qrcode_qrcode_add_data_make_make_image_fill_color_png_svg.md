# qrcode — QRCode add_data make make_image fill_color png svg

- Category: Media_PDF_QR_Archives
- Library ID: /lincolnloop/python-qrcode
- Source: Context7 MCP

### make_image(image_factory=None, **kwargs)

Source: https://github.com/lincolnloop/python-qrcode

Creates a QR code image using the specified image factory. The factory can be customized with keyword arguments such as fill_color and back_color.

```APIDOC
## make_image(image_factory=None, **kwargs)

### Description
Creates a QR code image using the specified image factory. The factory can be customized with keyword arguments such as fill_color and back_color.

### Method
make_image

### Parameters
#### image_factory
- **image_factory** (type[BaseImage] | None) - Optional - Image class. If None, falls back to self.image_factory, then to PilImage when Pillow is importable, else PyPNGImage.

#### **kwargs
- **kwargs** (—) - Optional - Factory-specific options, e.g. fill_color, back_color, module_drawer, eye_drawer (these become keyword args to the factory's __init__).

### Behavior
- Issues a DeprecationWarning for the legacy embeded_image_path/embeded_image kwargs (to be removed in v9.0).
- If an embedded image is supplied, raises ValueError("Error correction level must be ERROR_CORRECT_H ...") unless error_correction == ERROR_CORRECT_H.
- Re-checks _check_box_size.
- Builds the code first if data_cache is None.
- Instantiates the factory as image_factory(border, modules_count, box_size, qrcode_modules=self.modules, **kwargs).
- Drives module drawing via needs_drawrect / needs_context, then process() if needs_processing.

### Return
An image instance (e.g. PilImage, PyPNGImage, StyledPilImage, or one of the SVG classes).

### Request Example
```python
import qrcode

qr = qrcode.QRCode()
qr.add_data("Hello")
img = qr.make_image(fill_color="black", back_color="white")
img.save("hello.png")
```

### Request Example
```python
# Embedded image requires high error correction
import qrcode

qr = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_H)
qr.add_data("with logo")
try:
    img = qr.make_image(embedded_image_path="logo.png")  # needs StyledPilImage factory
except ValueError as e:
    print(e)  # only when error_correction is not H
```
```

--------------------------------

### Creating colorful and transparent QR codes with PilImage

Source: https://github.com/lincolnloop/python-qrcode

Creates a QR code with custom colors using back_color and fill_color, then creates a second image with a transparent background. Both are saved to files.

```python
import qrcode
from qrcode.image.pil import PilImage

qr = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_L)
qr.add_data("colorful")
img = qr.make_image(image_factory=PilImage, back_color=(255, 195, 235), fill_color=(55, 95, 35))
img.save("colorful.png")

# Transparent background
img2 = qr.make_image(image_factory=PilImage, back_color="transparent", fill_color="black")
img2.save("transparent.png")
```

--------------------------------

### Advanced usage with QRCode class

Source: https://github.com/lincolnloop/python-qrcode/blob/main/README.rst

Uses the QRCode class for more control over version, error correction, box size, and border. The version parameter is an integer from 1 to 40; set to None and use fit to auto-determine. fill_color and back_color accept RGB tuples.

```python
import qrcode
qr = qrcode.QRCode(
    version=1,
    error_correction=qrcode.constants.ERROR_CORRECT_L,
    box_size=10,
    border=4,
)
qr.add_data('Some data')
qr.make(fit=True)

img = qr.make_image(fill_color="black", back_color="white")
```

--------------------------------

### make_image

Source: https://github.com/lincolnloop/python-qrcode

### `make_image(image_factory=None, **kwargs)`

Source: `qrcode/main.py:325` (overloads at 325/328, implementation at 332)

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|------------|
| `image_factory` | `type[BaseImage] \| None` | No | `self.image_factory` | Image class. If `None`, falls back to `self.image_factory`, then to `PilImage` when Pillow is importable, else `PyPNGImage`. |
| `**kwargs` | — | No | — | Factory-specific options, e.g. `fill_color`, `back_color`, `module_drawer`, `eye_drawer` (these become keyword args to the factory's `__init__`). |

Behavior highlights:
- Issues a `DeprecationWarning` for the legacy `embeded_image_path`/`embeded_image` kwargs (to be removed in v9.0).
- If an embedded image is supplied, raises `ValueError("Error correction level must be ERROR_CORRECT_H ...")` unless `error_correction == ERROR_CORRECT_H`.
- Re-checks `_check_box_size`.
- Builds the code first if `data_cache is None`.
- Instantiates the factory as `image_factory(border, modules_count, box_size, qrcode_modules=self.modules, **kwargs)`.
- Drives module drawing via `needs_drawrect` / `needs_context`, then `process()` if `needs_processing`.

**Return:** an image instance (e.g. `PilImage`, `PyPNGImage`, `StyledPilImage`, or one of the SVG classes).

--------------------------------

### Customize QR code colors

Source: https://github.com/lincolnloop/python-qrcode/blob/main/README.rst

Sets custom fill and background colors when making the image. Both parameters accept RGB color tuples.

```python
img = qr.make_image(back_color=(255, 195, 235), fill_color=(55, 95, 35))
```
