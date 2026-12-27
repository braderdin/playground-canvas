# python — functions args kwargs lambda decorators closures scope

- Category: Core_Python_Logic
- Library ID: /python/cpython
- Source: Context7 MCP

### Return function using lambda expression

Source: https://github.com/python/cpython/blob/main/Doc/tutorial/controlflow.rst

Lambda functions are small anonymous functions restricted to a single expression. They can reference variables from their containing scope.

```python
>>> def make_incrementor(n):
...     return lambda x: x + n
...
>>> f = make_incrementor(42)
>>> f(0)
42
>>> f(1)
43
```

--------------------------------

### Passing optional and keyword arguments using *args and **kwargs

Source: https://github.com/python/cpython/blob/main/Doc/faq/programming.rst

Shows how to collect positional and keyword arguments with *args and **kwargs in a function definition, then forward them to another function. Useful for wrapping or delegating calls while preserving arguments.

```python3
def f(x, *args, **kwargs):
    ...
    kwargs['width'] = '14.3c'
    ...
    g(x, *args, **kwargs)
```

--------------------------------

### Closure Variable Example with nonlocal

Source: https://github.com/python/cpython/blob/main/Doc/glossary.rst

Demonstrates a closure variable x defined in an outer scope and referenced in a nested function. The nonlocal keyword allows write access to x, making it a closure variable, while print is a free variable but not a closure variable.

```python3
def outer():
    x = 0
    def inner():
        nonlocal x
        x += 1
        print(x)
    return inner
```

--------------------------------

### Using @functools.wraps to preserve metadata in a decorator

Source: https://github.com/python/cpython/blob/main/Doc/library/functools.rst

Apply @wraps(f) inside a decorator to copy __name__ and __doc__ from the wrapped function. Without it, the wrapper's name would be 'wrapper' and the original docstring would be lost.

```python3
>>> from functools import wraps
>>> def my_decorator(f):
...     @wraps(f)
...     def wrapper(*args, **kwds):
...         print('Calling decorated function')
...         return f(*args, **kwds)
...     return wrapper
...
>>> @my_decorator
... def example():
...     """Docstring"""
...     print('Called example function')
...
>>> example()
Calling decorated function
Called example function
>>> example.__name__
'example'
>>> example.__doc__
'Docstring'
```

--------------------------------

### Use functools.wraps as a decorator to copy wrapped function metadata

Source: https://github.com/python/cpython/blob/main/Doc/whatsnew/2.5.rst

An alternative to update_wrapper, functools.wraps is a decorator applied to the wrapper function to copy the wrapped function's information. It simplifies writing well-behaved decorators.

```python
def my_decorator(f):
    @functools.wraps(f)
    def wrapper(*args, **kwds):
        print 'Calling decorated function'
        return f(*args, **kwds)
    return wrapper
```
