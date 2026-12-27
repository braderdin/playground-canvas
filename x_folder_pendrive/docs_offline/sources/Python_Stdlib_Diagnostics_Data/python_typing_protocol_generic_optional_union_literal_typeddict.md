# python — typing protocol generic optional union literal typeddict

- Category: Python_Stdlib_Diagnostics_Data
- Library ID: /python/cpython
- Source: Context7 MCP

### Define a generic protocol compatible with Python 3.11 and older

Source: https://github.com/python/cpython/blob/main/Doc/library/typing.rst

Use this syntax for generic protocols when compatibility with Python 3.11 or older is required. A TypeVar is used to parameterize the protocol.

```python
T = TypeVar("T")

class GenProto(Protocol[T]):
    def meth(self) -> T:
        ...
```

--------------------------------

### Union equality: Optional spelled with None

Source: https://github.com/python/cpython/blob/main/Doc/builtins/stdtypes.rst

Optional types can be spelled as a union with `None`.

```python3
str | None == typing.Optional[str]
```

--------------------------------

### typing.Protocol base class

Source: https://github.com/python/cpython/blob/main/Lib/typing.py

Defines typing.Protocol (PEP 544), the base class for structural subtyping / static duck-typing: subclasses automatically receive a __subclasshook__ for protocol checks, are marked _is_protocol, cannot be instantiated, and may be made runtime-checkable with @typing.runtime_checkable. In the same module, typing's special forms and generic aliases implement __or__/__ror__ returning Union[self, other], which is what makes the PEP 604 'X | Y' union syntax work in annotations.

```python
class Protocol(Generic, metaclass=_ProtocolMeta):
    """Base class for protocol classes.

    Protocol classes are defined as::

        class Proto(Protocol):
            def meth(self) -> int:
                ...

    Such classes are primarily used with static type checkers that recognize
    structural subtyping (static duck-typing).

    For example::

        class C:
            def meth(self) -> int:
                return 0

        def func(x: Proto) -> int:
            return x.meth()

        func(C())  # Passes static type check

    See PEP 544 for details. Protocol classes decorated with
    @typing.runtime_checkable act as simple-minded runtime protocols that check
    only the presence of given attributes, ignoring their type signatures.
    Protocol classes can be generic, they are defined as::

        class GenProto[T](Protocol):
            def meth(self) -> T:
                ...
    """

    __slots__ = ()
    _is_protocol = True
    _is_runtime_protocol = False

    def __init_subclass__(cls, *args, **kwargs):
        super().__init_subclass__(*args, **kwargs)

        # Determine if this is a protocol or a concrete subclass.
        if not cls.__dict__.get('_is_protocol', False):
            cls._is_protocol = any(b is Protocol for b in cls.__bases__)

        # Mark inherited runtime checkability (deprecated). See GH-132604.
        if cls._is_protocol and getattr(cls, '_is_runtime_protocol', False):
            # This flag is set to False by @runtime_checkable.
            cls.__typing_is_deprecated_inherited_runtime_protocol__ = True

        # Set (or override) the protocol subclass hook.
        if '__subclasshook__' not in cls.__dict__:
            cls.__subclasshook__ = _proto_hook

        # Prohibit instantiation for protocol classes
        if cls._is_protocol and cls.__init__ is Protocol.__init__:
            cls.__init__ = _no_init_or_replace_init
```

--------------------------------

### Generic TypedDict using PEP 695 syntax

Source: https://github.com/python/cpython/blob/main/Doc/library/typing.rst

A TypedDict can be generic using the new type parameter syntax. The key and group fields use the type variable T.

```python
class Group[T](TypedDict):
    key: T
    group: list[T]
```

--------------------------------

### TypedDict

Source: https://github.com/python/cpython/blob/main/Doc/library/typing.rst

A TypedDict type represents dictionary objects with a specific set of string keys, and with specific value types for each valid key. It can be defined using class-based syntax or functional syntax, and supports options such as total, closed, and extra_items.

```APIDOC
## TypedDict

### Description
A `TypedDict` type represents dictionary objects with a specific set of string keys, and with specific value types for each valid key. It can be defined using class-based syntax or functional syntax, and supports options such as `total`, `closed`, and `extra_items`.

### Class Arguments
- **total** (bool) - Optional - If `False`, all keys are non-required by default. Defaults to `True`.
- **closed** (bool) - Optional - If `True`, the `TypedDict` cannot contain additional keys. Defaults to `False` (open).
- **extra_items** (type) - Optional - If set to a type, the `TypedDict` can contain arbitrary additional keys, but the values of those keys must be of the specified type. May not be used together with `closed`.

### Attributes
- **__total__** (bool) - The value of the `total` class argument.
- **__required_keys__** (frozenset) - The set of required keys.
- **__optional_keys__** (frozenset) - The set of optional keys.

### Examples

#### Class-based syntax
```python3
class Point2D(TypedDict):
    x: int
    y: int
    label: NotRequired[str]
```

#### Functional syntax
```python3
Point2D = TypedDict('Point2D', {'x': int, 'y': int, 'label': NotRequired[str]})
```

#### total=False
```python3
class Point2D(TypedDict, total=False):
    x: int
    y: int
```

#### Required keys in total=False
```python3
class Point2D(TypedDict, total=False):
    x: Required[int]
    y: Required[int]
    label: str
```

#### Inheritance
```python3
class Point3D(Point2D):
    z: int
```

#### closed=True
```python3
class ClosedPoint(TypedDict, closed=True):
    x: int
    y: int
```

#### extra_items
```python3
class ExtraItemsPoint(TypedDict, extra_items=int):
    x: int
    y: int

point: ExtraItemsPoint = {'x': 1, 'y': 2, 'anything': 3}  # OK
```

#### Generic TypedDict
```python3
class Group[T](TypedDict):
    key: T
    group: list[T]
```
```
