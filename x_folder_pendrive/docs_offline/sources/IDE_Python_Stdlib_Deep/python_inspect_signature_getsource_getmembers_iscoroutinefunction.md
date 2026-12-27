# python — inspect signature getsource getmembers iscoroutinefunction

- Category: IDE_Python_Stdlib_Deep
- Library ID: /python/cpython
- Source: Context7 MCP

### inspect.iscoroutinefunction(object)

Source: https://github.com/python/cpython/blob/main/Doc/library/inspect.rst

Return True if the object is a coroutine function (a function defined with an async def syntax), a functools.partial() wrapping a coroutine function, or a sync function marked with markcoroutinefunction().

```APIDOC
## inspect.iscoroutinefunction(object)

### Description
Return `True` if the object is a coroutine function (a function defined with an `async def` syntax), a `functools.partial()` wrapping a coroutine function, or a sync function marked with `markcoroutinefunction()`.

### Method
Function

### Parameters
- **object** - The object to check.

### Returns
- `True` if the object is a coroutine function, otherwise `False`.

### Version History
- Added in version 3.5.
- Changed in version 3.8: Functions wrapped in `functools.partial()` now return `True` if the wrapped function is a coroutine function.
- Changed in version 3.10.6: Duck-typed function-like objects now return `True` if their code object has the `CO_COROUTINE` flag.
- Changed in version 3.12: Sync functions marked with `markcoroutinefunction()` now return `True`.
- Changed in version 3.13: Functions wrapped in `functools.partialmethod()` now return `True` if the wrapped function is a coroutine function.
```

--------------------------------

### inspect.signature(callable, *, follow_wrapped=True, globals=None, locals=None, eval_str=False, annotation_format=Format.VALUE)

Source: https://github.com/python/cpython/blob/main/Doc/library/inspect.rst

Return a Signature object for the given callable. Accepts a wide range of Python callables, from plain functions and classes to functools.partial() objects. If annotations are stringized, attempts to un-stringize them using annotationlib.get_annotations().

```APIDOC
## inspect.signature(callable, *, follow_wrapped=True, globals=None, locals=None, eval_str=False, annotation_format=Format.VALUE)

### Description
Return a Signature object for the given callable. Accepts a wide range of Python callables, from plain functions and classes to functools.partial() objects. If some annotations are strings, attempts to automatically un-stringize them using annotationlib.get_annotations().

### Method
Function call

### Endpoint
inspect.signature

### Parameters
- **callable** (callable) - Required - The callable object to introspect.
- **follow_wrapped** (bool) - Optional - If False, get signature of callable specifically (callable.__wrapped__ will not be used to unwrap decorated callables). Default is True.
- **globals** (dict) - Optional - Passed to annotationlib.get_annotations() when resolving annotations.
- **locals** (dict) - Optional - Passed to annotationlib.get_annotations() when resolving annotations.
- **eval_str** (bool) - Optional - Passed to annotationlib.get_annotations() when resolving annotations. If True, eval() calls to un-stringize annotations may raise any exception.
- **annotation_format** (annotationlib.Format) - Optional - Controls the format of returned annotations. Default is Format.VALUE.

### Response
#### Success Response
- **Signature** (Signature) - A Signature object representing the call signature and return annotation of the callable.

### Errors
- **ValueError** - If no signature can be provided.
- **TypeError** - If the type of object is not supported.
- **Exception** - If annotations are stringized and eval_str is not false, the eval() call(s) to un-stringize annotations could potentially raise any kind of exception.
```

--------------------------------

### inspect.getmembers(object)

Source: https://github.com/python/cpython/blob/main/Doc/library/inspect.rst

Return all the members of an object in a list of (name, value) pairs sorted by name. If the optional predicate argument—which will be called with the value object of each member—is supplied, only members for which the predicate returns a true value are included.

```APIDOC
## inspect.getmembers(object)

### Description
Return all the members of an object in a list of (name, value) pairs sorted by name. If the optional predicate argument—which will be called with the value object of each member—is supplied, only members for which the predicate returns a true value are included.

### Method
Function

### Endpoint
inspect.getmembers(object)

### Parameters
- **object** (object) - Required - The object whose members are to be returned.
- **predicate** (callable) - Optional - A function that takes a value and returns a boolean; only members for which it returns True are included.

### Response
- **list of (name, value) pairs** - Sorted by name.

### Note
getmembers() will only return class attributes defined in the metaclass when the argument is a class and those attributes have been listed in the metaclass’ custom __dir__().
```

--------------------------------

### inspect.getmembers_static(object)

Source: https://github.com/python/cpython/blob/main/Doc/library/inspect.rst

Return all the members of an object in a list of (name, value) pairs sorted by name without triggering dynamic lookup via the descriptor protocol, __getattr__ or __getattribute__. Optionally, only return members that satisfy a given predicate.

```APIDOC
## inspect.getmembers_static(object)

### Description
Return all the members of an object in a list of (name, value) pairs sorted by name without triggering dynamic lookup via the descriptor protocol, __getattr__ or __getattribute__. Optionally, only return members that satisfy a given predicate.

### Method
Function

### Endpoint
inspect.getmembers_static(object)

### Parameters
- **object** (object) - Required - The object whose members are to be returned.
- **predicate** (callable) - Optional - A function that takes a value and returns a boolean; only members for which it returns True are included.

### Response
- **list of (name, value) pairs** - Sorted by name.

### Note
getmembers_static() may not be able to retrieve all members that getmembers can fetch (like dynamically created attributes) and may find members that getmembers can’t (like descriptors that raise AttributeError). It can also return descriptor objects instead of instance members in some cases.

### Versionadded
Added in version 3.11.
```

--------------------------------

### inspect — Inspect live objects > Types and members

Source: https://github.com/python/cpython/blob/main/Doc/library/inspect.rst

The [`getmembers()`](#inspect.getmembers) function retrieves the members of an object such as a
class or module. The functions whose names begin with “is” are mainly
provided as convenient choices for the second argument to [`getmembers()`](#inspect.getmembers).
They also help you determine when you can expect to find the following special
attributes (see [Import-related attributes on module objects](../reference/datamodel.md#import-mod-attrs) for module attributes):
