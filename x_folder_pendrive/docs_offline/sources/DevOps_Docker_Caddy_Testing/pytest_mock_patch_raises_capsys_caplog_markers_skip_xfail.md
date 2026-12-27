# pytest — mock patch raises capsys caplog markers skip xfail

- Category: DevOps_Docker_Caddy_Testing
- Library ID: /pytest-dev/pytest
- Source: Context7 MCP

### Mark a test function as expected to fail with @pytest.mark.xfail

Source: https://github.com/pytest-dev/pytest/blob/main/doc/en/how-to/skipping.rst

Use the xfail marker to indicate that a test is expected to fail. The test runs but no traceback is reported on failure; terminal reporting lists it under XFAIL or XPASS.

```python
@pytest.mark.xfail
def test_function(): ...
```

--------------------------------

### Combined MagicMock, patch, side_effect, and assert_called_once

Source: https://github.com/pytest-dev/pytest/blob/main/testing/test_pathlib.py

A test that creates a MagicMock, sets side_effect on a method, patches a function, and asserts the mock was called exactly once — demonstrating all four concepts together.

```python
def test_scandir_handles_os_error() -> None:
    # Create a mock entry that will raise an OSError when is_file is called
    mock_entry = unittest.mock.MagicMock()
    mock_entry.is_file.side_effect = OSError("some permission error")
    # Mock os.scandir to return an iterator with our mock entry
    with unittest.mock.patch("os.scandir") as mock_scandir:
        mock_scandir.return_value.__enter__.return_value = [mock_entry]
        # Call the scandir function with a path
        # We expect an OSError to be raised here
        with pytest.raises(OSError, match="some permission error"):
            scandir("/fake/path")
        # Verify that the is_file method was called on the mock entry
        mock_entry.is_file.assert_called_once()
```

--------------------------------

### Imperatively mark a test as XFAIL with pytest.xfail()

Source: https://github.com/pytest-dev/pytest/blob/main/doc/en/how-to/skipping.rst

Call pytest.xfail() from within a test or its setup function to mark it as expected to fail. No other code executes after the call because it raises a known exception.

```python
def test_function():
    if not valid_config():
        pytest.xfail("failing configuration (but should work)")
```

```python
def test_function2():
    import slow_module

    if slow_module.slow_function():
        pytest.xfail("slow_module taking too long")
```

--------------------------------

### Using the caplog fixture to assert on captured log records

Source: https://github.com/pytest-dev/pytest/blob/main/doc/en/how-to/logging.rst

Documented example of the caplog fixture: inside a test the fixture makes all logs sent during the run available as logging.LogRecord instances and as final log text, so a test can assert on caplog.records and caplog.text.

```python
    def test_baz(caplog):
        func_under_test()
        for record in caplog.records:
            assert record.levelname != "CRITICAL"
        assert "wally" not in caplog.text
```

--------------------------------

### Skip all tests in a module with pytestmark

Source: https://github.com/pytest-dev/pytest/blob/main/doc/en/how-to/skipping.rst

Use the pytestmark global to apply a skipif marker to all tests in a module.

```python
# test_module.py
pytestmark = pytest.mark.skipif(...)
```
