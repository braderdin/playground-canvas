# python — exceptions try except else finally raise custom exception

- Category: Core_Python_Logic
- Library ID: /python/cpython
- Source: Context7 MCP

### `finally` clause

Source: https://github.com/python/cpython/blob/main/Doc/reference/compound_stmts.rst

If `finally` is present, it specifies a ‘cleanup’ handler.  The
[`try`](#try) clause is executed, including any [`except`](#except)
and [`else`](#except-else) clauses.
If an exception occurs in any of the clauses and is not handled,
the exception is temporarily saved.
The `finally` clause is executed.  If there is a saved exception
it is re-raised at the end of the `finally` clause.
If the `finally` clause raises another exception, the saved exception
is set as the context of the new exception.
If the `finally` clause executes a [`return`](simple_stmts.md#return), [`break`](simple_stmts.md#break)
or [`continue`](simple_stmts.md#continue) statement, the saved exception is discarded. For example,
this function returns 42.

--------------------------------

### else clause

Source: https://github.com/python/cpython/blob/main/Doc/reference/compound_stmts.rst

The optional `else` clause is executed if the control flow leaves the
[`try`](#try) suite, no exception was raised, and no [`return`](simple_stmts.md#return),
[`continue`](simple_stmts.md#continue), or [`break`](simple_stmts.md#break) statement was executed.  Exceptions in
the `else` clause are not handled by the preceding [`except`](#except)
clauses.

--------------------------------

### Using try, except, else, and finally in divide function

Source: https://github.com/python/cpython/blob/main/Doc/tutorial/errors.rst

This example shows the execution order of try, except, else, and finally clauses. The finally clause always executes, even when an unhandled exception occurs.

```python3
>>> def divide(x, y):
...     try:
...         result = x / y
...     except ZeroDivisionError:
...         print("division by zero!")
...     else:
...         print("result is", result)
...     finally:
...         print("executing finally clause")
...
>>> divide(2, 1)
result is 2.0
executing finally clause
>>> divide(2, 0)
division by zero!
executing finally clause
>>> divide("2", "1")
executing finally clause
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
    divide("2", "1")
    ~~~~~~^^^^^^^^^^
  File "<stdin>", line 3, in divide
    result = x / y
             ~~^~~
TypeError: unsupported operand type(s) for /: 'str' and 'str'
```

--------------------------------

### Handling Exceptions

Source: https://github.com/python/cpython/blob/main/Doc/tutorial/errors.rst

The [`try`](../reference/compound_stmts.md#try) … [`except`](../reference/compound_stmts.md#except) statement has an optional *else
clause*, which, when present, must follow all *except clauses*.  It is useful
for code that must be executed if the *try clause* does not raise an exception.
For example:

--------------------------------

### Defining Clean-up Actions

Source: https://github.com/python/cpython/blob/main/Doc/tutorial/errors.rst

* If an exception occurs during execution of the `try`
  clause, the exception may be handled by an [`except`](../reference/compound_stmts.md#except)
  clause. If the exception is not handled by an `except`
  clause, the exception is re-raised after the `finally`
  clause has been executed.
* An exception could occur during execution of an `except`
  or `else` clause. Again, the exception is re-raised after
  the `finally` clause has been executed.
* If the `finally` clause executes a [`break`](../reference/simple_stmts.md#break),
  [`continue`](../reference/simple_stmts.md#continue) or [`return`](../reference/simple_stmts.md#return) statement, exceptions are not
  re-raised. This can be confusing and is therefore discouraged. From
  version 3.14 the compiler emits a [`SyntaxWarning`](../builtins/exceptions.md#SyntaxWarning) for it
  (see [**PEP 765**](https://peps.python.org/pep-0765/)).
* If the `try` statement reaches a [`break`](../reference/simple_stmts.md#break),
  [`continue`](../reference/simple_stmts.md#continue) or [`return`](../reference/simple_stmts.md#return) statement, the
  `finally` clause will execute just prior to the
  `break`, `continue` or `return`
  statement’s execution.
* If a `finally` clause includes a `return`
  statement, the returned value will be the one from the
  `finally` clause’s `return` statement, not the
  value from the `try` clause’s `return`
  statement. This can be confusing and is therefore discouraged. From
  version 3.14 the compiler emits a [`SyntaxWarning`](../builtins/exceptions.md#SyntaxWarning) for it
  (see [**PEP 765**](https://peps.python.org/pep-0765/)).
