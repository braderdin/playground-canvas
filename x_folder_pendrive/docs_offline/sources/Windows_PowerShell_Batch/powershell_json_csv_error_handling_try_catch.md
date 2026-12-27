# powershell — json csv error handling try catch

- Category: Windows_PowerShell_Batch
- Library ID: /microsoftdocs/powershell-docs
- Source: Context7 MCP

### Using -ErrorAction Stop with try/catch and the $_ diagnostic variable

Source: https://github.com/microsoftdocs/powershell-docs/blob/main/reference/docs-conceptual/learn/deep-dives/everything-about-exceptions.md

Directly answers the ErrorAction Stop + catch diagnostic part of the query: -ErrorAction Stop escalates non-terminating errors (including Write-Error) to terminating errors that stop execution and can be handled by a catch block, where the exception details are available via $_.

```powershell
try
{
    Start-Something
}
catch
{
    Write-Output "Something threw an exception"
    Write-Output $_
}

try
{
    Start-Something -ErrorAction Stop
}
catch
{
    Write-Output "Something threw an exception or used Write-Error"
    Write-Output $_
}
```

--------------------------------

### Handle errors > `try/catch/finally`

Source: https://github.com/microsoftdocs/powershell-docs/blob/main/reference/7.7/Microsoft.PowerShell.Core/About/about_Error_Handling.md

Use `try/catch/finally` to handle statement-terminating and script-terminating
errors. When an error occurs inside a `try` block, PowerShell searches for a
matching `catch` block. The `finally` block always runs, whether or not an
error occurred.

Inside a `try` block, the engine sets an internal flag that causes non-
terminating errors escalated by `-ErrorAction Stop` or
`$ErrorActionPreference = 'Stop'` to propagate to the `catch` block. This
is designed behavior, not a special case.

For full syntax details, see [about_Try_Catch_Finally][12].

--------------------------------

### Handle errors using try, catch, and finally blocks

Source: https://github.com/microsoftdocs/powershell-docs/blob/main/reference/7.7/Microsoft.PowerShell.Core/About/about_Language_Keywords.md

Defines a guarded statement list to check for errors during execution, handling exceptions with catch and cleanup logic with finally.

```Syntax
try {<statement list>}
catch [[<error type>]] {<statement list>}
finally {<statement list>}
```

--------------------------------

### Handle errors using try/catch syntax

Source: https://github.com/microsoftdocs/powershell-docs/blob/main/reference/7.7/Microsoft.PowerShell.Core/About/about_Language_Keywords.md

Specifies a statement list to run if an error occurs in the accompanying try statement list. The error type specification is optional and requires brackets when used.

```Syntax
try {<statement list>}
catch [[<error type>]] {<statement list>}
```

--------------------------------

### about_Try_Catch_Finally > Long description

Source: https://github.com/microsoftdocs/powershell-docs/blob/main/reference/7.7/Microsoft.PowerShell.Core/About/about_Try_Catch_Finally.md

Use `try`, `catch`, and `finally` blocks to respond to or handle terminating
errors in scripts. PowerShell has two kinds of terminating errors:

- _statement-terminating_ errors that stop the current statement and
- _script-terminating_ errors that unwind the entire call stack

Both kinds are caught by `try/catch`. You can also use the `trap` statement to
handle terminating errors. For more information, see [about_Trap][05]. For a
comprehensive overview of all error types, see [about_Error_Handling][06].

A statement-terminating error stops the current statement from running, but
PowerShell continues at the next statement unless the error is also
script-terminating. A script-terminating error (such as an error produced by
the `throw` keyword) stops the entire script unless caught by a `try/catch`
block or `trap` statement.

> [!NOTE]
> `$ErrorActionPreference` can suppress `throw`. When set to `SilentlyContinue`
> or `Ignore`, the error doesn't propagate and execution continues at the next
> statement. For details, see the _Script-terminating errors_ section of
> [about_Error_Handling][07].
