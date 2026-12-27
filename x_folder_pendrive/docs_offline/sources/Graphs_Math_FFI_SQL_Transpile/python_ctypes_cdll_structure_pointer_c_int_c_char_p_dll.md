# python — ctypes CDLL Structure pointer c_int c_char_p dll

- Category: Graphs_Math_FFI_SQL_Transpile
- Library ID: /python/cpython
- Source: Context7 MCP

### ctypes.c_char_p

Source: https://github.com/python/cpython/blob/main/Doc/library/ctypes.rst

Represents the C char * datatype when it points to a zero-terminated string. For a general character pointer that may also point to binary data, `POINTER(c_char)` must be used. The constructor accepts an integer address, or a bytes object.

```APIDOC
## ctypes.c_char_p

### Description
Represents the C char * datatype when it points to a zero-terminated string. For a general character pointer that may also point to binary data, `POINTER(c_char)` must be used. The constructor accepts an integer address, or a bytes object.

### Constructor
- **initializer** (int or bytes) - Optional - Integer address or bytes object.
```

--------------------------------

### Assign c_int array to POINTER(c_int) field in Structure

Source: https://github.com/python/cpython/blob/main/Doc/library/ctypes.rst

Shows that ctypes accepts a compatible array instance for a POINTER(c_int) field. The Bar structure has a values field of type POINTER(c_int), and an array of c_int is assigned to it.

```python3
>>> class Bar(Structure):
...     _fields_ = [("count", c_int), ("values", POINTER(c_int))]
...
>>> bar = Bar()
>>> bar.values = (c_int * 3)(1, 2, 3)
>>> bar.count = 3
>>> for i in range(bar.count):
...     print(bar.values[i])
...
1
2
3
>>>
```

--------------------------------

### ctypes.CDLL

Source: https://github.com/python/cpython/blob/main/Doc/library/ctypes.rst

Represents a loaded shared library. Functions in this library use the standard C calling convention and are assumed to return int. The Python global interpreter lock is released before calling any function exported by these libraries, and reacquired afterwards.

```APIDOC
## ctypes.CDLL

### Description
Represents a loaded shared library. Functions in this library use the standard C calling convention and are assumed to return int. The Python global interpreter lock is released before calling any function exported by these libraries, and reacquired afterwards. For different function behavior, use a subclass: OleDLL, WinDLL, or PyDLL.

### Method
Constructor

### Endpoint
ctypes.CDLL(name, mode=DEFAULT_MODE, handle=None, use_errno=False, use_last_error=False, winmode=None)

### Parameters
- **name** (str or None) - Required - The pathname of the shared library to open. If name does not contain a path separator, the library is found in a platform-specific way. On non-Windows systems, name can be None, in which case dlopen() is called with NULL, opening the main program as a "library".
- **mode** (int) - Optional - Specifies how the library is loaded. On Windows, mode is ignored. On posix systems, RTLD_NOW is always added, and is not configurable.
- **handle** (int) - Optional - An existing handle to an already loaded shared library. If provided, name is only used to set the _name attribute. If None, the underlying platform's dlopen() or LoadLibraryExW function is used to load the library.
- **use_errno** (bool) - Optional - When set to true, enables a ctypes mechanism that allows accessing the system errno error number in a safe way. ctypes maintains a thread-local copy of the system's errno variable; if you call foreign functions created with use_errno=True then the errno value before the function call is swapped with the ctypes private copy, the same happens immediately after the function call. This mechanism only works for libraries that use the same C runtime library as the interpreter itself.
- **use_last_error** (bool) - Optional - When set to true, enables the same mechanism for the Windows error code which is managed by the GetLastError() and SetLastError() Windows API functions; ctypes.get_last_error() and ctypes.set_last_error() are used to request and change the ctypes private copy of the windows error code.
- **winmode** (int) - Optional - Used on Windows to specify how the library is loaded (since mode is ignored). It takes any value that is valid for the Win32 API LoadLibraryExW flags parameter. When omitted, the default is to use the flags that result in the most secure DLL load, which avoids issues such as DLL hijacking. Passing the full path to the DLL is the safest way to ensure the correct library and dependencies are loaded.

### Response
#### Success Response
- **CDLL instance** - A loaded shared library object.

### Errors
- **OSError** - On Windows, creating a CDLL instance may fail even if the DLL name exists. When a dependent DLL of the loaded DLL is not found, an OSError error is raised with the message "[WinError 126] The specified module could not be found". This error message does not contain the name of the missing DLL because the Windows API does not return this information making this error hard to diagnose. To resolve this error and determine which DLL is not found, you need to find the list of dependent DLLs and determine which one is not found using Windows debugging and tracing tools.

### Version Changed
Changed in version 3.8: Added winmode parameter.
```

--------------------------------

### Create a pointer with ctypes.pointer()

Source: https://github.com/python/cpython/blob/main/Doc/library/ctypes.rst

Use ctypes.pointer() to create a pointer instance from a ctypes type. The example creates a c_int and a pointer to it.

```python3
>>> from ctypes import *
>>> i = c_int(42)
>>> pi = pointer(i)
>>>
```

--------------------------------

### Define struct_frozen for _PyImport_FrozenBootstrap

Source: https://github.com/python/cpython/blob/main/Doc/library/ctypes.rst

Define a ctypes Structure matching the _frozen record to access the _PyImport_FrozenBootstrap pointer. The fields are name, code, size, and is_package.

```python3
>>> from ctypes import *
>>>
>>> class struct_frozen(Structure):
...     _fields_ = [("name", c_char_p),
...                 ("code", POINTER(c_ubyte)),
...                 ("size", c_int),
...                 ("is_package", c_int),
...                ]
...
>>>
```
