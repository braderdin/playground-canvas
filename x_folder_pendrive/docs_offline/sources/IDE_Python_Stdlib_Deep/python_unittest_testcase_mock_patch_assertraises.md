# python — unittest TestCase mock patch assertRaises

- Category: IDE_Python_Stdlib_Deep
- Library ID: /python/cpython
- Source: Context7 MCP

### Use assertRaises as a context manager

Source: https://github.com/python/cpython/blob/main/Doc/whatsnew/2.7.rst

Call assertRaises without a callable to get a context handler that verifies the expected exception is raised inside the with block.

```python
with self.assertRaises(KeyError):
    {}['foo']
```

--------------------------------

### unittest.mock.patch: replace targets (e.g. network calls) with mocks for offline tests

Source: https://github.com/python/cpython/blob/main/Lib/unittest/mock.py

The patch() function from unittest.mock. It acts as a function/class decorator or context manager that temporarily replaces an importable target (such as 'package.module.ClassName', e.g. a urllib/socket function) with an AsyncMock/MagicMock and undoes the patch on exit - the mechanism used to run tests offline by mocking network operations.

```python
def patch(
        target, new=DEFAULT, spec=None, create=False,
        spec_set=None, autospec=None, new_callable=None, *, unsafe=False, **kwargs
    ):
    """
    `patch` acts as a function decorator, class decorator or a context
    manager. Inside the body of the function or with statement, the `target`
    is patched with a `new` object. When the function/with statement exits
    the patch is undone.

    If `new` is omitted, then the target is replaced with an
    `AsyncMock` if the patched object is an async function or a
    `MagicMock` otherwise. If `patch` is used as a decorator and `new` is
    omitted, the created mock is passed in as an extra argument to the
    decorated function. If `patch` is used as a context manager the created
    mock is returned by the context manager.

    `target` should be a string in the form `'package.module.ClassName'`. The
    `target` is imported and the specified object replaced with the `new`
    object, so the `target` must be importable from the environment you are
    calling `patch` from. The target is imported when the decorated function
    is executed, not at decoration time.

    The `spec` and `spec_set` keyword arguments are passed to the `MagicMock`
    if patch is creating one for you.

    In addition you can pass `spec=True` or `spec_set=True`, which causes
    patch to pass in the object being mocked as the spec/spec_set object.

    `new_callable` allows you to specify a different class, or callable object,
    that will be called to create the `new` object. By default `AsyncMock` is
    used for async functions and `MagicMock` for the rest.

    A more powerful form of `spec` is `autospec`. If you set `autospec=True`
    then the mock will be created with a spec from the object being replaced.
    All attributes of the mock will also have the spec of the corresponding
    attribute of the object being replaced. Methods and functions being
    mocked will have their arguments checked and will raise a `TypeError` if
    they are called with the wrong signature. For mocks replacing a class,
    their return value (the 'instance') will have the same spec as the class.

    Instead of `autospec=True` you can pass `autospec=some_object` to use an
    arbitrary object as the spec instead of the one being replaced.

    By default `patch` will fail to replace attributes that don't exist. If
    you pass in `create=True`, and the attribute doesn't exist, patch will
    create the attribute for you when the patched function is called, and
    delete it again afterwards. This is useful for writing tests against
    attributes that your production code creates at runtime. It is off by
    default because it can be dangerous. With it switched on you can write
    passing tests against APIs that don't actually exist!

    Patch can be used as a `TestCase` class decorator. It works by
    decorating each test method in the class. This reduces the boilerplate
    code when your test methods share a common patchings set. `patch` finds
    tests by looking for method names that start with `patch.TEST_PREFIX`.
    By default this is `test`, which matches the way `unittest` finds tests.
    You can specify an alternative prefix by setting `patch.TEST_PREFIX`.

    Patch can be used as a context manager, with the with statement. Here the
    patching applies to the indented block after the with statement. If you
    use "as" then the patched object will be bound to the name after the
    "as"; very useful if `patch` is creating a mock object for you.

    Patch will raise a `RuntimeError` if passed some common misspellings of
    the arguments autospec and spec_set. Pass the argument `unsafe` with the
    value True to disable that check.

    `patch` takes arbitrary keyword arguments. These will be passed to
    `AsyncMock` if the patched object is asynchronous, to `MagicMock`
    otherwise or to `new_callable` if specified.

    `patch.dict(...)`, `patch.multiple(...)` and `patch.object(...)` are
    available for alternate use-cases.
    """
    getter, attribute = _get_target(target)
    return _patch(
        getter, attribute, new, spec, create,
        spec_set, autospec, new_callable, kwargs, unsafe=unsafe
    )
```

