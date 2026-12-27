# rembg — alpha matting bg color onnx session u2net

- Category: ImageGen_SDCPP_Rembg
- Library ID: /danielgatis/rembg
- Source: Context7 MCP

### remove with alpha matting options and error handling

Source: https://github.com/danielgatis/rembg

Shows alpha matting with custom thresholds and a white background, plus handling of unsupported input types that raise ValueError. The first call uses PNG bytes and a 'u2net' session; the second demonstrates the ValueError for an integer input.

```python
from rembg import remove, new_session

# Alpha matting with tuned thresholds and a white background
output = remove(
    b"\x89PNG...",  # PNG bytes
    session=new_session("u2net"),
    alpha_matting=True,
    alpha_matting_foreground_threshold=250,
    alpha_matting_background_threshold=5,
    alpha_matting_erode_size=10,
    bgcolor=(255, 255, 255, 255),
)

# Unsupported input types raise ValueError
try:
    remove(12345)  # type: ignore
except ValueError as e:
    print(f"rejected: {e}")
```

--------------------------------

### remove

Source: https://github.com/danielgatis/rembg

Removes the background from an input image. Accepts bytes or a PIL image and returns the processed image as bytes or PIL image depending on input type. Supports various options like alpha matting, mask-only output, and background color.

```APIDOC
## remove

### Description
Removes the background from an input image. Accepts bytes or a PIL image and returns the processed image as bytes or PIL image depending on input type. Supports various options like alpha matting, mask-only output, and background color.

### Signature
```python
def remove(data, session=None, only_mask=False, alpha_matting=False, alpha_matting_foreground_threshold=240, alpha_matting_background_threshold=10, alpha_matting_erode_size=10, bgcolor=None, post_process_mask=False, putalpha=False, *args, **kwargs)
```

### Parameters
- **data** (bytes or PILImage) - Required - Input image data.
- **session** (Session) - Optional - Session to use for inference. If not provided, a new session is created.
- **only_mask** (bool) - Optional - If True, return only the mask instead of the cutout.
- **alpha_matting** (bool) - Optional - Enable alpha matting for better edges.
- **alpha_matting_foreground_threshold** (int) - Optional - Foreground threshold for alpha matting.
- **alpha_matting_background_threshold** (int) - Optional - Background threshold for alpha matting.
- **alpha_matting_erode_size** (int) - Optional - Erosion size for alpha matting.
- **bgcolor** (tuple) - Optional - Background color to use for the cutout.
- **post_process_mask** (bool) - Optional - Apply post-processing to the mask.
- **putalpha** (bool) - Optional - Use putalpha for cutout.

### Returns
- **bytes or PILImage** - The processed image (cutout or mask) in the same format as input.

### Raises
- **ValueError** - If the input type is not supported.

### Request Example
```python
from rembg import remove, new_session

session = new_session("isnet-general-use")
with open("input.png", "rb") as i:
    mask = remove(i.read(), session=session, only_mask=True)
with open("mask.png", "wb") as o:
    o.write(mask)
```

### Request Example
```python
from rembg import remove, new_session

# Alpha matting with tuned thresholds and a white background
output = remove(
    b"\x89PNG...",  # PNG bytes
    session=new_session("u2net"),
    alpha_matting=True,
    alpha_matting_foreground_threshold=250,
    alpha_matting_background_threshold=5,
    alpha_matting_erode_size=10,
    bgcolor=(255, 255, 255, 255),
)

# Unsupported input types raise ValueError
try:
    remove(12345)  # type: ignore
except ValueError as e:
    print(f"rejected: {e}")
```
```

--------------------------------

### Examples

Source: https://github.com/danielgatis/rembg

### Examples

Basic call, bytes in/out, with a session created explicitly and `only_mask`:

```python
from rembg import remove, new_session

session = new_session("isnet-general-use")
with open("input.png", "rb") as i:
    mask = remove(i.read(), session=session, only_mask=True)
with open("mask.png", "wb") as o:
    o.write(mask)
```

Non-trivial options — alpha matting with custom thresholds plus a background
color, and error handling for unsupported input types:

