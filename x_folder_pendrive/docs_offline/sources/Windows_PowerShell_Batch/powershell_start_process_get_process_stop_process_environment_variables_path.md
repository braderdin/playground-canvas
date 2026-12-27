# powershell — start-process get-process stop-process environment variables path

- Category: Windows_PowerShell_Batch
- Library ID: /microsoftdocs/powershell-docs
- Source: Context7 MCP

### Start-Process

Source: https://github.com/microsoftdocs/powershell-docs/blob/main/reference/7.7/Microsoft.PowerShell.Management/Start-Process.md

Starts one or more processes on the local computer. Allows configuration of process arguments, custom execution credentials, environment variable overrides, and the target executable or file path.

```APIDOC
## Start-Process

### Description
Starts one or more processes on the local computer. You can specify arguments, user credentials, environment variables, and the target file path to run.

### Syntax / Invocation
`Start-Process [-FilePath] <String> [[-ArgumentList] <String[]>] [-Credential <PSCredential>] [-Environment <Hashtable>]`

### Parameters

- **-FilePath** (`System.String`) - Required - Position: 0
  Specifies the path and filename of the program that runs in the process. Aliases: `PSPath`, `Path`.

- **-ArgumentList** (`System.String[]`) - Optional - Position: 1
  Specifies parameters or parameter values to use when starting the process. Can be passed as a single string or an array of strings. Aliases: `Args`.

- **-Credential** (`System.Management.Automation.PSCredential`) - Optional - Position: Named
  Specifies a user account that has permission to perform this action. Defaults to the current user. Aliases: `RunAs`.

- **-Environment** (`System.Collections.Hashtable`) - Optional - Position: Named
  Specifies one or more environment variables to override for the process as a hashtable. To unset an environment variable, specify its value as `$null`.

### Example
```powershell
$Env:FOO = 'foo'
Start-Process pwsh -NoNewWindow -ArgumentList '-c', '$Env:FOO'
Start-Process pwsh -NoNewWindow -ArgumentList '-c', '$Env:FOO' -Environment @{
    FOO  = 'bar'
}
Start-Process pwsh -NoNewWindow -ArgumentList '-c', '$Env:FOO' -Environment @{
    FOO  = $null
}
```
```

--------------------------------

### PARAMETERS > -Environment

Source: https://github.com/microsoftdocs/powershell-docs/blob/main/reference/7.7/Microsoft.PowerShell.Management/Start-Process.md

Specifies one or more environment variables to override for the process as a hash table. Specify
the name of an environment variable as a key in the hash table and the desired value. To unset an
environment variable, specify its value as `$null`.

The specified variables are replaced in the process. When you specify the `PATH` environment
variable it's replaced with the value of `$PSHOME` followed by the specified value from this
parameter. On Windows, the command appends the values for `PATH` in the Machine and User scopes
after the new value.

This parameter was added in PowerShell 7.4.

--------------------------------

### Override environment variables for a process

Source: https://github.com/microsoftdocs/powershell-docs/blob/main/reference/7.7/Microsoft.PowerShell.Management/Start-Process.md

Use the -Environment parameter to override or unset environment variables in a new process without modifying the current session. Setting a variable to $null removes it from the started process.

```powershell
$Env:FOO = 'foo'
Start-Process pwsh -NoNewWindow -ArgumentList '-c', '$Env:FOO'
Start-Process pwsh -NoNewWindow -ArgumentList '-c', '$Env:FOO' -Environment @{
    FOO  = 'bar'
}
Start-Process pwsh -NoNewWindow -ArgumentList '-c', '$Env:FOO' -Environment @{
    FOO  = $null
}
```

```Output
foo
bar

```

--------------------------------

### Start-Process inherits process-scoped environment variables

Source: https://github.com/microsoftdocs/powershell-docs/blob/main/reference/7.7/Microsoft.PowerShell.Management/Start-Process.md

Sets a process-scoped environment variable with `$Env:FOO = 'foo'` in the current session and starts child processes with Start-Process. The first child prints `foo`, demonstrating that the variable is inherited by Start-Process by default (the same default inheritance behavior applies in Windows PowerShell 5.1). The `-Environment` parameter (added in 7.4) can override or remove variables for the child process.

```powershell
$Env:FOO = 'foo'
Start-Process pwsh -NoNewWindow -ArgumentList '-c', '$Env:FOO'
Start-Process pwsh -NoNewWindow -ArgumentList '-c', '$Env:FOO' -Environment @{
    FOO  = 'bar'
}
Start-Process pwsh -NoNewWindow -ArgumentList '-c', '$Env:FOO' -Environment @{
    FOO  = $null
}
```

--------------------------------

### Example 9: Overriding an environment variable for a process

Source: https://github.com/microsoftdocs/powershell-docs/blob/main/reference/7.7/Microsoft.PowerShell.Management/Start-Process.md

By default, when you use `Start-Process`, the new process is created with the same environment
variables as the current session. You can use the **Environment** parameter to override the values
of those variables.

In this example, the environment variable `FOO` is added to the session with `foo` as the value.

The example runs `Start-Process` three times, returning the value of `FOO` each time. The first
command doesn't override the environment variable. In the second command, `FOO` is set to `bar`. In
the third command, `FOO` is set to `$null`, which removes it.
