# cmake — add_executable target_link_libraries find_package build type

- Category: Compile_Security_Android_Cpp_CSharp
- Library ID: /kitware/cmake
- Source: Context7 MCP

### Downstream CMakeLists.txt using find_package and target_link_libraries

Source: https://github.com/kitware/cmake/blob/master/Help/guide/importing-exporting/Downstream/CMakeLists.txt

CMakeLists.txt for a downstream project that consumes the MathFunctions package. Requires CMake 3.15 or higher, sets C++11 as required, finds MathFunctions version 3.4.1 exactly, and links the imported target MathFunctions::MathFunctions to the myexe executable.

```cmake
cmake_minimum_required(VERSION 3.15)
project(Downstream)

# specify the C++ standard
set(CMAKE_CXX_STANDARD 11)
set(CMAKE_CXX_STANDARD_REQUIRED True)

# find MathFunctions
find_package(MathFunctions 3.4.1 EXACT)

# create executable
add_executable(myexe main.cc)

# use MathFunctions library
target_link_libraries(myexe PRIVATE MathFunctions::MathFunctions)
```

--------------------------------

### target_link_libraries(<target> ... <item>... ...)

Source: https://github.com/kitware/cmake/blob/master/Help/command/target_link_libraries.rst

Specifies libraries or flags to use when linking a given target and/or its dependents. Usage requirements from linked library targets are propagated. The named target must have been created by a command such as add_executable or add_library.

```APIDOC
## target_link_libraries(<target> ... <item>... ...)

### Description
Specifies libraries or flags to use when linking a given target and/or its dependents. Usage requirements from linked library targets are propagated. The named target must have been created by a command such as add_executable or add_library.

### Method
CMake command

### Endpoint
target_link_libraries(<target> ... <item>... ...)

### Parameters
#### Target
- **<target>** (string) - Required - The target to which libraries are linked. Must have been created by add_executable or add_library.

#### Items
- **<item>** (string) - Required - Each item may be a library target name, a full path to a library file, a plain library name, or a link flag.

### Response
No direct response; modifies the build system.

```

--------------------------------

### Finding a config-style package and linking its imported target to an executable

Source: https://github.com/kitware/cmake/blob/master/Help/guide/tutorial/Step11/TutorialProject/Tests/CMakeLists.txt

Tutorial solution showing how an executable target uses find_package(... REQUIRED) to consume a package's config files and target_link_libraries with the package's namespaced imported target (the pattern to reuse for SDL2::SDL2).

```cmake
add_executable(TestMathFunctions)

target_sources(TestMathFunctions
  PRIVATE
    TestMathFunctions.cxx
)

find_package(SimpleTest REQUIRED)

target_link_libraries(TestMathFunctions
  PRIVATE
    MathFunctions
    SimpleTest::SimpleTest
)

simpletest_discover_tests(TestMathFunctions)
```

--------------------------------

### add_executable(<name> <options>... <sources>...)

Source: https://github.com/kitware/cmake/blob/master/Help/command/add_executable.rst

Adds an executable target called <name> to be built from the specified source files. Options include WIN32, MACOSX_BUNDLE, and EXCLUDE_FROM_ALL.

```APIDOC
## add_executable(<name> <options>... <sources>...)

### Description
Adds an executable target called `<name>` to be built from the source files listed in the command invocation. The target name must be globally unique within the project. The actual file name of the executable is constructed based on native platform conventions.

### Method
add_executable

### Parameters
#### Positional Parameters
- **<name>** (string) - Required - The logical target name, must be globally unique.
- **<sources>** (list of file paths) - Optional - Source files to build the executable from. Can be omitted if added later using target_sources.

#### Options
- **WIN32** - Optional - Sets the WIN32_EXECUTABLE target property automatically.
- **MACOSX_BUNDLE** - Optional - Sets the MACOSX_BUNDLE target property automatically.
- **EXCLUDE_FROM_ALL** - Optional - Sets the EXCLUDE_FROM_ALL target property automatically.

### Notes
- Source arguments may use generator expressions with the syntax `$<...>` (added in version 3.1).
- Source files can be omitted if added later using target_sources (added in version 3.11).
- The executable file will be created in the build tree directory corresponding to the source tree directory where the command was invoked.
- See RUNTIME_OUTPUT_DIRECTORY and OUTPUT_NAME target properties to change the location and final file name.

```

--------------------------------

### CMakeLists.txt for find_package(TCL) with CTest

Source: https://github.com/kitware/cmake/blob/master/Tests/FindTCL/Test/CMakeLists.txt

Configures a CMake project that uses find_package(TCL REQUIRED) to locate Tcl and Tk, then builds test executables and registers them with CTest. The TCL and TK components expose variables such as TCL_INCLUDE_PATH, TCL_LIBRARY, TK_INCLUDE_PATH, and TK_LIBRARY, which are used for include directories and linking. Requires Tcl/Tk to be installed and discoverable; otherwise the find_package call will fail.

```cmake
cmake_minimum_required(VERSION 3.10)
project(TestFindTCL C)
include(CTest)

find_package(TCL REQUIRED)

add_executable(test_tcl main.c)
target_include_directories(test_tcl PRIVATE ${TCL_INCLUDE_PATH})
target_link_libraries(test_tcl PRIVATE ${TCL_LIBRARY})
add_test(NAME test_tcl COMMAND test_tcl)

add_executable(test_tk main_tk.c)
target_include_directories(test_tk PRIVATE ${TK_INCLUDE_PATH} ${TCL_INCLUDE_PATH})
target_link_libraries(test_tk PRIVATE ${TK_LIBRARY} ${TCL_LIBRARY})
add_test(NAME test_tk COMMAND test_tk)
```