--------------------------------

### unittest > assertRaises(exception, callable, \*args, \*\*kwds) > assertRaises(exception, , msg=None)

Source: https://github.com/python/cpython/blob/main/Doc/library/unittest.rst

Test that an exception is raised when *callable* is called with any
positional or keyword arguments that are also passed to
[`assertRaises()`](#unittest.TestCase.assertRaises).  The test passes if *exception* is raised, is an
error if another exception is raised, or fails if no exception is raised.
To catch any of a group of exceptions, a tuple containing the exception
classes may be passed as *exception*.

--------------------------------

### Apply patch as class decorator to all test methods

Source: https://github.com/python/cpython/blob/main/Doc/library/unittest.mock-examples.rst

Use patch() as a class decorator to apply the same patch to every test method on a TestCase class. Only methods whose names start with 'test' are patched.

```python3
>>> @patch('mymodule.SomeClass')
... class MyTest(unittest.TestCase):
...
...     def test_one(self, MockSomeClass):
...         self.assertIs(mymodule.SomeClass, MockSomeClass)
...
...     def test_two(self, MockSomeClass):
...         self.assertIs(mymodule.SomeClass, MockSomeClass)
...
...     def not_a_test(self):
...         return 'something'
...
>>> MyTest('test_one').test_one()
>>> MyTest('test_two').test_two()
>>> MyTest('test_two').not_a_test()
'something'
```

--------------------------------

### patch.object(target, attribute, new=DEFAULT, spec=None, create=False, spec_set=None, autospec=None, new_callable=None, **kwargs)

Source: https://github.com/python/cpython/blob/main/Doc/library/unittest.mock.rst

Patches the named member (attribute) on an object (target) with a mock object. Can be used as a decorator, class decorator, or context manager. Arguments new, spec, create, spec_set, autospec, and new_callable have the same meaning as for patch(). Takes arbitrary keyword arguments for configuring the mock object it creates. When used as a class decorator, honors patch.TEST_PREFIX for choosing which methods to wrap.

```APIDOC
## patch.object(target, attribute, new=DEFAULT, spec=None, create=False, spec_set=None, autospec=None, new_callable=None, **kwargs)

### Description
Patches the named member (*attribute*) on an object (*target*) with a mock object. Can be used as a decorator, class decorator, or context manager. Arguments *new*, *spec*, *create*, *spec_set*, *autospec*, and *new_callable* have the same meaning as for `patch()`. Like `patch()`, `patch.object()` takes arbitrary keyword arguments for configuring the mock object it creates. When used as a class decorator, `patch.object()` honors `patch.TEST_PREFIX` for choosing which methods to wrap.

### Method
patch.object

### Parameters
- **target** (object) - Required - The object whose attribute will be patched.
- **attribute** (str) - Required - The name of the member on *target* to patch.
- **new** (object) - Optional - The object to replace the attribute with. Defaults to `DEFAULT`.
- **spec** (bool or object) - Optional - Same meaning as for `patch()`.
- **create** (bool) - Optional - Same meaning as for `patch()`. Defaults to `False`.
- **spec_set** (bool or object) - Optional - Same meaning as for `patch()`.
- **autospec** (bool) - Optional - Same meaning as for `patch()`.
- **new_callable** (callable) - Optional - Same meaning as for `patch()`.
- **kwargs** - Optional - Arbitrary keyword arguments for configuring the mock object it creates.

### Usage Forms
- Three-argument form: takes the object to be patched, the attribute name, and the object to replace the attribute with.
- Two-argument form: omit the replacement object; a mock is created and passed in as an extra argument to the decorated function.

### Example
```pycon
>>> @patch.object(SomeClass, 'class_method')
... def test(mock_method):
...     SomeClass.class_method(3)
...     mock_method.assert_called_with(3)
...
>>> test()
```
```
