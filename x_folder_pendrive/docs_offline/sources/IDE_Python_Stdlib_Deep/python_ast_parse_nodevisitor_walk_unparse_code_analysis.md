# python — ast parse NodeVisitor walk unparse code analysis

- Category: IDE_Python_Stdlib_Deep
- Library ID: /python/cpython
- Source: Context7 MCP

### ast.unparse

Source: https://github.com/python/cpython/blob/main/Doc/library/ast.rst

Unparse an ast.AST object and generate a string with code that would produce an equivalent ast.AST object if parsed back with ast.parse().

```APIDOC
## ast.unparse

### Description
Unparse an `ast.AST` object and generate a string with code that would produce an equivalent `ast.AST` object if parsed back with `ast.parse()`.

### Method
Function

### Endpoint
ast.unparse(ast_obj)

### Parameters
- **ast_obj** (ast.AST) - Required - The AST object to unparse.

### Response
Returns a string containing the unparsed code.

### Notes
- The produced code string will not necessarily be equal to the original code that generated the `ast.AST` object (without any compiler optimizations, such as constant tuples/frozensets).
- Trying to unparse a highly complex expression would result with `RecursionError`.

### Version Changes
- Added in version 3.9.
```

--------------------------------

### ast.walk(node)

Source: https://github.com/python/cpython/blob/main/Doc/library/ast.rst

Recursively yield all descendant nodes in the tree starting at node (including node itself), in no specified order. This is useful if you only want to modify nodes in place and don’t care about the context.

```APIDOC
## ast.walk(node)

### Description
Recursively yield all descendant nodes in the tree starting at *node* (including *node* itself), in no specified order. This is useful if you only want to modify nodes in place and don’t care about the context.

### Parameters
- **node** (AST node) - Required - The root node of the tree to walk.

### Yields
- **AST node** - Each descendant node in the tree, including the root node.
```

--------------------------------

### ast.NodeVisitor

Source: https://github.com/python/cpython/blob/main/Doc/library/ast.rst

A node visitor base class that walks the abstract syntax tree and calls a visitor function for every node found. This class is meant to be subclassed, with the subclass adding visitor methods.

```APIDOC
## ast.NodeVisitor

### Description
A node visitor base class that walks the abstract syntax tree and calls a visitor function for every node found. This function may return a value which is forwarded by the `visit()` method. This class is meant to be subclassed, with the subclass adding visitor methods.

### Methods

#### visit(node)
Visit a node. The default implementation calls the method called `self.visit_*classname*` where *classname* is the name of the node class, or `generic_visit()` if that method doesn't exist.

#### generic_visit(node)
This visitor calls `visit()` on all children of the node. Note that child nodes of nodes that have a custom visitor method won't be visited unless the visitor calls `generic_visit()` or visits them itself.

#### visit_Constant(node)
Handles all constant nodes.

### Deprecated-removed
Deprecated since version 3.8, removed in version 3.14: Methods `visit_Num()`, `visit_Str()`, `visit_Bytes()`, `visit_NameConstant()` and `visit_Ellipsis()` will not be called in Python 3.14+. Add the `visit_Constant()` method instead to handle all constant nodes.
```

--------------------------------

### ast.parse

Source: https://github.com/python/cpython/blob/main/Doc/library/ast.rst

Parse the source into an AST node. Equivalent to compile(source, filename, mode, flags=FLAGS_VALUE, optimize=optimize, module=module), where FLAGS_VALUE is ast.PyCF_ONLY_AST if optimize <= 0 and ast.PyCF_OPTIMIZED_AST otherwise.

```APIDOC
## ast.parse

### Description
Parse the source into an AST node. Equivalent to `compile(source, filename, mode, flags=FLAGS_VALUE, optimize=optimize, module=module)`, where `FLAGS_VALUE` is `ast.PyCF_ONLY_AST` if `optimize <= 0` and `ast.PyCF_OPTIMIZED_AST` otherwise.

### Method
Function

### Endpoint
ast.parse(source, filename='<unknown>', mode='exec', *, type_comments=False, feature_version=None, optimize=-1, module=None)

### Parameters
- **source** (str) - Required - The source code to parse.
- **filename** (str) - Optional - The filename to use in error messages. Default is '<unknown>'.
- **mode** (str) - Optional - The mode to parse in. Default is 'exec'. Can be 'exec', 'eval', 'single', or 'func_type'.
- **type_comments** (bool) - Optional - If True, the parser is modified to check and return type comments as specified by PEP 484 and PEP 526. Default is False.
- **feature_version** (tuple) - Optional - A tuple (major, minor) to attempt to parse using that Python version's grammar. Default is None.
- **optimize** (int) - Optional - Optimization level. Default is -1.
- **module** (str) - Optional - The module name. Default is None.

### Response
Returns an AST node (ast.AST).

### Notes
- If source contains a null character (\0), ValueError is raised.
- Successfully parsing source code into an AST object doesn't guarantee that the source code provided is valid Python code that can be executed as the compilation step can raise further SyntaxError exceptions.
- ast.parse() won't do any scoping checks, which the compilation step does.
- It is possible to crash the Python interpreter with a sufficiently large/complex string due to stack depth limitations in Python's AST compiler.

### Version Changes
- Changed in version 3.8: Added type_comments, mode='func_type' and feature_version.
- Changed in version 3.13: The minimum supported version for feature_version is now (3, 7). The optimize argument was added.
- Added in version 3.15: Added the module parameter.
```

--------------------------------

### ast.parse and ast.walk

Source: https://github.com/python/cpython/blob/main/Lib/ast.py

ast.parse builds an AST by calling compile() with PyCF_ONLY_AST (plus optional PyCF_OPTIMIZED_AST/PyCF_TYPE_COMMENTS), while ast.walk performs a breadth-first traversal that yields every node in the tree (including the root itself) via a deque, so Constant and all other node types are visited without needing any special handling.

```python
def parse(source, filename='<unknown>', mode='exec', *,
          type_comments=False, feature_version=None, optimize=-1, module=None):
    """
    Parse the source into an AST node.
    Equivalent to compile(source, filename, mode, PyCF_ONLY_AST).
    Pass type_comments=True to get back type comments where the syntax allows.
    """
    flags = PyCF_ONLY_AST
    if optimize > 0:
        flags |= PyCF_OPTIMIZED_AST
    if type_comments:
        flags |= PyCF_TYPE_COMMENTS
    if feature_version is None:
        feature_version = -1
    elif isinstance(feature_version, tuple):
        major, minor = feature_version  # Should be a 2-tuple.
        if major != 3:
            raise ValueError(f"Unsupported major version: {major}")
        feature_version = minor
    # Else it should be an int giving the minor version for 3.x.
    return compile(source, filename, mode, flags,
                   _feature_version=feature_version, optimize=optimize,
                   module=module)
# ...
def walk(node):
    """
    Recursively yield all descendant nodes in the tree starting at *node*
    (including *node* itself), in no specified order.  This is useful if you
    only want to modify nodes in place and don't care about the context.
    """
    from collections import deque
    todo = deque([node])
    while todo:
        node = todo.popleft()
        todo.extend(iter_child_nodes(node))
        yield node
```
