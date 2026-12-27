# bash — arrays loops getopts trap set -euo pipefail parameter expansion

- Category: Linux_Git_Vercel_CICD
- Library ID: /websites/gnu_software_bash_manual_html_node
- Source: Context7 MCP

### 4.1 Bourne Shell Builtins > getopts

Source: https://www.gnu.org/software/bash/manual/html_node/Bourne-Shell-Builtins.html

`getopts` is used by shell scripts or functions to parse positional parameters and obtain options and their arguments. optstring contains the option characters to be recognized; if a character is followed by a colon, the option is expected to have an argument, which should be separated from it by whitespace. The colon (‘:’) and question mark (‘?’) may not be used as option characters.

Each time it is invoked, `getopts` places the next option in the shell variable name, initializing name if it does not exist, and the index of the next argument to be processed into the variable `OPTIND`. `OPTIND` is initialized to 1 each time the shell or a shell script is invoked. When an option requires an argument, `getopts` places that argument into the variable `OPTARG`.

The shell does not reset `OPTIND` automatically; it must be manually reset between multiple calls to `getopts` within the same shell invocation to use a new set of parameters.

When it reaches the end of options, `getopts` exits with a return value greater than zero. `OPTIND` is set to the index of the first non-option argument, and name is set to ‘?’.

`getopts` normally parses the positional parameters, but if more arguments are supplied as arg values, `getopts` parses those instead.

`getopts` can report errors in two ways. If the first character of optstring is a colon, `getopts` uses _silent_ error reporting. In normal operation, `getopts` prints diagnostic messages when it encounters invalid options or missing option arguments. If the variable `OPTERR` is set to 0, `getopts` does not display any error messages, even if the first character of `optstring` is not a colon.

If `getopts` detects an invalid option, it places ‘?’ into name and, if not silent, prints an error message and unsets `OPTARG`. If `getopts` is silent, it assigns the option character found to `OPTARG` and does not print a diagnostic message.

If a required argument is not found, and `getopts` is not silent, it sets the value of name to a question mark (‘?’), unsets `OPTARG`, and prints a diagnostic message. If `getopts` is silent, it sets the value of name to a colon (‘:’), and sets `OPTARG` to the option character found.

`getopts` returns true if an option, specified or unspecified, is found. It returns false when it encounters the end of options or if an error occurs.

--------------------------------

### trap [-lpP] [action] [sigspec ...]

Source: https://www.gnu.org/software/bash/manual/html_node/Bourne-Shell-Builtins.html

Syntax for the trap builtin. The action is a command read and executed when the shell receives any of the signals sigspec. If action is absent (and there is a single sigspec) or equal to '-', each specified sigspec's disposition is reset to the value it had when the shell was started. If action is the null string, the signal is ignored by the shell and commands it invokes.

```bash
trap [-lpP] [action] [sigspec ...]
```

--------------------------------

### 4.3.1 The Set Builtin

Source: https://www.gnu.org/software/bash/manual/html_node/The-Set-Builtin.html

`-u`

Treat unset variables and parameters other than the special parameters ‘@’ or ‘\*’, or array variables subscripted with ‘@’ or ‘\*’, as an error when performing parameter expansion. An error message will be written to the standard error, and a non-interactive shell will exit.

--------------------------------

### 3.2.5.1 Looping Constructs > for

Source: https://www.gnu.org/software/bash/manual/html_node/Looping-Constructs.html

`for` ¶

The syntax of the `for` command is:

```
for name [ [in words ...] ; ] do commands; done
```

Expand words (see Shell Expansions), and then execute commands once for each word in the resultant list, with name bound to the current word. If ‘in words’ is not present, the `for` command executes the commands once for each positional parameter that is set, as if ‘in "$@"’ had been specified (see Special Parameters).

The return status is the exit status of the last command that executes. If there are no items in the expansion of words, no commands are executed, and the return status is zero.

--------------------------------

### Substring expansion on parameters and subscripted arrays

Source: https://www.gnu.org/software/bash/manual/html_node/Shell-Parameter-Expansion.html

Illustrates substring expansion with ${parameter:offset:length} on a string variable, positional parameter $1, and array element ${array[0]}. Negative offsets and lengths are shown, with a space required before negative offsets. Empty output lines appear when length is 0.

```bash
$ string=01234567890abcdefgh
$ echo ${string:7}
7890abcdefgh
$ echo ${string:7:0}

$ echo ${string:7:2}
78
$ echo ${string:7:-2}
7890abcdef
$ echo ${string: -7}
bcdefgh
$ echo ${string: -7:0}

$ echo ${string: -7:2}
bc
$ echo ${string: -7:-2}
bcdef
$ set -- 01234567890abcdefgh
$ echo ${1:7}
7890abcdefgh
$ echo ${1:7:0}

$ echo ${1:7:2}
78
$ echo ${1:7:-2}
7890abcdef
$ echo ${1: -7}
bcdefgh
$ echo ${1: -7:0}

$ echo ${1: -7:2}
bc
$ echo ${1: -7:-2}
bcdef
$ array[0]=01234567890abcdefgh
$ echo ${array[0]:7}
7890abcdefgh
$ echo ${array[0]:7:0}

$ echo ${array[0]:7:2}
78
$ echo ${array[0]:7:-2}
7890abcdef
$ echo ${array[0]: -7}
bcdefgh
$ echo ${array[0]: -7:0}

$ echo ${array[0]: -7:2}
bc
$ echo ${array[0]: -7:-2}
bcdef
```
