# python — abc ABC abstractmethod interface subclass

- Category: IDE_Python_Stdlib_Deep
- Library ID: /python/cpython
- Source: Context7 MCP

### abc.ABCMeta

Source: https://github.com/python/cpython/blob/main/Doc/library/abc.rst

Metaclass for defining Abstract Base Classes (ABCs).

Use this metaclass to create an ABC.  An ABC can be subclassed directly, and
then acts as a mix-in class.  You can also register unrelated concrete
classes (even built-in classes) and unrelated ABCs as “virtual subclasses” –
these and their descendants will be considered subclasses of the registering
ABC by the built-in [`issubclass()`](../builtins/functions.md#issubclass) function, but the registering ABC
won’t show up in their MRO (Method Resolution Order) nor will method
implementations defined by the registering ABC be callable (not even via
[`super()`](../builtins/functions.md#super)). <sup>[1](#id2)</sup>

Classes created with a metaclass of `ABCMeta` have the following method:

--------------------------------

### Define an ABC using abc.ABCMeta and @abstractmethod

Source: https://github.com/python/cpython/blob/main/Doc/whatsnew/2.6.rst

Use the ABCMeta metaclass and @abstractmethod decorator to create your own ABC. Subclasses must implement the abstract methods.

```python
from abc import ABCMeta, abstractmethod

class Drawable():
    __metaclass__ = ABCMeta

    @abstractmethod
    def draw(self, x, y, scale=1.0):
        pass

    def draw_doubled(self, x, y):
        self.draw(x, y, scale=2.0)


class Square(Drawable):
    def draw(self, x, y, scale):
        ...
```

--------------------------------

### Using @abstractmethod with other descriptors

Source: https://github.com/python/cpython/blob/main/Doc/library/abc.rst

Apply @abstractmethod as the innermost decorator when combined with @classmethod, @staticmethod, or @property. The class must use ABCMeta or a derived metaclass.

```python
class C(ABC):
    @abstractmethod
    def my_abstract_method(self, arg1):
        ...
    @classmethod
    @abstractmethod
    def my_abstract_classmethod(cls, arg2):
        ...
    @staticmethod
    @abstractmethod
    def my_abstract_staticmethod(arg3):
        ...

    @property
    @abstractmethod
    def my_abstract_property(self):
        ...
    @my_abstract_property.setter
    @abstractmethod
    def my_abstract_property(self, val):
        ...

    @abstractmethod
    def _get_x(self):
        ...
    @abstractmethod
    def _set_x(self, val):
        ...
    x = property(_get_x, _set_x)
```

--------------------------------

### Define an ABC by deriving from abc.ABC

Source: https://github.com/python/cpython/blob/main/Doc/library/abc.rst

Create an abstract base class by inheriting from ABC, avoiding explicit metaclass usage. Note that ABC's type is still ABCMeta, so multiple inheritance may cause metaclass conflicts.

```python3
from abc import ABC

class MyABC(ABC):
    pass
```

--------------------------------

### Define an ABC using the metaclass=ABCMeta keyword

Source: https://github.com/python/cpython/blob/main/Doc/library/abc.rst

Alternative way to define an abstract base class by passing the metaclass keyword with ABCMeta directly.

```python3
from abc import ABCMeta

class MyABC(metaclass=ABCMeta):
    pass
```
