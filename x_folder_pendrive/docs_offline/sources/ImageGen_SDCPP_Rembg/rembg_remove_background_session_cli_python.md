# rembg — remove background session cli python

- Category: ImageGen_SDCPP_Rembg
- Library ID: /danielgatis/rembg
- Source: Context7 MCP

### withoutbg: new_session and remove

Source: https://github.com/danielgatis/rembg

Create a session for the withoutbg cloud model and remove the background from an image. The API key can be provided via the environment or explicitly.

```APIDOC
### Description
Create a session for the withoutbg cloud model and remove the background from an image.

### Method
POST

### Endpoint
https://api.withoutbg.com/v1.0/alpha-channel

### Parameters
#### Request Body
- multipart form data with the image file

#### Headers
- `X-API-Key` (string) - Required - API key for authentication

### Response
#### Success Response (200)
- Returns the alpha mask directly

### Request Example
```python
from rembg import remove, new_session

# API key from the environment (50 free credits at https://withoutbg.com/signup?ref=rembg)
session = new_session("withoutbg")

# or explicitly
session = new_session("withoutbg", api_key="sk_...", timeout=90)

with open("input.png", "rb") as i:
    output = remove(i.read(), session=session)
```

```bash
export WITHOUTBG_API_KEY=sk_...
rembg i -m withoutbg input.png output.png
rembg i -m withoutbg -x '{"api_key":"sk_..."}' input.png output.png
```
```

--------------------------------

### Guide: cloud sessions (withoutbg, atlascloud) > withoutbg > Setup

Source: https://github.com/danielgatis/rembg

```python
from rembg import remove, new_session

# API key from the environment (50 free credits at https://withoutbg.com/signup?ref=rembg)
session = new_session("withoutbg")

# or explicitly
session = new_session("withoutbg", api_key="sk_...", timeout=90)

with open("input.png", "rb") as i:
    output = remove(i.read(), session=session)
```

```bash
export WITHOUTBG_API_KEY=sk_...
rembg i -m withoutbg input.png output.png
rembg i -m withoutbg -x '{"api_key":"sk_..."}' input.png output.png
```

--------------------------------

### atlascloud: new_session and remove

Source: https://github.com/danielgatis/rembg

Create a session for the atlascloud cloud model and remove the background from an image. The flow is asynchronous and polls for the result.

```APIDOC
### Description
Create a session for the atlascloud cloud model and remove the background from an image. The flow is asynchronous and polls for the result.

### Method
POST

### Endpoint
https://api.atlascloud.ai/api/v1/model/generateImage

### Parameters
#### Request Body
- `model` (string) - Required - Atlas Cloud model id
- `image` (string) - Required - Data URL of the image
- `enable_base64_output` (boolean) - Required - Set to false

### Response
#### Success Response (200)
- Returns a prediction ID

### Request Example
```python
from rembg import remove, new_session

# ATLASCLOUD_API_KEY from the environment, default model
session = new_session("atlascloud")

# explicit key, model and longer polling window
session = new_session(
    "atlascloud",
    api_key="apikey-...",
    model="midjourney/v8.1/remove-background",
    poll_timeout=300,
)

output = remove(open("input.png", "rb").read(), session=session)
```

```bash
export ATLASCLOUD_API_KEY=apikey-...
rembg i -m atlascloud input.png output.png
rembg i -m atlascloud -x '{"model": "midjourney/v8.1/remove-background"}' input.png output.png
```
```

--------------------------------

### CLI with decontamination flag

Source: https://github.com/danielgatis/rembg

Custom sessions support all remove options, including decontamination (-dc). The model_path is passed via -x as a JSON object.

```bash
rembg i -m u2net_custom -x '{"model_path": "~/.rembg/models/u2net_custom/m.onnx"}' -dc input.png out.png
```

--------------------------------

### Batch processing with session reuse

Source: https://github.com/danielgatis/rembg/blob/main/README.md

Processes multiple PNG files in a folder, reusing a session for performance. The new_session() function creates a session, and remove() accepts a session parameter to avoid reloading the model for each image.

```python
from pathlib import Path
from rembg import remove, new_session

session = new_session()

for file in Path('path/to/folder').glob('*.png'):
    input_path = str(file)
    output_path = str(file.parent / (file.stem + ".out.png"))

    with open(input_path, 'rb') as i:
        with open(output_path, 'wb') as o:
            input = i.read()
            output = remove(input, session=session)
            o.write(output)
```
