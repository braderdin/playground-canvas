# pillow — draw text filter alpha composite

- Category: ImageGen_SDCPP_Rembg
- Library ID: /python-pillow/pillow
- Source: Context7 MCP

### PIL.Image.alpha_composite

Source: https://github.com/python-pillow/pillow/blob/main/docs/reference/Image.rst

Alpha composite im2 over im1. Both images must have mode RGBA or LA and the same size.

```APIDOC
## PIL.Image.alpha_composite

### Description
Alpha composite im2 over im1.

### Method
Function

### Endpoint
PIL.Image.alpha_composite(im1, im2)

### Parameters
- **im1** (Image) - Required - The first image. Must have mode RGBA or LA.
- **im2** (Image) - Required - The second image. Must have the same mode and size as the first image.

### Response
- **Image** - An Image object.
```

--------------------------------

### alpha_composite for RGBA images

Source: https://github.com/python-pillow/pillow/blob/main/src/PIL/Image.py

Module-level Image.alpha_composite composites im2 (an RGBA or LA image) over im1, requiring both to have the same mode and size, and delegates to the C core alpha compositing implementation.

```python
def alpha_composite(im1: Image, im2: Image) -> Image:
    """
    Alpha composite im2 over im1.

    :param im1: The first image. Must have mode RGBA or LA.
    :param im2: The second image. Must have the same mode and size as the first image.
    :returns: An :py:class:`~PIL.Image.Image` object.
    """

    im1.load()
    im2.load()
    return im1._new(core.alpha_composite(im1.im, im2.im))
```

--------------------------------

### Image processing > PIL.Image.alpha_composite

Source: https://github.com/python-pillow/pillow/blob/main/docs/reference/Image.rst

Alpha composite im2 over im1.

:param im1: The first image. Must have mode RGBA or LA.
:param im2: The second image. Must have the same mode and size as the first image.
:returns: An :py:class:`~PIL.Image.Image` object.

--------------------------------

### Draw partial opacity text with ImageDraw

Source: https://github.com/python-pillow/pillow/blob/main/docs/reference/ImageDraw.rst

Use this to draw text with partial and full opacity by compositing a transparent text layer onto a base image. Requires a base image and a TrueType font file. The result is shown with out.show().

```python
from PIL import Image, ImageDraw, ImageFont

# get an image
with Image.open("Pillow/Tests/images/hopper.png").convert("RGBA") as base:

    # make a blank image for the text, initialized to transparent text color
    txt = Image.new("RGBA", base.size, (255, 255, 255, 0))

    # get a font
    fnt = ImageFont.truetype("Pillow/Tests/fonts/FreeMono.ttf", 40)
    # get a drawing context
    d = ImageDraw.Draw(txt)

    # draw text, half opacity
    d.text((10, 10), "Hello", font=fnt, fill=(255, 255, 255, 128))
    # draw text, full opacity
    d.text((10, 60), "World", font=fnt, fill=(255, 255, 255, 255))

    out = Image.alpha_composite(base, txt)

    out.show()
```

--------------------------------

### Image.alpha_composite

Source: https://github.com/python-pillow/pillow/blob/main/docs/reference/Image.rst

In-place analog of Image.alpha_composite. Composites an image onto this image.

```APIDOC
## Image.alpha_composite

### Description
'In-place' analog of Image.alpha_composite. Composites an image onto this image.

### Method
Image.alpha_composite

### Parameters
- **im** (Image) - Required - image to composite over this one
- **dest** (Sequence[int]) - Optional - Optional 2 tuple (left, top) specifying the upper left corner in this (destination) image.
- **source** (Sequence[int]) - Optional - Optional 2 (left, top) tuple for the upper left corner in the overlay source image, or 4 tuple (left, top, right, bottom) for the bounds of the source rectangle

### Returns
None
```
