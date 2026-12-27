# hatchling — pyproject.toml build-system packages include exclude

- Category: Python_CLI_TUI_Packaging
- Library ID: /pypa/hatch
- Source: Context7 MCP

### Configure build targets with tool.hatch.build

Source: https://github.com/pypa/hatch/blob/master/docs/build.md

Configure build targets in the tool.hatch.build table. The sdist target excludes the .github and docs directories, while the wheel target specifies the packages to include.

```toml
[tool.hatch.build.targets.sdist]
exclude = [
  "/.github",
  "/docs",
]

[tool.hatch.build.targets.wheel]
packages = ["src/foo"]

```

--------------------------------

### Build configuration > File selection > Patterns

Source: https://github.com/pypa/hatch/blob/master/docs/config/build.md

### Patterns

You can set the `include` and `exclude` options to select exactly which files will be shipped in each build, with `exclude` taking precedence. Every entry represents a [Git-style glob pattern](https://git-scm.com/docs/gitignore#_pattern_format).

For example, the following configuration:

```toml config-example
[tool.hatch.build.targets.sdist]
include = [
  "pkg/*.py",
  "/tests",
]
exclude = [
  "*.json",
  "pkg/_compat.py",
]
```

will exclude every file with a `.json` extension, and will include everything under a `tests` directory located at the root and every file with a `.py` extension that is directly under a `pkg` directory located at the root except for `_compat.py`.

--------------------------------

### Configure include and exclude patterns

Source: https://github.com/pypa/hatch/blob/master/docs/config/build.md

Example of using include and exclude options to select files for a build. Exclude takes precedence over include. Patterns are Git-style glob patterns.

```toml
[tool.hatch.build.targets.sdist]
include = [
  "pkg/*.py",
  "/tests",
]
exclude = [
  "*.json",
  "pkg/_compat.py",
]
```

--------------------------------

### Build configuration > File selection > Explicit selection

Source: https://github.com/pypa/hatch/blob/master/docs/config/build.md

### Explicit selection

#### Generic

You can use the `only-include` option to prevent directory traversal starting at the project root and only select specific relative paths to directories or files. Using this option ignores any defined [`include` patterns](#patterns).

```toml config-example
[tool.hatch.build.targets.sdist]
only-include = ["pkg", "tests/unit"]
```

#### Packages

The `packages` option is semantically equivalent to `only-include` (which takes precedence) except that the shipped path will be collapsed to only include the final component.

So for example, if you want to ship a package `foo` that is stored in a directory `src` you would do:

```toml config-example
[tool.hatch.build.targets.wheel]
packages = ["src/foo"]
```

--------------------------------

### Hatch pyproject.toml build configuration

Source: https://github.com/pypa/hatch/blob/master/docs/meta/faq.md

Hatch pyproject.toml configuration that replaces setup.py and MANIFEST.in. Defines the build system, project metadata, dynamic version from src/foo/__about__.py, and sdist include paths.

```toml
[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"

[project]
name = "foo"
description = "..."
readme = "README.md"
authors = [
  { name = "...", email = "..." },
]
classifiers = [
  "...",
]
keywords = [
  "...",
]
requires-python = ">=3.8"
dependencies = [
  "...",
]
dynamic = ["version"]

[project.urls]
Documentation = "..."
Source = "..."

[project.optional-dependencies]
feature = ["..."]

[project.scripts]
foo = "foo.cli:main"

[tool.hatch.version]
path = "src/foo/__about__.py"

[tool.hatch.build.targets.sdist]
include = [
  "/src",
  "/tests",
]
```
