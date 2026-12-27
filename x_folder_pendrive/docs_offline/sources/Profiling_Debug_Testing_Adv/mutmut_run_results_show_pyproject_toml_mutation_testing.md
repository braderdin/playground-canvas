# mutmut — run results show pyproject.toml mutation testing

- Category: Profiling_Debug_Testing_Adv
- Library ID: /boxed/mutmut
- Source: Context7 MCP

### View results with json.tool

Source: https://github.com/boxed/mutmut/blob/main/e2e_projects/benchmark_1k/README.md

View the mutation testing results by pretty-printing the summary JSON file.

```bash
cat mutants/summary.json | python -m json.tool
```

--------------------------------

### Install and run mutmut

Source: https://github.com/boxed/mutmut/blob/main/README.rst

Install mutmut via pip and run mutation testing. The run command executes pytest on tests in the 'tests' or 'test' folder and automatically determines the code to mutate.

```console
pip install mutmut
mutmut run
```

--------------------------------

### Configure mutmut in pyproject.toml

Source: https://github.com/boxed/mutmut/blob/main/README.rst

Configuration in pyproject.toml under the [tool.mutmut] section. Paths must be specified as arrays.

```toml
[tool.mutmut]
source_paths = [ "src/" ]
pytest_add_cli_args_test_selection= [ "tests/" ]
```

--------------------------------

### mutmut - python mutation tester > Install and run

Source: https://github.com/boxed/mutmut/blob/main/README.rst

You can get started with a simple:

.. code-block:: console

    pip install mutmut
    mutmut run

This will run pytest on tests in the "tests" or "test" folder and
it will try to figure out where the code to mutate is.

You can stop the mutation run at any time and mutmut will restart where you
left off.

To work with the results, use `mutmut browse` where you can see the mutants,
retest them when you've updated your tests.

When a mutant that removes code, like ``x = foo(a)`` -> ``x = None``, survives,
`browse` hides the other mutants inside that code, because they are shadowed by
it. Press `s` to show them.

You can also write a mutant to disk from the `browse` interface, or via
`mutmut apply <mutant>`. You should **REALLY** have the file you mutate under
source code control and committed before you apply a mutant!

If during the installation you get an error for the `libcst` dependency mentioning the lack of a rust compiler on your system, it is because your architecture does not have a prebuilt binary for `libcst` and it requires both `rustc` and `cargo` from the `rust toolchain <https://www.rust-lang.org/tools/install>`_ to be built. This is known for at least the `x86_64-darwin` architecture.

--------------------------------

### mutmut - python mutation tester > Configuration

Source: https://github.com/boxed/mutmut/blob/main/README.rst

In `setup.cfg` in the root of your project you can configure mutmut if you need to:

.. code-block:: ini

    [mutmut]
    source_paths=src/
    pytest_add_cli_args_test_selection=tests/

If you use `pyproject.toml`, you must specify the paths as array in a `tool.mutmut` section:

.. code-block:: toml

    [tool.mutmut]
    source_paths = [ "src/" ]
    pytest_add_cli_args_test_selection= [ "tests/" ]

See below for more options for configuring mutmut.
