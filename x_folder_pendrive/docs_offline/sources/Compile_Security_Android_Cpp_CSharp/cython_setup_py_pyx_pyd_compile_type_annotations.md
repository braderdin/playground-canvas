# cython — setup.py pyx pyd compile type annotations

- Category: Compile_Security_Android_Cpp_CSharp
- Library ID: /cython/cython
- Source: Context7 MCP

### setup.py for compiling with Cython (Cython)

Source: https://github.com/cython/cython/blob/master/docs/src/tutorial/cython_tutorial.rst

Build configuration that compiles both the Cython code file (primes.pyx) and the plain Python module (primes_python_compiled.py) using cythonize, and includes the original Python module as a py_module. Enables HTML annotation output.

```python
from setuptools import setup
from Cython.Build import cythonize

setup(
    ext_modules=cythonize(
        ['primes.pyx',                  # Cython code file with primes() function
         'primes_python_compiled.py'],  # Python code file with primes() function
        annotate=True),                 # enables generation of the html annotation file
    py_modules=["primes_python.py"],    # Tells setuptools to include this Python module as well
)
```

--------------------------------

### Basic setup.py with cythonize

Source: https://github.com/cython/cython/blob/master/docs/src/userguide/compilation_setuptools.rst

Minimal setup.py that compiles a single Cython file (example.pyx) into an extension using cythonize. Requires setuptools and Cython. To compile in-place, run 'python setup.py build_ext --inplace'.

```python
from setuptools import setup
from Cython.Build import cythonize

setup(
    ext_modules = cythonize("example.pyx")
)
```

--------------------------------

### Basic setup.py for Cython

Source: https://github.com/cython/cython/blob/master/docs/src/tutorial/clibraries.rst

Basic setuptools script to compile a Cython module written in Cython syntax. Uses the 'queue.pyx' source file.

```cython
from setuptools import Extension, setup
from Cython.Build import cythonize

setup(
    ext_modules = cythonize([Extension("queue", ["queue.pyx"])])
)
```

--------------------------------

### Setup Script for Cython Module (setup.py)

Source: https://github.com/cython/cython/blob/master/docs/src/quickstart/build.rst

A setuptools script that compiles the hello.pyx file into an extension module. Run with `python setup.py build_ext --inplace`.

```cython
from setuptools import setup
from Cython.Build import cythonize

setup(
    name='Hello world app',
    ext_modules=cythonize("hello.pyx"),
)

```

--------------------------------

### Setup.py for compiling a Cython module

Source: https://github.com/cython/cython/blob/master/docs/src/userguide/wrapping_CPlusPlus.rst

Required setup.py file to compile a Cython module. Run `$ python setup.py build_ext --inplace` to build the extension.

```cython
from setuptools import setup

from Cython.Build import cythonize

setup(ext_modules=cythonize("rect.pyx"))
```
