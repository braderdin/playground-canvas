# python — re regex compile sub findall named groups

- Category: Python_Stdlib_Diagnostics_Data
- Library ID: /python/cpython
- Source: Context7 MCP

### Use named group backreferences in replacement string

Source: https://github.com/python/cpython/blob/main/Doc/howto/regex.rst

Replacement strings can use \g<name> or \g<number> to refer to named or numbered groups. These substitutions are equivalent.

```python
>>> p = re.compile('section{ (?P<name> [^}]* ) }', re.VERBOSE)
>>> p.sub(r'subsection{\1}','section{First}')
'subsection{First}'
>>> p.sub(r'subsection{\g<1>}','section{First}')
'subsection{First}'
>>> p.sub(r'subsection{\g<name>}','section{First}')
'subsection{First}'
```

--------------------------------

### Doc/library/re.rst > (?...) > (?P<name>...)

Source: https://github.com/python/cpython/blob/main/Doc/library/re.rst

Similar to regular parentheses, but the substring matched by the group is
accessible via the symbolic group name *name*.  Group names must be valid
Python identifiers, and in [`bytes`](../builtins/stdtypes.md#bytes) patterns they can only contain
bytes in the ASCII range.  Each group name must be defined only once within
a regular expression.  A symbolic group is also a numbered group, just as if
the group were not named.

Named groups can be referenced in three contexts.  If the pattern is
`(?P<quote>['"]).*?(?P=quote)` (i.e. matching a string quoted with either
single or double quotes):

| Context of reference to group “quote”                       | Ways to reference it                               |
|-------------------------------------------------------------|----------------------------------------------------|
| in the same pattern itself                                  | * `(?P=quote)` (as shown)<br/>* `\1`               |
| when processing match object *m*                            | * `m.group('quote')`<br/>* `m.end('quote')` (etc.) |
| in a string passed to the *repl*<br/>argument of `re.sub()` | * `\g<quote>`<br/>* `\g<1>`<br/>* `\1`             |

--------------------------------

### Retrieve named group by name or number with re.compile

Source: https://github.com/python/cpython/blob/main/Doc/howto/regex.rst

Named groups `(?P<name>...)` behave like capturing groups and can be accessed by name or number. Both `m.group('word')` and `m.group(1)` return the same match.

```python3
>>> p = re.compile(r'(?P<word>\b\w+\b)')
>>> m = p.search( '(((( Lots of punctuation )))' )
>>> m.group('word')
'Lots'
>>> m.group(1)
'Lots'
```

--------------------------------

### Pattern.sub(repl, string, count=0)

Source: https://github.com/python/cpython/blob/main/Doc/library/re.rst

Identical to the sub() function, using the compiled pattern. Returns the string obtained by replacing the leftmost non-overlapping occurrences of the pattern in string with the replacement repl.

```APIDOC
## Pattern.sub(repl, string, count=0)

### Description
Identical to the sub() function, using the compiled pattern.

### Method
Pattern.sub

### Parameters
- **repl** (str or callable) - Required - The replacement string or a callable.
- **string** (str) - Required - The string to process.
- **count** (int) - Optional - Maximum number of replacements. Default is 0 (replace all).

### Response
Returns a new string with replacements made.
```

--------------------------------

### Doc/howto/regex.rst > .sub(replacement, string)

Source: https://github.com/python/cpython/blob/main/Doc/howto/regex.rst

There’s also a syntax for referring to named groups as defined by the
`(?P<name>...)` syntax.  `\g<name>` will use the substring matched by the
group named `name`, and  `\g<number>`  uses the corresponding group number.
`\g<2>` is therefore equivalent to `\2`,  but isn’t ambiguous in a
replacement string such as `\g<2>0`.  (`\20` would be interpreted as a
reference to group 20, not a reference to group 2 followed by the literal
character `'0'`.)  The following substitutions are all equivalent, but use all
three variations of the replacement string.
