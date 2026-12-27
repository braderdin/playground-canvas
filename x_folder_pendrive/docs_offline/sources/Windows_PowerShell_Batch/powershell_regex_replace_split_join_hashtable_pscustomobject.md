# powershell — regex replace split join hashtable pscustomobject

- Category: Windows_PowerShell_Batch
- Library ID: /microsoftdocs/powershell-docs
- Source: Context7 MCP

### Replace multiple tokens iteratively using a hashtable

Source: https://github.com/microsoftdocs/powershell-docs/blob/main/reference/docs-conceptual/learn/deep-dives/everything-about-string-substitutions.md

Iterates through hashtable entries to substitute multiple formatted tokens within raw template content.

```powershell
$tokenList = @{
    Full_Name = 'Kevin Marquette'
    Location = 'Orange County'
    State = 'CA'
}

$letter = Get-Content -Path TemplateLetter.txt -RAW
foreach( $token in $tokenList.GetEnumerator() )
{
    $pattern = '#{0}#' -f $token.key
    $letter = $letter -replace $pattern, $token.Value
}
```

--------------------------------

### Cast an existing hashtable to PSCustomObject

Source: https://github.com/microsoftdocs/powershell-docs/blob/main/reference/docs-conceptual/learn/deep-dives/everything-about-hashtable.md

Casts a previously defined hashtable variable to [pscustomobject] when object property display is needed.

```powershell
$person = @{
    name = 'Kevin'
    age  = 36
}

[pscustomobject]$person

name  age
----  ---
Kevin  36
```

--------------------------------

### Create a custom object by casting a literal hashtable to [pscustomobject]

Source: https://github.com/microsoftdocs/powershell-docs/blob/main/reference/7.7/Microsoft.PowerShell.Core/About/about_PSCustomObject.md

Casts a literal hashtable directly to [pscustomobject], which preserves the declared order of key-value pairs.

```powershell
PS> $object3 = [pscustomobject]@{one=1; two=2}
PS> $object3 | Get-Member

   TypeName: System.Management.Automation.PSCustomObject

Name        MemberType   Definition
----        ----------   ----------
Equals      Method       bool Equals(System.Object obj)
GetHashCode Method       int GetHashCode()
GetType     Method       type GetType()
ToString    Method       string ToString()
one         NoteProperty int one=1
two         NoteProperty int two=2

PS> $object3

one two
--- ---
  1   2
```

--------------------------------

### Create a PSCustomObject from a hashtable literal

Source: https://github.com/microsoftdocs/powershell-docs/blob/main/reference/docs-conceptual/learn/deep-dives/everything-about-hashtable.md

Uses the [pscustomobject] type accelerator directly on a hashtable definition to expose keys as column names.

```powershell
$person = [pscustomobject]@{
    name = 'Kevin'
    age  = 36
}

$person

name  age
----  ---
Kevin  36
```

--------------------------------

### about_Comparison_Operators > Long description

Source: https://github.com/microsoftdocs/powershell-docs/blob/main/reference/7.7/Microsoft.PowerShell.Core/About/about_Comparison_Operators.md

**Replacement**

- `-replace`, `-ireplace`, `-creplace` - finds and replaces strings matching a
  regex pattern
