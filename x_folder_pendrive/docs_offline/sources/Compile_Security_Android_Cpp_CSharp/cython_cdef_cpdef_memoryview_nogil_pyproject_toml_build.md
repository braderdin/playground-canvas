# cython — cdef cpdef memoryview nogil pyproject.toml build

- Category: Compile_Security_Android_Cpp_CSharp
- Library ID: /cython/cython
- Source: Context7 MCP

### Experimental pyproject.toml extensions

Source: https://github.com/cython/cython/blob/master/docs/src/userguide/compilation_setuptools.rst

Experimental support for extensions in pyproject.toml (instead of setup.py) added in setuptools 74.1.0. Use any build frontend, e.g., 'python -m build'.

```toml
[build-system]
requires = ["setuptools", "cython"]
build-backend = "setuptools.build_meta"

[project]
name = "mylib-foo"
version = "0.42"

[tool.setuptools]
ext-modules = [
  {name = "example", sources = ["example.pyx"]}
]
```

--------------------------------

### Declarative syntax in pyproject.toml

Source: https://github.com/cython/cython/blob/master/docs/src/userguide/compilation_setuptools.rst

Declarative setuptools configuration for building a Cython extension module without a setup.py file. Requires setuptools and Cython in the build system. Define the extension module name and sources under [tool.setuptools] ext-modules.

```toml
# pyproject.toml
[build-system]
requires = ["setuptools", "cython"]
build-backend = "setuptools.build_meta"

[project]
name = "cython-example"  # as it would appear on PyPI
version = "0.1"

[tool.setuptools]
ext-modules = [
    {name = "cython_example.example", sources = ["example.pyx"]}
]
```

--------------------------------

### Compiling with Meson

Source: https://github.com/cython/cython/blob/master/docs/src/userguide/compilation_meson.rst

You need two files (plus your Cython source).
First is `pyproject.toml` which specifies the build
backend and dependencies, and contains the your project-level metadata:

```cython
[build-system]
build-backend = 'mesonpy'
requires = ['meson-python', 'cython']

[project]
name = 'example'
version = '1.0.0'
```

--------------------------------

### pyproject.toml for meson-python build backend

Source: https://github.com/cython/cython/blob/master/docs/src/userguide/compilation_meson.rst

Specifies the build backend and dependencies for building a Cython module with Meson. Required file alongside meson.build and the Cython source.

```cython
[build-system]
build-backend = 'mesonpy'
requires = ['meson-python', 'cython']

[project]
name = 'example'
version = '1.0.0'
```

--------------------------------

### nogil memoryview sum3d in Cython

Source: https://github.com/cython/cython/blob/master/docs/src/userguide/memoryviews.rst

Defines a cpdef function with nogil that sums a 3D memoryview. Memoryview indexing, slicing, and transposing do not require the GIL.

```cython
cpdef int sum3d(int[:, :, :] arr) nogil:
    ...
```
