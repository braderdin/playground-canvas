# python — list dict set comprehension generators yield iterators

- Category: Core_Python_Logic
- Library ID: /python/cpython
- Source: Context7 MCP

### Generator expressions and list comprehensions

Source: https://github.com/python/cpython/blob/main/Doc/howto/functional.rst

With a list comprehension, you get back a Python list; `stripped_list` is a
list containing the resulting lines, not an iterator.  Generator expressions
return an iterator that computes the values as necessary, not needing to
materialize all the values at once.  This means that list comprehensions aren’t
useful if you’re working with iterators that return an infinite stream or a very
large amount of data.  Generator expressions are preferable in these situations.

Generator expressions are surrounded by parentheses (“()”) and list
comprehensions are surrounded by square brackets (“[]”).  Generator expressions
have the form:

--------------------------------

### Generator expressions

Source: https://github.com/python/cpython/blob/main/Doc/reference/expressions.rst

At runtime, a generator expression evaluates to a [generator iterator](../glossary.md#term-generator-iterator)
which yields the same values as the corresponding list comprehension:

--------------------------------

### Strip whitespace using generator expression and list comprehension

Source: https://github.com/python/cpython/blob/main/Doc/howto/functional.rst

Use a generator expression to get an iterator or a list comprehension to get a list. Both strip whitespace from each string in line_list.

```python3
>>> line_list = ['  line 1\n', 'line 2  \n', ' \n', '']

>>> # Generator expression -- returns iterator
>>> stripped_iter = (line.strip() for line in line_list)

>>> # List comprehension -- returns list
>>> stripped_list = [line.strip() for line in line_list]
```

--------------------------------

### Create a generator expression with parentheses

Source: https://github.com/python/cpython/blob/main/Doc/reference/expressions.rst

Use parentheses instead of brackets to create a generator expression. The expression evaluates to a generator iterator that yields values lazily.

```python3
>>> iterator = (x ** 2 for x in range(10))
>>> iterator
<generator object <genexpr> at ...>
```

--------------------------------

### Porting to Python 3.8 > Changes in Python behavior

Source: https://github.com/python/cpython/blob/main/Doc/whatsnew/3.8.rst

Yield expressions (both `yield` and `yield from` clauses) are now disallowed
in comprehensions and generator expressions (aside from the iterable expression
in the leftmost `for` clause).
(Contributed by Serhiy Storchaka in [bpo-10544](https://bugs.python.org/issue?@action=redirect&bpo=10544).)
