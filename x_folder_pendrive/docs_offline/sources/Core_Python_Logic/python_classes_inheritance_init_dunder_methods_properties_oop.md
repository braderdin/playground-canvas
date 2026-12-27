# python — classes inheritance __init__ dunder methods properties oop

- Category: Core_Python_Logic
- Library ID: /python/cpython
- Source: Context7 MCP

### Property getter, setter, and deleter decorators

Source: https://github.com/python/cpython/blob/main/Doc/whatsnew/2.6.rst

Properties now have @getter, @setter, and @deleter decorators for adding methods to an existing property. The example shows a class C with a property and class D overriding the getter and setter.

```python
class C(object):
    @property
    def x(self):
        return self._x

    @x.setter
    def x(self, value):
        self._x = value

    @x.deleter
    def x(self):
        del self._x

class D(C):
    @C.x.getter
    def x(self):
        return self._x * 2

    @x.setter
    def x(self, value):
        self._x = value / 2
```

--------------------------------

### Special method names > Basic customization > object.__init__(self)

Source: https://github.com/python/cpython/blob/main/Doc/reference/datamodel.rst

Called after the instance has been created (by [`__new__()`](#object.__new__)), but before
it is returned to the caller.  The arguments are those passed to the
class constructor expression.  If a base class has an [`__init__()`](#object.__init__)
method, the derived class’s [`__init__()`](#object.__init__) method, if any, must explicitly
call it to ensure proper initialization of the base class part of the
instance; for example: `super().__init__([args...])`.

Because [`__new__()`](#object.__new__) and [`__init__()`](#object.__init__) work together in constructing
objects ([`__new__()`](#object.__new__) to create it, and [`__init__()`](#object.__init__) to customize it),
no non-`None` value may be returned by [`__init__()`](#object.__init__); doing so will
cause a [`TypeError`](../builtins/exceptions.md#TypeError) to be raised at runtime.

--------------------------------

### __init__ Method Definition

Source: https://github.com/python/cpython/blob/main/Doc/tutorial/classes.rst

Defines an __init__ method to initialize instances with a data attribute. When a class defines __init__, instantiation automatically invokes it.

```python3
def __init__(self):
    self.data = []
```

--------------------------------

### Call base class __init__ from __post_init__

Source: https://github.com/python/cpython/blob/main/Doc/library/dataclasses.rst

The generated __init__ does not call base class __init__. Call it explicitly in __post_init__ when needed.

```python
class Rectangle:
    def __init__(self, height, width):
        self.height = height
        self.width = width

@dataclass
class Square(Rectangle):
    side: float

    def __post_init__(self):
        super().__init__(self.side, self.side)
```

--------------------------------

### __init__ with Arguments

Source: https://github.com/python/cpython/blob/main/Doc/tutorial/classes.rst

Shows a class with an __init__ method that takes arguments, and demonstrates instantiation with arguments passed to __init__.

```python3
>>> class Complex:
...     def __init__(self, realpart, imagpart):
...         self.r = realpart
...         self.i = imagpart
...
>>> x = Complex(3.0, -4.5)
>>> x.r, x.i
(3.0, -4.5)
```
