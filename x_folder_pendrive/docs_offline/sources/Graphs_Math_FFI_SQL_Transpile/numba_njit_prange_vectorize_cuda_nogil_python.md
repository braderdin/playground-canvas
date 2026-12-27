# numba — njit prange vectorize cuda nogil python

- Category: Graphs_Math_FFI_SQL_Transpile
- Library ID: /numba/numba
- Source: Context7 MCP

### Parallel loop with reduction using prange

Source: https://github.com/numba/numba/blob/main/docs/source/user/parallel.rst

Use prange with parallel=True to parallelize a loop with an automatic reduction. The reduction variable s is updated with += using its previous value; the initial value is inferred. Without parallel=True, prange behaves like range.

```Python
from numba import njit, prange

@njit(parallel=True)
def prange_test(A):
    s = 0
    # Without "parallel=True" in the jit-decorator
    # the prange statement is equivalent to range
    for i in prange(A.shape[0]):
        s += A[i]
    return s
```

--------------------------------

### Using target='cuda' with @numba.vectorize

Source: https://github.com/numba/numba/blob/main/docs/source/reference/jit-compilation.rst

Uses the CUDA backend for the vectorized function by setting target='cuda'.

```python
@vectorize(["float64(float64)", "float32(float32)"], target='cuda')
def f(x): ...
```

--------------------------------

### vectorize

Source: https://github.com/numba/numba/blob/main/docs/source/user/vectorize.rst

The [`vectorize()`](../reference/jit-compilation.md#numba.vectorize) decorator supports multiple ufunc targets:

| Target   | Description                                                                                                                                 |
|----------|---------------------------------------------------------------------------------------------------------------------------------------------|
| cpu      | Single-threaded CPU                                                                                                                         |
| parallel | Multi-core CPU                                                                                                                              |
| cuda     | CUDA GPU<br/><br/>#### NOTE<br/>This creates an *ufunc-like* object.<br/>See [documentation for CUDA ufunc](../cuda/ufunc.html) for detail. |

--------------------------------

### Enable parallel=True for automatic parallelization

Source: https://github.com/numba/numba/blob/main/docs/source/user/performance-tips.rst

Shows how adding parallel=True to @njit compiles a version that runs on multiple native threads without the GIL. The example computes cos(x)^2 + sin(x)^2 and runs approximately 5x faster than the NumPy equivalent and 6x faster than standard @njit.

```python
@njit(parallel=True)
def ident_parallel(x):
    return np.cos(x) ** 2 + np.sin(x) ** 2
```

--------------------------------

### Basic CUDA ufunc example with vectorize

Source: https://github.com/numba/numba/blob/main/docs/source/cuda/ufunc.rst

Defines a CUDA ufunc using @vectorize with target='cuda' to compute the discriminant. The ufunc accepts float32 and float64 signatures and can be called with NumPy arrays. The result is printed to the console.

```python
import math
from numba import vectorize, cuda
import numpy as np

@vectorize(['float32(float32, float32, float32)',
            'float64(float64, float64, float64)'],
           target='cuda')
def cu_discriminant(a, b, c):
    return math.sqrt(b ** 2 - 4 * a * c)

N = 10000
dtype = np.float32

# prepare the input
A = np.array(np.random.sample(N), dtype=dtype)
B = np.array(np.random.sample(N) + 10, dtype=dtype)
C = np.array(np.random.sample(N), dtype=dtype)

D = cu_discriminant(A, B, C)

print(D)  # print result
```
