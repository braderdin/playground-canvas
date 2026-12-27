# sympy — symbols Eq solve diff integrate simplify lambdify

- Category: Graphs_Math_FFI_SQL_Transpile
- Library ID: /sympy/sympy
- Source: Context7 MCP

### lambdify(args, expr, modules=None, printer=None, use_imps=True, dummify=False, cse=False, docstring_limit=1000)

Source: https://github.com/sympy/sympy/blob/master/doc/src/modules/utilities/lambdify.rst

Converts a SymPy expression into a function that allows for fast numeric evaluation. This is the primary function for turning symbolic expressions into callable numerical functions.

```APIDOC
## lambdify(args, expr, modules=None, printer=None, use_imps=True, dummify=False, cse=False, docstring_limit=1000)

### Description
Converts a SymPy expression into a function that allows for fast numeric evaluation.

### Method
Function call

### Signature
`lambdify(args, expr, modules=None, printer=None, use_imps=True, dummify=False, cse=False, docstring_limit=1000)`

### Parameters
- **args** - Required - Variables to be used in the lambda function.
- **expr** - Required - SymPy expression to be converted.
- **modules** (optional) - Modules to use for numerical evaluation.
- **printer** (optional) - Custom printer for the expression.
- **use_imps** (optional, default True) - Whether to use implemented functions.
- **dummify** (optional, default False) - Whether to dummify variables.
- **cse** (optional, default False) - Whether to use common subexpression elimination.
- **docstring_limit** (optional, default 1000) - Limit for docstring generation.

### Returns
A lambda function that evaluates the expression numerically.
```

--------------------------------

### Convert symbolic expression to numeric function with lambdify

Source: https://github.com/sympy/sympy/blob/master/doc/src/explanation/best-practices.md

Shows the typical workflow: construct a symbolic expression, differentiate it, convert to a numeric function with lambdify, then evaluate on a NumPy array. The output is a NumPy array of numerical results.

```python
>>> # First symbolically construct the expression you are interested in with SymPy
>>> from sympy import diff, sin, exp, lambdify, symbols
>>> x = symbols('x')
>>> expr = diff(sin(x)*exp(x**2), x)

>>> # Then convert it to a numeric function with lambdify()
>>> f = lambdify(x, expr)

>>> # Now use this function with NumPy
>>> import numpy as np
>>> a = np.linspace(0, 10)
>>> f(a) # doctest: +SKIP
[ 1.00000000e+00  1.10713341e+00  1.46699555e+00 ... -3.15033720e+44]
```

--------------------------------

### sp.integrate: public integration function handling dependent limits

Source: https://github.com/sympy/sympy/blob/master/sympy/integrals/integrals.py

The top-level integrate() function that sp.integrate refers to (sympy/integrals/__init__ -> integrals.integrate). Its docstring documents the definite-integral limit syntax (symbol, a, b) where the bounds may depend on other symbols, with the example integrate(log(x), (x, 1, a)) -> a*log(a) - a + 1. The body builds an Integral and calls doit() to produce the exact symbolic result. Lines elided from the middle of the docstring are marked with '# ...' exactly as required; all shown lines are verbatim from the file.

```python
def integrate(function, *symbols: SymbolLimits, meijerg=None, conds='piecewise',
                        risch=None, heurisch=None, manual=None, **kwargs):
    """integrate(f, var, ...)
# ...
    var can be:

    - a symbol                   -- indefinite integration
    - a tuple (symbol, a)        -- indefinite integration with result
                                    given with ``a`` replacing ``symbol``
    - a tuple (symbol, a, b)     -- definite integration
# ...
    >>> integrate(log(x), (x, 1, a))
    a*log(a) - a + 1
# ...
    """
    doit_flags = {
        'deep': False,
        'meijerg': meijerg,
        'conds': conds,
        'risch': risch,
        'heurisch': heurisch,
        'manual': manual
        }

    integral = Integral(function, *symbols, **kwargs)

    if isinstance(integral, Integral):
        return integral.doit(**doit_flags)
    else:
        new_args = [a.doit(**doit_flags) if isinstance(a, Integral) else a
            for a in integral.args]
        return integral.func(*new_args)
```

--------------------------------

### Solve equation in Eq form using solve and solveset

Source: https://github.com/sympy/sympy/blob/master/doc/src/guides/solving/solve-equation-algebraically.md

Put the equation into Eq form, then solve the Eq with solve and solveset. This approach helps prevent sign errors when subtracting one side from the other.

```python
>>> from sympy import Eq, solve, solveset
>>> from sympy.abc import x, y
>>> eqn = Eq(x**2, y)
>>> eqn
Eq(x**2, y)
>>> solutions = solve(eqn, x, dict=True)
>>> print(solutions)
[{x: -sqrt(y)}, {x: sqrt(y)}]
>>> solutions_set = solveset(eqn, x)
>>> print(solutions_set)
{-sqrt(y), sqrt(y)}
>>> for solution_set in solutions_set:
...     print(solution_set)
sqrt(y)
-sqrt(y)
```

--------------------------------

### Lambdify expression with numpy backend

Source: https://github.com/sympy/sympy/blob/master/doc/src/modules/numeric-computation.rst

Lambdify with the numpy backend to generate a function that can operate on numpy arrays. This provides vectorized ufuncs backed by compiled C code, offering a considerable speedup for array-based data, though it incurs a few microseconds of overhead.

```python
>>> from sympy import *
>>> from sympy.abc import x
>>> expr = sin(x)/x
>>> f = lambdify(x, expr, "numpy")

>>> import numpy
>>> data = numpy.linspace(1, 10, 10000)
>>> f(data)
[ 0.84147098  0.84119981  0.84092844 ... -0.05426074 -0.05433146
 -0.05440211]
```
