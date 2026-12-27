# bash — arrays loops conditionals functions parameter expansion quoting

- Category: Core_Other_Languages
- Library ID: /websites/gnu_software_bash_manual_html_node
- Source: Context7 MCP

### Bash parameter expansion with ${v-unset} and ${v:-unset-or-null}

Source: https://www.gnu.org/software/bash/manual/html_node/Shell-Parameter-Expansion.html

Shows how the colon affects null vs unset tests. Without colon, only unset triggers the default; with colon, null also triggers it.

```bash
$ v=123
$ echo ${v-unset}
123
$ echo ${v:-unset-or-null}
123
$ unset v
$ echo ${v-unset}
unset
$ v=
$ echo ${v-unset}

$ echo ${v:-unset-or-null}
unset-or-null
```

--------------------------------

### Reference array element with ${name[subscript]}

Source: https://www.gnu.org/software/bash/manual/html_node/Arrays.html

Accesses an array element. Braces are required to avoid conflicts with filename expansion. If subscript is '@' or '*', expands to all members; when double-quoted, ${name[*]} yields a single word separated by the first character of IFS, while ${name[@]} yields separate words.

```bash
${name[subscript]}
```

--------------------------------

### Bash parameter expansion with ${var:+word} and ${var+word}

Source: https://www.gnu.org/software/bash/manual/html_node/Shell-Parameter-Expansion.html

Shows how the colon affects the alternative value. With colon, null is treated as unset and nothing is substituted; without colon, null still substitutes the alternative.

```bash
$ var=123
$ echo ${var:+var is set and not null}
var is set and not null
$ echo ${var+var is set}
var is set
$ var=
$ echo ${var:+var is set and not null}

$ echo ${var+var is set}
var is set
$ unset var
$ echo ${var+var is set}

$ echo ${var:+var is set and not null}

$ 
```

--------------------------------

### 6.7 Arrays

Source: https://www.gnu.org/software/bash/manual/html_node/Arrays.html

An array element is referenced using `${name[subscript]}`. The braces are required to avoid conflicts with the shell’s filename expansion operators. If the subscript is ‘@’ or ‘\*’, the word expands to all members of the array name, unless otherwise noted in the description of a builtin or word expansion. These subscripts differ only when the word appears within double quotes. If the word is double-quoted, `${name[*]}` expands to a single word with the value of each array member separated by the first character of the `IFS` variable, and `${name[@]}` expands each element of name to a separate word. When there are no array members, `${name[@]}` expands to nothing. If the double-quoted expansion occurs within a word, the expansion of the first parameter is joined with the beginning part of the expansion of the original word, and the expansion of the last parameter is joined with the last part of the expansion of the original word. This is analogous to the expansion of the special parameters ‘@’ and ‘\*’.

--------------------------------

### Evaluate conditional expression with [[...]]

Source: https://www.gnu.org/software/bash/manual/html_node/Conditional-Constructs.html

Syntax for the [[...]] conditional construct. Returns zero (true) if expression is non-zero, non-zero (false) otherwise. Words between [[ and ]] do not undergo word splitting or filename expansion.

```bash
[[ expression ]]
```
