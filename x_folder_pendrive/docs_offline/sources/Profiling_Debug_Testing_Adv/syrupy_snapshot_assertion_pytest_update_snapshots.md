# syrupy — snapshot assertion pytest update-snapshots

- Category: Profiling_Debug_Testing_Adv
- Library ID: /syrupy-project/syrupy
- Source: Context7 MCP

### Update snapshots with pytest --snapshot-update

Source: https://github.com/syrupy-project/syrupy/blob/main/README.md

Command to update snapshots. Generates a `__snapshots__` directory in the same directory as the test file, which should be committed.

```shell
pytest --snapshot-update
```

--------------------------------

### Basic Usage

Source: https://github.com/syrupy-project/syrupy/blob/main/README.md

In a pytest test file `test_file.py`:

```python
def test_foo(snapshot):
    actual = "Some computed value!"
    assert actual == snapshot
```

when you run `pytest`, the above test should fail due to a missing snapshot. Re-run pytest with the update snapshots flag like so:

```shell
pytest --snapshot-update
```

A snapshot file should be generated under a `__snapshots__` directory in the same directory as `test_file.py`. The `__snapshots__` directory and all its children should be committed along with your test code.

Syrupy automatically marks tests that directly or indirectly use the `snapshot`
fixture with `syrupy_snapshot`. To update snapshots without running unrelated
tests, combine the marker with the update option:

```shell
pytest --snapshot-update -m syrupy_snapshot
```

--------------------------------

### Basic snapshot test in pytest

Source: https://github.com/syrupy-project/syrupy/blob/main/README.md

Defines a test that uses the `snapshot` fixture to compare a computed value. Running `pytest` initially fails due to a missing snapshot; use `pytest --snapshot-update` to generate the snapshot file.

```python
def test_foo(snapshot):
    actual = "Some computed value!"
    assert actual == snapshot
```

--------------------------------

### Command line: snapshot update and details

Source: https://github.com/syrupy-project/syrupy

Runs pytest with snapshot update and details flags, and optionally with xdist parallel execution and a file lock timeout.

```shell
pytest --snapshot-update --snapshot-details -m syrupy_snapshot
pytest -n 4 --snapshot-file-lock-timeout 120   # xdist: amber locking auto-enabled
```

--------------------------------

### Fixtures > snapshot

Source: https://github.com/syrupy-project/syrupy

## Fixtures

### `snapshot`

```python
@pytest.fixture
def snapshot(request: "pytest.FixtureRequest") -> "SnapshotAssertion":
```

The primary fixture. Returns a new [`SnapshotAssertion`](snapshot-assertion.md) constructed from the current pytest config:

```python
SnapshotAssertion(
    update_snapshots=request.config.option.update_snapshots,
    update_new_snapshots_only=request.config.option.update_new_snapshots_only,
    extension_class=__import_extension(request.config.option.default_extension),
    test_location=PyTestLocation(request.node),
    session=request.session.config._syrupy,
)
```

`__import_extension` (module-level, `src/syrupy/__init__.py:35`, `@lru_cache(maxsize=1)`) resolves `--snapshot-default-extension` to an extension class; an empty value selects `DEFAULT_EXTENSION` (the `AmberSnapshotExtension` from `syrupy.extensions`), and a `FailedToLoadModuleMember` is re-raised as `argparse.ArgumentTypeError`.

Example — basic use:

```python
def test_computed_value(snapshot):
    assert compute_value() == snapshot
```