```python
from rembg import remove, new_session

# Alpha matting with tuned thresholds and a white background
output = remove(
    b"\x89PNG...",  # PNG bytes
    session=new_session("u2net"),
    alpha_matting=True,
    alpha_matting_foreground_threshold=250,
    alpha_matting_background_threshold=5,
    alpha_matting_erode_size=10,
    bgcolor=(255, 255, 255, 255),
)

# Unsupported input types raise ValueError
try:
    remove(12345)  # type: ignore
except ValueError as e:
    print(f"rejected: {e}")
```

Source file: `rembg/bg.py`

--------------------------------

### Module `rembg.bg` > `rembg.bg.remove` > Parameters

Source: https://github.com/danielgatis/rembg

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| `data` | `Union[bytes, PILImage, np.ndarray]` | yes | — | The input image data. |
| `alpha_matting` | `bool` | no | `False` | Flag indicating whether to use alpha matting. |
| `alpha_matting_foreground_threshold` | `int` | no | `240` | Foreground threshold for alpha matting. |
| `alpha_matting_background_threshold` | `int` | no | `10` | Background threshold for alpha matting. |
| `alpha_matting_erode_size` | `int` | no | `10` | Erosion size for alpha matting. |
| `session` | `Optional[BaseSession]` | no | `None` | A session object for the 'bria-rmbg' model. When `None`, `new_session("bria-rmbg", *args, **kwargs)` is called. |
| `only_mask` | `bool` | no | `False` | Whether to return only the binary masks. |
| `post_process_mask` | `bool` | no | `False` | Whether to post-process the masks (morphological opening + Gaussian smoothing via `post_process`). |
| `decontaminate` | `bool` | no | `False` | Whether to remove the background color fringing left on soft edges. Ignored when `alpha_matting` is on. |
| `vitmatte` | `bool` | no | `False` | Whether to refine the mask with ViTMatte, which recovers more soft edge detail than alpha matting. Takes precedence over `alpha_matting`. |
| `vitmatte_model` | `Optional[str]` | no | `None` | Which ViTMatte checkpoint to use: `small-distinctions-646` (default), `small-composition-1k`, `base-distinctions-646`, or `base-composition-1k`. |
| `bgcolor` | `Optional[Tuple[int, int, int, int]]` | no | `None` | RGBA background color for the cutout image. Not applied when `only_mask` is set. |
| `force_return_bytes` | `bool` | no | `False` | Force the cutout image to be returned as PNG-encoded bytes. |
| `*args` | `Optional[Any]` | no | — | Additional positional arguments. |
| `**kwargs` | `Optional[Any]` | no | — | Additional keyword arguments; `putalpha` is popped and forwarded to the cutout helpers. |

--------------------------------

### remove(...) options

Source: https://github.com/danielgatis/rembg

Documentation for the `rembg.bg.remove` function parameters. It accepts various options for background removal, including alpha matting, mask processing, and color replacement.

```APIDOC
## remove(...) options

### Description
`rembg.bg.remove` accepts the documented parameters in [api-reference/bg.md](api-reference/bg.md). Notably: `alpha_matting`, `alpha_matting_foreground_threshold` (240), `alpha_matting_background_threshold` (10), `alpha_matting_erode_size` (10), `only_mask`, `post_process_mask`, `decontaminate`, `vitmatte`, `vitmatte_model`, `bgcolor` (RGBA tuple), `force_return_bytes`, `putalpha` (via kwargs).

### Parameters
#### Request Body
- `alpha_matting` (boolean) - Optional - Use alpha matting.
- `alpha_matting_foreground_threshold` (integer) - Optional - Trimap fg threshold (default 240).
- `alpha_matting_background_threshold` (integer) - Optional - Trimap bg threshold (default 10).
- `alpha_matting_erode_size` (integer) - Optional - Erode size (default 10).
- `only_mask` (boolean) - Optional - Output only the mask.
- `post_process_mask` (boolean) - Optional - Post process the mask.
- `decontaminate` (boolean) - Optional - Remove background color fringing.
- `vitmatte` (boolean) - Optional - Refine edges with ViTMatte.
- `vitmatte_model` (string) - Optional - ViTMatte model.
- `bgcolor` (tuple) - Optional - Background color (RGBA) to replace removed background.
- `force_return_bytes` (boolean) - Optional - Force return bytes.
- `putalpha` (boolean) - Optional - Add alpha channel (via kwargs).
```
