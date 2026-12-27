# numpy — array indexing broadcasting dot linalg norm cosine

- Category: AI_Inference_Hybrid_Search
- Library ID: /numpy/numpy
- Source: Context7 MCP

### numpy.linalg.norm implementation

Source: https://github.com/numpy/numpy/blob/main/numpy/linalg/_linalg.py

Computes matrix or vector norms of an array: it casts the input to a floating-point array and handles the default fast cases (Frobenius/2-norm for 2-D, 2-norm for 1-D, or the plain 2-norm when ord is None) by computing sqrt(x dot x) after raveling, with keepdims support.

```python
    x = asarray(x)

    if not issubclass(x.dtype.type, (inexact, object_)):
        x = x.astype(float)

    # Immediately handle some default, simple, fast, and common cases.
    if axis is None:
        ndim = x.ndim
        if (
            (ord is None) or
            (ord in ('f', 'fro') and ndim == 2) or
            (ord == 2 and ndim == 1)
        ):
            x = x.ravel(order='K')
            if isComplexType(x.dtype.type):
                x_real = x.real
                x_imag = x.imag
                sqnorm = x_real.dot(x_real) + x_imag.dot(x_imag)
            else:
                sqnorm = x.dot(x)
            ret = sqrt(sqnorm)
            if keepdims:
                ret = ret.reshape(ndim * [1])
            return ret
```

--------------------------------

### Default 2-norm computed via a dot product

Source: https://github.com/numpy/numpy/blob/main/numpy/linalg/_linalg.py

Fast path in numpy.linalg.norm for the common cases (ord=None, Frobenius norm of 2-D, or 2-norm of 1-D input): it ravels the input and computes the norm as sqrt(x.dot(x)), using a dot product (x_real.dot(x_real) + x_imag.dot(x_imag)) for complex types. This is the code that computes the default vector/matrix 2-norm in NumPy.

```python
    # Immediately handle some default, simple, fast, and common cases.
    if axis is None:
        ndim = x.ndim
        if (
            (ord is None) or
            (ord in ('f', 'fro') and ndim == 2) or
            (ord == 2 and ndim == 1)
        ):
            x = x.ravel(order='K')
            if isComplexType(x.dtype.type):
                x_real = x.real
                x_imag = x.imag
                sqnorm = x_real.dot(x_real) + x_imag.dot(x_imag)
            else:
                sqnorm = x.dot(x)
            ret = sqrt(sqnorm)
            if keepdims:
                ret = ret.reshape(ndim * [1])
            return ret
```

--------------------------------

### Partial indexing with one index array

Source: https://github.com/numpy/numpy/blob/main/doc/source/user/basics.indexing.rst

Using a single index array on a multidimensional array selects rows and returns an array with the remaining dimensions.

```python
>>> y[np.array([0, 2, 4])]
array([[ 0,  1,  2,  3,  4,  5,  6],
       [14, 15, 16, 17, 18, 19, 20],
       [28, 29, 30, 31, 32, 33, 34]])
```

--------------------------------

### Advanced indexing broadcast equivalence

Source: https://github.com/numpy/numpy/blob/main/doc/source/user/basics.indexing.rst

Advanced indices are broadcast and iterated as one. The result shape matches the broadcasted index array shapes.

```python
result[i_1, ..., i_M] == x[ind_1[i_1, ..., i_M], ind_2[i_1, ..., i_M],
                           ..., ind_N[i_1, ..., i_M]]
```

--------------------------------

### Integer array indexing

Source: https://github.com/numpy/numpy/blob/main/doc/source/user/basics.indexing.rst

When the index consists of as many integer arrays as dimensions of the array
being indexed, the indexing is straightforward, but different from slicing.

Advanced indices always are [broadcast](basics.broadcasting.md#basics-broadcasting) and
iterated as *one*:
