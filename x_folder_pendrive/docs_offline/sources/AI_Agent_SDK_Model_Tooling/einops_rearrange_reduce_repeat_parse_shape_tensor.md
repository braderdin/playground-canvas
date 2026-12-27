# einops — rearrange reduce repeat parse_shape tensor

- Category: AI_Agent_SDK_Model_Tooling
- Library ID: /arogozhnikov/einops
- Source: Context7 MCP

### parse_shape(x, pattern)

Source: https://github.com/arogozhnikov/einops/blob/main/docs_src/api/parse_shape.md

Parses a tensor shape into a dictionary mapping axis names to their lengths. The pattern uses space-separated names for axes, with underscore used to skip dimensions during parsing.

```APIDOC
## parse_shape(x, pattern)

### Description
Parses a tensor shape to a dictionary mapping axes names to their lengths. The output can be used to specify axes_lengths for other operations.

### Method
Function call

### Signature
```python
def parse_shape(x: Tensor, pattern: str) -> dict
```

### Parameters
- **x** (Tensor) - Required - Tensor of any supported framework
- **pattern** (str) - Required - Space separated names for axes, underscore means skip axis

### Returns
- **dict** - Maps axes names to their lengths. For symbolic frameworks may return symbols, not integers.

### Request Example
```python
>>> x = np.zeros([2, 3, 5, 7])
>>> parse_shape(x, 'batch _ h w')
{'batch': 2, 'h': 5, 'w': 7}
```

### Response Example
```python
{'batch': 2, 'h': 5, 'w': 7}
```
```

--------------------------------

### einops.reduce

Source: https://github.com/arogozhnikov/einops/blob/main/docs_src/api/reduce.md

Combines rearrangement and reduction using reader-friendly notation. It reduces a tensor along specified axes as defined by the pattern and reduction operation.

```APIDOC
## einops.reduce

### Description
Combines rearrangement and reduction using reader-friendly notation. It reduces a tensor along specified axes as defined by the pattern and reduction operation.

### Method
Function call

### Endpoint
`einops.reduce(tensor, pattern, reduction, **axes_lengths)`

### Parameters
- **tensor** (Tensor | list[Tensor]) - Required - Tensor of any supported library (e.g. numpy.ndarray, tensorflow, pytorch). List of tensors is also accepted, those should be of the same type and shape.
- **pattern** (string) - Required - Reduction pattern.
- **reduction** (Reduction) - Required - One of available reductions ('min', 'max', 'sum', 'mean', 'prod', 'any', 'all'). Alternatively, a callable f(tensor, reduced_axes) -> tensor can be provided. This allows using various reductions like: np.max, np.nanmean, tf.reduce_logsumexp, torch.var, etc.
- **axes_lengths** (Size) - Optional - Any additional specifications for dimensions.

### Returns
- **tensor** (Tensor) - Tensor of the same type as input.

### Request Example
```python
>>> x = np.random.randn(100, 32, 64)

# perform max-reduction on the first axis
# Axis t does not appear on RHS - thus we reduced over t
>>> y = reduce(x, 't b c -> b c', 'max')

# same as previous, but using verbose names for axes
>>> y = reduce(x, 'time batch channel -> batch channel', 'max')

# let's pretend now that x is a batch of images
# with 4 dims: batch=10, height=20, width=30, channel=40
>>> x = np.random.randn(10, 20, 30, 40)

# 2d max-pooling with kernel size = 2 * 2 for image processing
>>> y1 = reduce(x, 'b c (h1 h2) (w1 w2) -> b c h1 w1', 'max', h2=2, w2=2)

# same as previous, using anonymous axes,
# note: only reduced axes can be anonymous
>>> y1 = reduce(x, 'b c (h1 2) (w1 2) -> b c h1 w1', 'max')

# adaptive 2d max-pooling to 3 * 4 grid,
# each element is max of 10x10 tile in the original tensor.
>>> reduce(x, 'b c (h1 h2) (w1 w2) -> b c h1 w1', 'max', h1=3, w1=4).shape
(10, 20, 3, 4)

# Global average pooling
>>> reduce(x, 'b c h w -> b c', 'mean').shape
(10, 20)

# subtracting mean over batch for each channel;
# similar to x - np.mean(x, axis=(0, 2, 3), keepdims=True)
>>> y = x - reduce(x, 'b c h w -> 1 c 1 1', 'mean')

# Subtracting per-image mean for each channel
>>> y = x - reduce(x, 'b c h w -> b c 1 1', 'mean')

# same as previous, but using empty compositions
>>> y = x - reduce(x, 'b c h w -> b c () ()', 'mean')
```
```

--------------------------------

### einops.parse_shape

Source: https://github.com/arogozhnikov/einops/blob/main/docs_src/api/parse_shape.md

Parse a tensor shape to dictionary mapping axes names to their lengths.

```python
# Use underscore to skip the dimension in parsing.
>>> x = np.zeros([2, 3, 5, 7])
>>> parse_shape(x, 'batch _ h w')
{'batch': 2, 'h': 5, 'w': 7}

# `parse_shape` output can be used to specify axes_lengths for other operations:
>>> y = np.zeros([700])
>>> rearrange(y, '(b c h w) -> b c h w', **parse_shape(x, 'b _ h w')).shape
(2, 10, 5, 7)

```

For symbolic frameworks may return symbols, not integers.

Parameters:
    x: tensor of any supported framework
    pattern: str, space separated names for axes, underscore means skip axis

Returns:
    dict, maps axes names to their lengths

--------------------------------

### parse_shape usage example

Source: https://github.com/arogozhnikov/einops/blob/main/docs_src/api/parse_shape.md

Shows how to use parse_shape to extract axis lengths from a tensor, skipping dimensions with underscore. The output can be used as axes_lengths for other operations like rearrange.

```python
# Use underscore to skip the dimension in parsing.
>>> x = np.zeros([2, 3, 5, 7])
>>> parse_shape(x, 'batch _ h w')
{'batch': 2, 'h': 5, 'w': 7}

# `parse_shape` output can be used to specify axes_lengths for other operations:
>>> y = np.zeros([700])
>>> rearrange(y, '(b c h w) -> b c h w', **parse_shape(x, 'b _ h w')).shape
(2, 10, 5, 7)
```

--------------------------------

### Core Operations: rearrange, reduce, repeat

Source: https://github.com/arogozhnikov/einops/blob/main/README.md

Use these three core operations for element rearrangement, reduction, and repetition. The pattern strings define axis transformations, and reduce supports additional parameters like h2 and w2 for reduction factors.

```python
from einops import rearrange, reduce, repeat
# rearrange elements according to the pattern
output_tensor = rearrange(input_tensor, 't b c -> b c t')
# combine rearrangement and reduction
output_tensor = reduce(input_tensor, 'b c (h h2) (w w2) -> b h w c', 'mean', h2=2, w2=2)
# copy along a new axis
output_tensor = repeat(input_tensor, 'h w -> h w c', c=3)
```
