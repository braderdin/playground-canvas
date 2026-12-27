# python — tutorial control flow if for while break continue match case

- Category: Core_Python_Logic
- Library ID: /python/cpython
- Source: Context7 MCP

### Skipping to the next loop iteration using continue

Source: https://github.com/python/cpython/blob/main/Doc/tutorial/controlflow.rst

Continues with the next iteration of the loop when an even number is encountered, bypassing the remaining statements in the body.

```python3
>>> for num in range(2, 10):
...     if num % 2 == 0:
...         print(f"Found an even number {num}")
...         continue
...     print(f"Found an odd number {num}")
...
Found an even number 2
Found an odd number 3
Found an even number 4
Found an odd number 5
Found an even number 6
Found an odd number 7
Found an even number 8
Found an odd number 9
```

--------------------------------

### Handle conditional branches with if, elif, and else

Source: https://github.com/python/cpython/blob/main/Doc/tutorial/controlflow.rst

Evaluates condition expressions in order, executing the corresponding block for the first true condition. Zero or more elif clauses can be chained, and the else clause is optional.

```python
>>> x = int(input("Please enter an integer: "))
Please enter an integer: 42
>>> if x < 0:
...     x = 0
...     print('Negative changed to zero')
... elif x == 0:
...     print('Zero')
... elif x == 1:
...     print('Single')
... else:
...     print('More')
...
More
```

--------------------------------

### match Statements

Source: https://github.com/python/cpython/blob/main/Doc/tutorial/controlflow.rst

A [`match`](../reference/compound_stmts.md#match) statement takes an expression and compares its value to successive
patterns given as one or more case blocks.  This is superficially
similar to a switch statement in C, Java or JavaScript (and many
other languages), but it’s more similar to pattern matching in
languages like Rust or Haskell. Only the first pattern that matches
gets executed and it can also extract components (sequence elements
or object attributes) from the value into variables. If no case matches,
none of the branches is executed.

The simplest form compares a subject value against one or more literals:

Note the last block: the “variable name” `_` acts as a *wildcard* and
never fails to match.

You can combine several literals in a single pattern using `|` (“or”):

--------------------------------

### Generic syntax of a match statement with case patterns

Source: https://github.com/python/cpython/blob/main/Doc/whatsnew/3.10.rst

Shows the generic syntax for structural pattern matching using match and case statements. The wildcard case _ is optional and acts as a fallback when no other pattern matches.

```python3
match subject:
    case <pattern_1>:
        <action_1>
    case <pattern_2>:
        <action_2>
    case <pattern_3>:
        <action_3>
    case _:
        <action_wildcard>
```

--------------------------------

### Matching subject values against literal patterns

Source: https://github.com/python/cpython/blob/main/Doc/tutorial/controlflow.rst

Compares an expression against literal case values. The wildcard _ acts as a catch-all branch that never fails to match.

```python
def http_error(status):
    match status:
        case 400:
            return "Bad request"
        case 404:
            return "Not found"
        case 418:
            return "I'm a teapot"
        case _:
            return "Something's wrong with the internet"
```
