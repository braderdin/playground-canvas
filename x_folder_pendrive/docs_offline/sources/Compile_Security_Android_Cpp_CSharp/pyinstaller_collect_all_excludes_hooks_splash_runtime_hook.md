# pyinstaller — collect-all excludes hooks splash runtime hook

- Category: Compile_Security_Android_Cpp_CSharp
- Library ID: /pyinstaller/pyinstaller
- Source: Context7 MCP

### collect_all

Source: https://github.com/pyinstaller/pyinstaller/blob/develop/doc/hooks.rst

Collects all data files, binaries, and submodules for a given package, returning a tuple suitable for use in PyInstaller hooks.

```APIDOC
## collect_all(package_name: str, include_py_files: bool = True, filter_submodules: Callable = <function <lambda>>, exclude_datas: list | None = None, include_datas: list | None = None, on_error: str = 'warn once')

### Description
Collects all data files, binaries, and submodules for a given package, returning a tuple suitable for use in PyInstaller hooks.

### Parameters
- **package_name** (str) - Required - An import-able package name.
- **include_py_files** (bool) - Optional - Forwarded to `collect_data_files()`.
- **filter_submodules** (Callable) - Optional - Forwarded to `collect_submodules()`.
- **exclude_datas** (list | None) - Optional - Forwarded to `collect_data_files()`.
- **include_datas** (list | None) - Optional - Forwarded to `collect_data_files()`.
- **on_error** (str) - Optional - Forwarded to `collect_submodules()`. Default is 'warn once'.

### Returns
A tuple `(datas, binaries, hiddenimports)` containing:
- All data files, raw Python files (if `include_py_files`), and distribution metadata directories (if applicable).
- All dynamic libraries as returned by `collect_dynamic_libs()`.
- All submodules of `package_name`.

### Return Type
tuple

### Example
```python
datas, binaries, hiddenimports = collect_all('my_package_name')
```
```

--------------------------------

### Helping PyInstaller Find Modules > Changing Runtime Behavior

Source: https://github.com/pyinstaller/pyinstaller/blob/develop/doc/when-things-go-wrong.rst

More bizarre situations can be accommodated with runtime hooks. These are small scripts that manipulate the environment before your main script runs, effectively providing additional top-level code to your script.

There are two ways of providing runtime hooks. You can name them with the option [`--runtime-hook`](usage.md#cmdoption-runtime-hook)=*path-to-script*.

Second, some runtime hooks are provided. At the end of an analysis, the names in the module list produced by the Analysis phase are looked up in `loader/rthooks.dat` in the PyInstaller install folder. This text file is the string representation of a Python dictionary. The key is the module name, and the value is a list of hook-script pathnames. If there is a match, those scripts are included in the bundled app and will be called before your main script starts.

Hooks you name with the option are executed in the order given, and before any installed runtime hooks. If you specify  [`--runtime-hook=file1.py --runtime-hook=file2.py`](usage.md#cmdoption-runtime-hook) then the execution order at runtime will be:

1. Code of `file1.py`.
2. Code of `file2.py`.
3. Any hook specified for an included module that is found in `rthooks/rthooks.dat`.
4. Your main script.

Hooks called in this way, while they need to be careful of what they import, are free to do almost anything. One reason to write a run-time hook is to override some functions or variables from some modules. A good example of this is the Django runtime hook (see `loader/rthooks/pyi_rth_django.py` in the PyInstaller folder). Django imports some modules dynamically and it is looking for some `.py` files. However `.py` files are not available in the one-file bundle. We need to override the function `django.core.management.find_commands` in a way that will just return a list of values. The runtime hook does this as follows:

```default
import django.management.core
```

--------------------------------

### Options > What To Bundle, Where To Search > --runtime-hook RUNTIME_HOOKS

Source: https://github.com/pyinstaller/pyinstaller/blob/develop/doc/usage.rst

### --runtime-hook RUNTIME_HOOKS

Path to a custom runtime hook file. A runtime hook is code that is bundled
with the executable and is executed before any other code or module to set
up special features of the runtime environment. This option can be used
multiple times.

--------------------------------

### Hooks

Source: https://github.com/pyinstaller/pyinstaller/blob/develop/doc/CHANGES.rst

### Hooks

* Add `exclude_datas`, `include_datas`, and `filter_submodules` to
  `collect_all()`. These arguments map to the `excludes` and `includes`
  arguments of `collect_data_files`, and to the filter argument of
  `collect_submodules`. ([#5113](https://github.com/pyinstaller/pyinstaller/issues/5113))
* Add hook for difflib to not pull in doctests, which is only
  required when run as main program.
* Add hook for distutils.util to not pull in lib2to3 unittests, which will be
  rarely used in frozen packages.
* Add hook for heapq to not pull in doctests, which is only
  required when run as main program.
* Add hook for multiprocessing.util to not pull in python test-suite and thus
  e.g. tkinter.
* Add hook for numpy._pytesttester to not pull in pytest.
* Add hook for pickle to not pull in doctests and argparse, which are only
  required when run as main program.
* Add hook for PIL.ImageFilter to not pull
  numpy, which is an optional component.
* Add hook for setuptools to not pull in numpy, which is only imported if
  installed, not mean to be a dependency
* Add hook for zope.interface to not pull in pytest unittests, which will be
  rarely used in frozen packages.
* Add hook-gi.repository.HarfBuzz to fix Typelib error with Gtk apps.
  ([#5133](https://github.com/pyinstaller/pyinstaller/issues/5133))
* Enable overriding Django settings path by DJANGO_SETTINGS_MODULE
  environment variable. ([#5267](https://github.com/pyinstaller/pyinstaller/issues/5267))
* Fix collect_system_data_files to scan the given input path instead of its
  parent.
  File paths returned by collect_all_system_data are now relative to the
  input path. ([#5110](https://github.com/pyinstaller/pyinstaller/issues/5110))
* Fix argument order in `exec_script()` and `eval_script()`.
  ([#5300](https://github.com/pyinstaller/pyinstaller/issues/5300))
* Gevent hook does not unnecessarily bundle HTML documentation, \_\_pycache\_\_
  folders, tests nor generated .c and .h files ([#4857](https://github.com/pyinstaller/pyinstaller/issues/4857))
* gevent: Do not pull in test-suite (still to be refined)
* Modify hook for `gevent` to exclude test submodules. ([#5201](https://github.com/pyinstaller/pyinstaller/issues/5201))
* Prevent .pyo files from being collected by collect_data_files when
  include_py_files is False. ([#5141](https://github.com/pyinstaller/pyinstaller/issues/5141))
* Prevent output to `stdout` during module imports from ending up in the
  modules list collected by `collect_submodules`. ([#5244](https://github.com/pyinstaller/pyinstaller/issues/5244))
* Remove runtime hook and fix regular hook for matplotlib’s data to support
  `matplotlib>=3.3.0`, fix deprecation warning on version 3.1<= & <3.3,
  and behave normally for versions <3.1. ([#5006](https://github.com/pyinstaller/pyinstaller/issues/5006))
* Remove support for deprecated PyQt4 and PySide ([#5118](https://github.com/pyinstaller/pyinstaller/issues/5118),
  [#5126](https://github.com/pyinstaller/pyinstaller/issues/5126))
* setuptools: Exclude outdated compat modules.
* Update `sqlalchemy` hook to support v1.3.19 and later,  by adding
  `sqlalchemy.ext.baked` as a hidden import ([#5128](https://github.com/pyinstaller/pyinstaller/issues/5128))
* Update `tkinter` hook to collect Tcl modules directory (`tcl8`) in
  addition to Tcl/Tk data directories. ([#5175](https://github.com/pyinstaller/pyinstaller/issues/5175))
* (GNU/Linux) {PyQt5,PySide2}.QtWebEngineWidgets: fix search for extra NSS
  libraries to prevent an error on systems where /lib64/nss/\*.so
  comes up empty. ([#5149](https://github.com/pyinstaller/pyinstaller/issues/5149))
* (OSX) Avoid collecting data from system Tcl/Tk framework in `tkinter` hook
  as we do not collect their shared libraries, either.
  Affects only python versions that still use the system Tcl/Tk 8.5.
  ([#5217](https://github.com/pyinstaller/pyinstaller/issues/5217))
* (OSX) Correctly locate the tcl/tk framework bundled with official
  python.org python builds from v.3.6.5 on. ([#5013](https://github.com/pyinstaller/pyinstaller/issues/5013))
* (OSX) Fix the QTWEBENGINEPROCESS_PATH set in PyQt5.QtWebEngineWidgets rthook.
  ([#5183](https://github.com/pyinstaller/pyinstaller/issues/5183))
* (OSX) PySide2.QtWebEngineWidgets: add QtQmlModels to included libraries.
  ([#5150](https://github.com/pyinstaller/pyinstaller/issues/5150))
* (Windows) Remove the obsolete python2.4-era `_handle_broken_tcl_tk`
  work-around for old virtual environments from the `tkinter` hook.
  ([#5222](https://github.com/pyinstaller/pyinstaller/issues/5222))

--------------------------------

### Spec file with runtime_hooks argument

Source: https://github.com/pyinstaller/pyinstaller/wiki/Recipe PyQt4 API Version

Add the runtime_hooks argument to the Analysis object in the .spec file to include the custom runtime hook. This is an alternative to the --runtime-hook command-line option.

```python
a = Analysis(['main_script.py'],
              pathex=[],
              hiddenimports=[],
              hookspath=None,
              runtime_hooks=['rthook_pyqt4.py'])
```
