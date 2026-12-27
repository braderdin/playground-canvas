# safetensors — save_file load_file safe_open torch numpy python

- Category: AI_Agent_SDK_Model_Tooling
- Library ID: /safetensors/safetensors
- Source: Context7 MCP

### Save and load tensors with safetensors

Source: https://github.com/safetensors/safetensors/blob/main/README.md

Use save_file to write tensors to a .safetensors file and safe_open to read them back.

```python
import torch
from safetensors import safe_open
from safetensors.torch import save_file

tensors = {
   "weight1": torch.zeros((1024, 1024)),
   "weight2": torch.zeros((1024, 1024))
}
save_file(tensors, "model.safetensors")

tensors = {}
with safe_open("model.safetensors", framework="pt", device="cpu") as f:
   for key in f.keys():
       tensors[key] = f.get_tensor(key)
```

--------------------------------

### Save and load PyTorch tensors with safetensors

Source: https://github.com/safetensors/safetensors/blob/main/bindings/python/README.md

Save and load tensors using the PyTorch API of safetensors. The example creates a dictionary of PyTorch tensors, saves them to a file, and then loads them back.

```python
from safetensors.torch import save_file, load_file
import torch

tensors = {"a": torch.zeros((2, 2)), "b": torch.zeros((2, 3), dtype=torch.uint8)}

save_file(tensors, "./model.safetensors")


# Now loading
loaded = load_file("./model.safetensors")
```

--------------------------------

### Usage > Numpy

Source: https://github.com/safetensors/safetensors/blob/main/bindings/python/README.md

```python
from safetensors.numpy import save_file, load_file
import numpy as np

tensors = {"a": np.zeros((2, 2)), "b": np.zeros((2, 3), dtype=np.uint8)}

save_file(tensors, "./model.safetensors")


# Now loading
loaded = load_file("./model.safetensors")
```

--------------------------------

### safetensors > Safetensors > Getting started

Source: https://github.com/safetensors/safetensors/blob/main/README.md

```python
import torch
from safetensors import safe_open
from safetensors.torch import save_file

tensors = {
   "weight1": torch.zeros((1024, 1024)),
   "weight2": torch.zeros((1024, 1024))
}
save_file(tensors, "model.safetensors")

tensors = {}
with safe_open("model.safetensors", framework="pt", device="cpu") as f:
   for key in f.keys():
       tensors[key] = f.get_tensor(key)
```

--------------------------------

### safetensors.torch.load_file

Source: https://github.com/safetensors/safetensors/blob/main/docs/source/api/torch.mdx

Loads a safetensors file from disk and returns a dictionary of tensors.

```APIDOC
## safetensors.torch.load_file

### Description
Loads a safetensors file from disk and returns a dictionary of tensors.

### Method
load_file

### Signature
load_file(filename, device='cpu')

### Parameters
- **filename** (str) - Required - The path to the safetensors file.
- **device** (str) - Optional - The device on which to load the tensors (default: 'cpu').

### Returns
- **dict** - A dictionary mapping tensor names to tensors.
```
