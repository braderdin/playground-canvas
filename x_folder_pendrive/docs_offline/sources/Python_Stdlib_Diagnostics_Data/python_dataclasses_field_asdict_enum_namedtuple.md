# python — dataclasses field asdict enum namedtuple

- Category: Python_Stdlib_Diagnostics_Data
- Library ID: /python/cpython
- Source: Context7 MCP

### dataclasses.asdict(obj, *, dict_factory=dict)

Source: https://github.com/python/cpython/blob/main/Doc/library/dataclasses.rst

Converts the dataclass obj to a dict (by using the factory function dict_factory). Each dataclass is converted to a dict of its fields, as name: value pairs. dataclasses, dicts, frozendicts, lists, and tuples are recursed into. Other objects are copied with copy.deepcopy(). Raises TypeError if obj is not a dataclass instance.

```APIDOC
## dataclasses.asdict(obj, *, dict_factory=dict)

### Description
Converts the dataclass `obj` to a dict (by using the factory function `dict_factory`). Each dataclass is converted to a dict of its fields, as `name: value` pairs. dataclasses, dicts, frozendicts, lists, and tuples are recursed into. Other objects are copied with `copy.deepcopy()`.

### Parameters
- **obj** (dataclass instance) - The dataclass instance to convert.
- **dict_factory** (callable) - Optional. Factory function to create the dict. Default is `dict`.

### Returns
A dict representation of the dataclass.

### Raises
- **TypeError** - If `obj` is not a dataclass instance.

### Example
```python3
@dataclass
class Point:
     x: int
     y: int

@dataclass
class C:
     mylist: list[Point]

p = Point(10, 20)
assert asdict(p) == {'x': 10, 'y': 20}

c = C([Point(0, 0), Point(10, 4)])
assert asdict(c) == {'mylist': [{'x': 0, 'y': 0}, {'x': 10, 'y': 4}]}
```
```

--------------------------------

### dataclasses.field

Source: https://github.com/python/cpython/blob/main/Doc/library/dataclasses.rst

Customizes a dataclass field with options like default, default_factory, init, repr, hash, compare, metadata, kw_only, and doc. Used to provide additional per-field information when defining a dataclass.

```APIDOC
## dataclasses.field

### Description
For common and simple use cases, no other functionality is required. However, some dataclass features require additional per-field information. To satisfy this need, you can replace the default field value with a call to the provided `field()` function.

### Method
`field(default=MISSING, default_factory=MISSING, init=True, repr=True, hash=None, compare=True, metadata=None, kw_only=MISSING, doc=None)`

### Parameters
- **default** (any) - Optional - If provided, this will be the default value for this field. This is needed because the `field()` call itself replaces the normal position of the default value.
- **default_factory** (callable) - Optional - If provided, it must be a zero-argument callable that will be called when a default value is needed for this field. Among other purposes, this can be used to specify fields with mutable default values. It is an error to specify both *default* and *default_factory*.
- **init** (bool) - Optional - If true (the default), this field is included as a parameter to the generated `__init__()` method.
- **repr** (bool) - Optional - If true (the default), this field is included in the string returned by the generated `__repr__()` method.
- **hash** (bool or None) - Optional - This can be a bool or `None`. If true, this field is included in the generated `__hash__()` method. If false, this field is excluded from the generated `__hash__()`. If `None` (the default), use the value of *compare*: this would normally be the expected behavior, since a field should be included in the hash if it’s used for comparisons. Setting this value to anything other than `None` is discouraged.
- **compare** (bool) - Optional - If true (the default), this field is included in the generated equality and comparison methods (`__eq__()`, `__gt__()`, et al.).
- **metadata** (mapping or None) - Optional - This can be a mapping or `None`. `None` is treated as an empty dict. This value is wrapped in `MappingProxyType()` to make it read-only, and exposed on the `Field` object. It is not used at all by Data Classes, and is provided as a third-party extension mechanism. Multiple third-parties can each have their own key, to use as a namespace in the metadata.
- **kw_only** (bool) - Optional - If true, this field will be marked as keyword-only. This is used when the generated `__init__()` method’s parameters are computed. Keyword-only fields are also not included in `__match_args__`. Added in version 3.10.
- **doc** (str) - Optional - Optional docstring for this field. Added in version 3.14.

### Notes
If the default value of a field is specified by a call to `field()`, then the class attribute for this field will be replaced by the specified *default* value. If *default* is not provided, then the class attribute will be deleted. The intent is that after the `@dataclass` decorator runs, the class attributes will all contain the default values for the fields, just as if the default value itself were specified.

### Example
```python3
@dataclass
class C:
    mylist: list[int] = field(default_factory=list)

c = C()
c.mylist += [1, 2, 3]
```

### Version Changed
Changed in version 3.15: If *metadata* is `None`, use an empty `frozendict`, instead of a `MappingProxyType()` of an empty `dict`.
```

--------------------------------

### dataclasses > dataclasses.asdict(obj, , dict_factory=dict)

Source: https://github.com/python/cpython/blob/main/Doc/library/dataclasses.rst

Converts the dataclass *obj* to a dict (by using the
factory function *dict_factory*).  Each dataclass is converted
to a dict of its fields, as `name: value` pairs.  dataclasses, dicts,
frozendicts, lists, and tuples are recursed into.  Other objects are copied
with [`copy.deepcopy()`](copy.md#copy.deepcopy).

Example of using `asdict()` on nested dataclasses:

To create a shallow copy, the following workaround may be used:

`asdict()` raises [`TypeError`](../builtins/exceptions.md#TypeError) if *obj* is not a dataclass
instance.

--------------------------------

### Convert nested dataclasses to dict with asdict()

Source: https://github.com/python/cpython/blob/main/Doc/library/dataclasses.rst

Use asdict() to recursively convert dataclass instances to dictionaries. Nested dataclasses, lists, and tuples are converted; other objects are deep-copied.

```python
@dataclass
class Point:
     x: int
     y: int

@dataclass
class C:
     mylist: list[Point]

p = Point(10, 20)
assert asdict(p) == {'x': 10, 'y': 20}

c = C([Point(0, 0), Point(10, 4)])
assert asdict(c) == {'mylist': [{'x': 0, 'y': 0}, {'x': 10, 'y': 4}]}
```

--------------------------------

### Dataclass mixin with Enum: __repr__ omits inherited class name

Source: https://github.com/python/cpython/blob/main/Doc/howto/enum.rst

When inheriting from a dataclass, the Enum __repr__ omits the inherited class name. The dataclass field with repr=False is excluded from the representation. Use repr=False on the dataclass to use the standard repr().

```python3
>>> from dataclasses import dataclass, field
>>> @dataclass
... class CreatureDataMixin:
...     size: str
...     legs: int
...     tail: bool = field(repr=False, default=True)
...
>>> class Creature(CreatureDataMixin, Enum):
...     BEETLE = 'small', 6
...     DOG = 'medium', 4
...
>>> Creature.DOG
<Creature.DOG: size='medium', legs=4>
```
