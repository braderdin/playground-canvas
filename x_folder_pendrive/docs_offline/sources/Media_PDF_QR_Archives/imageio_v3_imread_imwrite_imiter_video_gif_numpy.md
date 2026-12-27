# imageio — v3 imread imwrite imiter video gif numpy

- Category: Media_PDF_QR_Archives
- Library ID: /imageio/imageio
- Source: Context7 MCP

### Read or iterate frames in a video with pyav

Source: https://github.com/imageio/imageio/blob/master/docs/examples.rst

Shows how to read a single frame by index, bulk read all frames (warning: large videos consume a lot of memory), and iterate over large videos using iio.imiter.

```python
import imageio.v3 as iio

# read a single frame
frame = iio.imread(
    "imageio:cockatoo.mp4",
    index=42,
    plugin="pyav",
)

# bulk read all frames
# Warning: large videos will consume a lot of memory (RAM)
frames = iio.imread("imageio:cockatoo.mp4", plugin="pyav")

# iterate over large videos
for frame in iio.imiter("imageio:cockatoo.mp4", plugin="pyav"):
    print(frame.shape, frame.dtype)
```

--------------------------------

### Advanced Usage > Iterating Video and Multi-Page Formats

Source: https://github.com/imageio/imageio/blob/master/docs/reference/core_v3.rst

Some formats (GIF, MP4, TIFF, among others) allow storage of more than one
ndimage in the same file, and you may wish to process all ndimages in such a
file instead of just a single one. While `iio.imread(...)` allows you to read all ndimages and stack them
into a ndarray (using index=…; check the docs), this comes with two
problems:

- Some formats (e.g., SPE or TIFF) allow multiple ndimages with different shapes
  in the same file, which prevents stacking.
- Some files (especially video) are too big to fit into memory when loaded all
  at once.

To address these problems, the v3 API introduces `iio.imiter`; a generator yielding ndimages in the order in
which they appear in the file:

```default
import imageio.v3 as iio

for frame in iio.imiter("imageio:cockatoo.mp4"):
    pass # do something with each frame
```

Just like imread, imiter accepts additional kwargs to overwrite any defaults
used by ImageIO. Like before, the `function-specific documentation` details the kwargs that are always present, and
additional kwargs are plugin specific and documented by the respective plugin.

--------------------------------

### Reproduce v2 reading behavior with v3 API

Source: https://github.com/imageio/imageio/blob/master/docs/reference/userapi.rst

Use these snippets to mimic v2 imread, volread, mimread, and mvolread behavior with the v3 API. The v3 imread returns a ndimage and can handle multi-dimensional data; imiter yields ndimages in order.

```python
# img = iio.v2.imread(image_resource)
img = iio.v3.imread(image_resource, index=...)[0]

# img = iio.v2.volread(image_resource)
img = iio.v3.imread(image_resource)

# img = iio.v2.mimread(image_resource)
# img = iio.v2.mvolread(image_resource)
img = [im for im in iio.v3.imiter(image_resource)]
```

--------------------------------

### Iterate frames with iio.imiter

Source: https://github.com/imageio/imageio/blob/master/docs/reference/core_v3.rst

Use iio.imiter to yield ndimages in file order for multi-image formats like GIF, MP4, or TIFF. Avoids stacking issues with differing shapes and memory limits of loading all frames at once. Accepts additional kwargs to override defaults, including plugin-specific ones.

```python
import imageio.v3 as iio

for frame in iio.imiter("imageio:cockatoo.mp4"):
    pass # do something with each frame
```

--------------------------------

### imageio.v3.imiter

Source: https://github.com/imageio/imageio/blob/master/docs/reference/core_v3.rst

Iterates over images in a given ImageResource. Supports formats that store multiple images (e.g., GIF, multi-page TIFF, video).

```APIDOC
## imageio.v3.imiter

### Description
Iterates over images in a given ImageResource.

### Parameters
- **ImageResource** (str, pathlib.Path, file object, etc.) - Required - The image resource to iterate over.
- **plugin** (str) - Optional - The name of the plugin to use.
- **extension** (str) - Optional - Treat the provided ImageResource as if it had the given extension.
- **index** (int) - Optional - The index of the ndimage to read (for formats supporting multiple images).
```
