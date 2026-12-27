# pillow — bytesio base64 convert rgb rgba transparency

- Category: ImageGen_SDCPP_Rembg
- Library ID: /python-pillow/pillow
- Source: Context7 MCP

### Read an image from binary data using BytesIO

Source: https://github.com/python-pillow/pillow/blob/main/docs/handbook/tutorial.rst

Use io.BytesIO to wrap binary image data and pass it to Image.open().

```python
from PIL import Image
import io

im = Image.open(io.BytesIO(buffer))
```

--------------------------------

### Image.open accepts a file object such as BytesIO

Source: https://github.com/python-pillow/pillow/blob/main/src/PIL/Image.py

Shows how to load an RGB image from in-memory BytesIO data: pass the BytesIO as fp to Image.open, which requires it to implement read/seek/tell in binary mode (which BytesIO provides) before running ImageChops.difference and ImageStat.mean on it.

```python
def open(
    fp: StrOrBytesPath | IO[bytes],
    mode: Literal["r"] = "r",
    formats: list[str] | tuple[str, ...] | None = None,
) -> ImageFile.ImageFile:
    """
    Opens and identifies the given image file.

    This is a lazy operation; this function identifies the file, but
    the file remains open and the actual image data is not read from
    the file until you try to process the data (or call the
    :py:meth:`~PIL.Image.Image.load` method).  See
    :py:func:`~PIL.Image.new`. See :ref:`file-handling`.

    :param fp: A filename (string), os.PathLike object or a file object.
       The file object must implement ``file.read``,
       ``file.seek``, and ``file.tell`` methods,
       and be opened in binary mode. The file object will also seek to zero
       before reading.
```

--------------------------------

### Image.putalpha

Source: https://github.com/python-pillow/pillow/blob/main/docs/reference/Image.rst

Adds or replaces the alpha layer in this image. If the image does not have an alpha layer, it's converted to "LA" or "RGBA". The new layer must be either "L" or "1".

```APIDOC
## Image.putalpha

### Description
Adds or replaces the alpha layer in this image. If the image does not have an alpha layer, it's converted to "LA" or "RGBA". The new layer must be either "L" or "1".

### Method
Image.putalpha(self, alpha: Image | int) -> None

### Parameters
- **alpha** (Image | int) - Required - The new alpha layer. This can either be an "L" or "1" image having the same size as this image, or an integer.

### Response
- **None**
```

--------------------------------

### PIL.Image.Image.convert method signature

Source: https://github.com/python-pillow/pillow/blob/main/docs/reference/Image.rst

Returns a converted copy of this image. Supports conversions between L, RGB, and CMYK; matrix argument only supports L and RGB.

```python
def Image.convert(self, mode: str | None=None, matrix: list[float] | tuple[float, ...] | None=None, dither: Dither | None=None, palette: Palette=Palette.WEB, colors: int=256) -> Image
```

--------------------------------

### The Image class > PIL.Image.Image.convert

Source: https://github.com/python-pillow/pillow/blob/main/docs/reference/Image.rst

Returns a converted copy of this image. For the "P" mode, this
method translates pixels through the palette.  If mode is
omitted, a mode is chosen so that all information in the image
and the palette can be represented without a palette.

This supports all possible conversions between "L", "RGB" and "CMYK". The
``matrix`` argument only supports "L" and "RGB".

When translating a color image to grayscale (mode "L"),
the library uses the ITU-R 601-2 luma transform::

    L = R * 299/1000 + G * 587/1000 + B * 114/1000

The default method of converting a grayscale ("L") or "RGB"
image into a bilevel (mode "1") image uses Floyd-Steinberg
dither to approximate the original image luminosity levels. If
dither is :data:`Dither.NONE`, all values larger than 127 are set to 255
(white), all other values to 0 (black). To use other thresholds, use the
:py:meth:`~PIL.Image.Image.point` method.

When converting from "RGBA" to "P", this passes the operation to
:py:meth:`~PIL.Image.Image.quantize`, and ``dither`` and ``palette`` are
ignored.

When converting from "PA", if an "RGBA" palette is present, the alpha
channel from the image will be used instead of the values from the palette.

:param mode: The requested mode. See: :ref:`concept-modes`.
:param matrix: An optional conversion matrix containing floating point values.
   When converting to L mode, the sequence should have length 4. For RGB, it
   should have length 12.
:param dither: Dithering method, used when converting from
   mode "RGB" to "P" or from "RGB" or "L" to "1".
   Available methods are :data:`Dither.NONE` or :data:`Dither.FLOYDSTEINBERG`
   (default).
:param palette: Palette to use when converting from mode "RGB"
   to "P".  Available palettes are :data:`Palette.WEB` or
   :data:`Palette.ADAPTIVE`.
:param colors: Number of colors to use for the :data:`Palette.ADAPTIVE`
   palette. Defaults to 256.
:returns: An :py:class:`~PIL.Image.Image` object.

The following example converts an RGB image (linearly calibrated according to
ITU-R 709, using the D65 luminant) to the CIE XYZ color space:
