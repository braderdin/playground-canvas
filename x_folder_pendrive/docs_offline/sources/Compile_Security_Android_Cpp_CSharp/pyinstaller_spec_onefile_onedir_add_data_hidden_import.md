# pyinstaller — spec onefile onedir add-data hidden-import

- Category: Compile_Security_Android_Cpp_CSharp
- Library ID: /pyinstaller/pyinstaller
- Source: Context7 MCP

### GNU/Linux pyinstaller command with line continuations

Source: https://github.com/pyinstaller/pyinstaller/blob/develop/doc/usage.rst

Use this shell command to keep long PyInstaller invocations readable. It includes common options like --onefile, --nowindow, --add-data, --add-binary, --hidden-import, and --upx-dir, ending with the spec file.

```default
pyinstaller --noconfirm --log-level=WARN \
    --onefile --nowindow \
    --add-data="README:." \
    --add-data="image1.png:img" \
    --add-binary="libfoo.so:lib" \
    --hidden-import=secret1 \
    --hidden-import=secret2 \
    --upx-dir=/usr/local/share/ \
    myscript.spec
```

--------------------------------

### Options > What To Bundle, Where To Search > --hidden-import MODULENAME, --hiddenimport MODULENAME

Source: https://github.com/pyinstaller/pyinstaller/blob/develop/doc/usage.rst

### --hidden-import MODULENAME, --hiddenimport MODULENAME

Name an import not visible in the code of the script(s). This option can be
used multiple times.

--------------------------------

### Windows BAT file pyinstaller command with line continuations

Source: https://github.com/pyinstaller/pyinstaller/blob/develop/doc/usage.rst

Use this batch command to keep long PyInstaller invocations readable on Windows. It uses the caret (^) for line continuation and includes options like --onefile, --nowindow, --add-data, --add-binary, --hidden-import, and --icon, ending with the spec file.

```default
pyinstaller --noconfirm --log-level=WARN ^
    --onefile --nowindow ^
    --add-data="README:." ^
    --add-data="image1.png:img" ^
    --add-binary="libfoo.so:lib" ^
    --hidden-import=secret1 ^
    --hidden-import=secret2 ^
    --icon=..\MLNMFLCN.ICO ^
    myscript.spec
```

--------------------------------

### Bundling data files (Flask templates, static folders) via --add-data

Source: https://github.com/pyinstaller/pyinstaller/blob/develop/PyInstaller/building/makespec.py

The CLI option that collects extra data files/directories (e.g. Flask templates and static folders) into the bundle. It documents the source:dest_dir syntax, that dest_dir is relative to the top-level application directory, and that the option may be repeated; collected data is available at runtime under sys._MEIPASS (onefile) or the top-level app directory (onedir) via the datas= list in the generated spec.

```python
    g.add_argument(
        '--add-data',
        action=SourceDestAction,
        dest='datas',
        help="Additional data files or directories containing data files to be added to the application. The argument "
        'value should be in form of "source:dest_dir", where source is the path to file (or directory) to be '
        "collected, dest_dir is the destination directory relative to the top-level application directory, and both "
        "paths are separated by a colon (:). To put a file in the top-level application directory, use . as a "
        "dest_dir. This option can be used multiple times."
    )
```

--------------------------------

### Add data files with datas= in spec file

Source: https://github.com/pyinstaller/pyinstaller/blob/develop/doc/spec-files.rst

Use the datas= argument in the Analysis call to add data files. The list contains tuples where the first string is the source file or glob pattern and the second is the destination folder in the bundle.

```default
a = Analysis(...
         datas= [ ('src/README.txt', '.') ],
         ...
         )
```
