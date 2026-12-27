# pillow — open resize crop convert save webp png

- Category: ImageGen_SDCPP_Rembg
- Library ID: /python-pillow/pillow
- Source: Context7 MCP

### ImageOps.fit()

Source: https://github.com/python-pillow/pillow/blob/main/docs/handbook/tutorial.rst

Resizes and crops the image to fit the given size exactly. Returns a new resized image.

```APIDOC
## ImageOps.fit()

### Description
Resizes and crops the image to fit the given size exactly. Returns a new resized image.

### Method
fit

### Parameters
- **image** (Image) - Required - The image to resize.
- **size** (tuple) - Required - The target size as a (width, height) tuple.

### Example
```python
from PIL import Image, ImageOps
size = (100, 150)
with Image.open("hopper.webp") as im:
    ImageOps.fit(im, size).save("imageops_fit.webp")
```
```

--------------------------------

### Image.resize()

Source: https://github.com/python-pillow/pillow/blob/main/docs/handbook/tutorial.rst

Resizes the image to the specified size. Returns a new resized image.

```APIDOC
## Image.resize()

### Description
Resizes the image to the specified size. Returns a new resized image.

### Method
resize

### Parameters
- **size** (tuple) - Required - The new size as a (width, height) tuple.

### Example
```python
out = im.resize((128, 128))
```
```

--------------------------------

### Image.resize and Image.save — resizing and saving to PNG

Source: https://github.com/python-pillow/pillow/blob/main/src/PIL/Image.py

Image.resize returns a resized copy of the image given a (width, height) size (and optional resampling filter), while Image.save writes the image to a filename, using the filename extension or the format argument to determine the output format such as PNG — answering the 'resize save PNG' part of the question.

```python
    def resize(
        self,
        size: tuple[int, int] | list[int] | NumpyArray,
        resample: int | None = None,
        box: tuple[float, float, float, float] | None = None,
        reducing_gap: float | None = None,
    ) -> Image:
        """
        Returns a resized copy of this image.

        :param size: The requested size in pixels, as a tuple or array:
           (width, height).
        ...
    def save(
        self, fp: StrOrBytesPath | IO[bytes], format: str | None = None, **params: Any
    ) -> None:
        """
        Saves this image under the given filename.  If no format is
        specified, the format to use is determined from the filename
        extension, if possible.
```

--------------------------------

### Relative resizing with ImageOps.contain, cover, fit, pad, and thumbnail

Source: https://github.com/python-pillow/pillow/blob/main/docs/handbook/tutorial.rst

Resize an image relative to a given size using ImageOps.contain, cover, fit, and pad, saving each result. thumbnail() modifies the image in place and must be saved separately.

```python
from PIL import Image, ImageOps
size = (100, 150)
with Image.open("hopper.webp") as im:
    ImageOps.contain(im, size).save("imageops_contain.webp")
    ImageOps.cover(im, size).save("imageops_cover.webp")
    ImageOps.fit(im, size).save("imageops_fit.webp")
    ImageOps.pad(im, size, color="#f00").save("imageops_pad.webp")

    # thumbnail() can also be used,
    # but will modify the image object in place
    im.thumbnail(size)
    im.save("image_thumbnail.webp")
```

--------------------------------

### Crop an image with Image.crop

Source: https://github.com/python-pillow/pillow/blob/main/docs/reference/Image.rst

Crops the input image using the provided coordinates. The right and lower coordinates can also be expressed as left+width and upper+height.

```python
from PIL import Image

with Image.open("hopper.jpg") as im:

    # The crop method from the Image module takes four coordinates as input.
    # The right can also be represented as (left+width)
    # and lower can be represented as (upper+height).
    (left, upper, right, lower) = (20, 20, 100, 100)

    # Here the image "im" is cropped and assigned to new variable im_crop
    im_crop = im.crop((left, upper, right, lower))
```
