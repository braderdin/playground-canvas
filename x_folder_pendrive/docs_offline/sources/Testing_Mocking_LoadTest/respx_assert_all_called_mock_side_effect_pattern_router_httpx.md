# respx — assert_all_called mock side_effect pattern router httpx

- Category: Testing_Mocking_LoadTest
- Library ID: /lundberg/respx
- Source: Context7 MCP

### respx.mock

Source: https://github.com/lundberg/respx/blob/master/docs/api.md

Creates a mock Router instance for configuring and activating HTTPX request mocking.

```APIDOC
## respx.mock

### Description
Creates a mock `Router` instance, ready to be used as decorator/manager for activation.

### Method
N/A (function call)

### Endpoint
N/A

### Parameters
- **assert_all_mocked** (bool) - Optional - Asserts that all sent and captured `HTTPX` requests are routed and mocked. If disabled, all non-routed requests will be auto mocked with status code `200`. Default: `True`.
- **assert_all_called** (bool) - Optional - Asserts that all added and mocked routes were called when exiting context. Default: `True`. Note: When using the default mock router `respx.mock` without settings, `assert_all_called` is disabled.
- **base_url** (str) - Optional - Base URL to match, on top of each route specific pattern and/or side effect.

### Returns
`Router`
```

--------------------------------

### mock(return_value=None, *, side_effect=None)

Source: https://github.com/lundberg/respx

Sets the response returned when this route matches, or a side effect to apply. Returns the Route instance for chaining.

```APIDOC
## mock(return_value=None, *, side_effect=None)

### Description
Sets the response returned when this route matches, or a side effect to apply. Returns the Route instance for chaining.

### Method
mock

### Parameters
#### Parameters
- **return_value** (Optional[httpx.Response]) - Optional - The response returned when this route matches
- **side_effect** (Optional[Union[SideEffectTypes, Sequence[SideEffectListTypes]]]) - Optional - Inline expansion of `SideEffectTypes`: a `CallableSideEffect` (`Callable[..., RouteResultTypes]`, where `RouteResultTypes = Optional[Union[httpx.Request, httpx.Response, Awaitable[...]]]`), an `Exception` instance, an `Exception` type, or an `Iterator` over `SideEffectListTypes` (`httpx.Response` | `Exception` | `Type[Exception]`), i.e. a stack of responses/exceptions consumed in order. Accepts a `Sequence` which is converted to an iterator

### Response
#### Returns
- **self** (Route) - The Route instance, enabling chaining.

### Notes
- Effect outside of resolution: setting `return_value`/`side_effect` calls `pass_through(False)`.
- Source: `respx/models.py:259`.
```

--------------------------------

### User Guide > Mock HTTPX > Router Settings > Assert all Called

Source: https://github.com/lundberg/respx/blob/master/docs/guide.md

By default, asserts that all added and mocked routes were called when exiting *decorated* test case, *context manager* scope or exiting a text case using the pytest fixture.

``` python
@respx.mock(assert_all_called=True)
def test_something(respx_mock):
    respx_mock.get("https://example.org/")
    respx_mock.get("https://some.url/")  # Not called, will fail the test

    response = httpx.get("https://example.org/")
```


``` python
@respx.mock(assert_all_called=False)
def test_something(respx_mock):
    respx_mock.get("https://example.org/")
    respx_mock.get("https://some.url/")  # Not called, yet not asserted

    response = httpx.get("https://example.org/")
    assert response.status_code == 200
```

--------------------------------

### assert_all_called() method

Source: https://github.com/lundberg/respx

Raises an AssertionError with message "RESPX: some routes were not called!" if any registered route has not been called.

```python
def assert_all_called(self) -> None:
    not_called_routes = [route for route in self.routes if not route.called]
    assert not_called_routes == [], "RESPX: some routes were not called!"
```

--------------------------------

### AssertionError: some routes were not called!

Source: https://github.com/lundberg/respx

Raised when Router.assert_all_called() finds a route with called == False. Invoked automatically by MockRouter.stop() unless quiet or assert_all_called=False, and by deprecated MockTransport.__exit__ when the router has _assert_all_called. Note respx.mock is created with assert_all_called=False, so this never fires for it.

```python
assert not_called_routes == [], "RESPX: some routes were not called!"
```
