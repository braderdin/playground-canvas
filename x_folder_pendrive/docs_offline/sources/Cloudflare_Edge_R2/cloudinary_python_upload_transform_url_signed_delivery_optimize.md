# cloudinary — python upload transform url signed delivery optimize

- Category: Cloudflare_Edge_R2
- Library ID: /cloudinary/pycloudinary
- Source: Context7 MCP

### Upload image and build optimized URL

Source: https://github.com/cloudinary/pycloudinary/blob/master/README.md

Upload a remote image and build a 400x400 auto-cropped URL with automatic format and quality. Configuration is read from CLOUDINARY_URL automatically. Save as quickstart.py and run with python quickstart.py.

```python
import cloudinary
import cloudinary.uploader  # cloudinary.uploader must be imported explicitly

# Configuration is read from CLOUDINARY_URL automatically.


def main():
    # Upload a remote image (a local file path works the same way)
    result = cloudinary.uploader.upload(
        "https://res.cloudinary.com/demo/image/upload/sample.jpg",
        public_id="quickstart-sample",
    )
    print("Uploaded: {0}".format(result["public_id"]))

    # Build a 400x400 auto-cropped URL with automatic format and quality
    url = cloudinary.CloudinaryImage(result["public_id"]).build_url(
        width=400,
        height=400,
        crop="fill",
        gravity="auto",
        fetch_format="auto",
        quality="auto",
        secure=True,
    )
    print("Optimized URL: {0}".format(url))


if __name__ == "__main__":
    try:
        main()
    except Exception as error:
        print("Quick start failed: {0}".format(error))
        print("Check that CLOUDINARY_URL is set (Console > Settings > API Keys).")
        raise SystemExit(1)
```

--------------------------------

### Transform and deliver an image > Optimized image URL

Source: https://github.com/cloudinary/pycloudinary/blob/master/cloudinary/docs/transform-and-deliver-image.md

## Optimized image URL

`fetch_format="auto"` and `quality="auto"` are the two options worth setting on almost
every image: together they typically cut bytes by half with no visible change.

Parameters are emitted in alphabetical order, not the order you pass them — the URL above
is stable and cache-friendly regardless of keyword order.

The `/v1/` segment appears when the `public_id` contains a slash and no version is known.
It is a placeholder that delivers correctly. Pass the `version` from the upload result to
get a cache-busting URL, or `force_version=False` to leave it out for a top-level
`public_id`.

--------------------------------

### Generate an optimized image URL with CloudinaryImage

Source: https://github.com/cloudinary/pycloudinary/blob/master/cloudinary/docs/transform-and-deliver-image.md

This example demonstrates how to build a transformation URL for an image, including resizing, cropping, and automatic format/quality optimization.

```python
import cloudinary  # configuration is read from CLOUDINARY_URL

image = cloudinary.CloudinaryImage("products/leather-bag")

url = image.build_url(
    width=400,
    height=400,
    crop="fill",          # fill the box, cropping the overflow
    gravity="auto",       # let Cloudinary choose the crop centre
    fetch_format="auto",  # WebP or AVIF when the browser supports it
    quality="auto",       # per-image quality tuning
    secure=True,
)
print(url)
# https://res.cloudinary.com/<cloud>/image/upload/c_fill,f_auto,g_auto,h_400,q_auto,w_400/v1/products/leather-bag
```

--------------------------------

### CloudinaryImage.build_url

Source: https://github.com/cloudinary/pycloudinary/blob/master/cloudinary/docs/transform-and-deliver-image.md

Builds a transformation URL with support for chained transformations.

```APIDOC
## CloudinaryImage.build_url

### Description
Builds a transformation URL with support for chained transformations.

### Method
Method call

### Signature
cloudinary.CloudinaryImage(public_id).build_url(**options)

### Parameters
- **public_id** (string) - Required - The public ID of the asset.
- **options** (dict) - Optional - Transformation options including transformation (list of dicts), fetch_format, quality, secure.

### Return Value
Returns a URL string.

### Example
```python
url = cloudinary.CloudinaryImage("products/leather-bag").build_url(
    transformation=[
        {"width": 600, "height": 600, "crop": "fill", "gravity": "auto"},
        {"effect": "sharpen"},
    ],
    fetch_format="auto",
    quality="auto",
    secure=True,
)
```
```

--------------------------------

### Deliver Authenticated Assets

Source: https://github.com/cloudinary/pycloudinary/blob/master/cloudinary/docs/transform-and-deliver-image.md

Generate a signed URL for private or authenticated assets. This process requires the api_secret and must be performed on your server.

```python
url = cloudinary.CloudinaryImage("contracts/invoice").build_url(
    type="authenticated", sign_url=True, secure=True
)
# .../image/authenticated/s--<signature>--/v1/contracts/invoice
```
