# Reference: ast_grep_github_io_catalog_go
> Source: https://ast-grep.github.io/catalog/go.md | Category: DevOps_Docker_Caddy_Testing

---
url: /catalog/go.md
---
# Go

This page curates a list of example ast-grep rules to check and to rewrite Go code.

## Detect problematic defer statements with function calls

* [Playground Link](/playground#eyJtb2RlIjoiUGF0Y2giLCJsYW5nIjoiZ28iLCJxdWVyeSI6InsgXG4gICAgZGVmZXIgJEEuJEIodCwgZmFpbHBvaW50LiRNKCQkJCkpIFxufSIsInJld3JpdGUiOiIiLCJzdHJpY3RuZXNzIjoic21hcnQiLCJzZWxlY3RvciI6ImRlZmVyX3N0YXRlbWVudCIsImNvbmZpZyI6InJ1bGU6XG4iLCJzb3VyY2UiOiJmdW5jIFRlc3RJc3N1ZTE2Njk2KHQgKnRlc3RpbmcuVCkge1xuXHRhbGFybVJhdGlvIDo9IHZhcmRlZi5NZW1vcnlVc2FnZUFsYXJtUmF0aW8uTG9hZCgpXG5cdHZhcmRlZi5NZW1vcnlVc2FnZUFsYXJtUmF0aW8uU3RvcmUoMC4wKVxuXHRkZWZlciB2YXJkZWYuTWVtb3J5VXNhZ2VBbGFybVJhdGlvLlN0b3JlKGFsYXJtUmF0aW8pXG5cdHJlcXVpcmUuTm9FcnJvcih0LCBmYWlscG9pbnQuRW5hYmxlKFwiZ2l0aHViLmNvbS9waW5nY2FwL3RpZGIvcGtnL2V4ZWN1dG9yL3NvcnRleGVjL3Rlc3RTb3J0ZWRSb3dDb250YWluZXJTcGlsbFwiLCBcInJldHVybih0cnVlKVwiKSlcblx0ZGVmZXIgcmVxdWlyZS5Ob0Vycm9yKHQsIFxuXHQgICBmYWlscG9pbnQuRGlzYWJsZShcblx0XHRcImdpdGh1Yi5jb20vcGluZ2NhcC90aWRiL3BrZy9leGVjdXRvci9zb3J0ZXhlYy90ZXN0U29ydGVkUm93Q29udGFpbmVyU3BpbGxcIlxuXHQpKVxuXHRyZXF1aXJlLk5vRXJyb3IodCwgXG5cdFx0ZmFpbHBvaW50LkVuYWJsZShcImdpdGh1Yi5jb20vcGluZ2NhcC90aWRiL3BrZy9leGVjdXRvci9qb2luL3Rlc3RSb3dDb250YWluZXJTcGlsbFwiLCBcInJldHVybih0cnVlKVwiKSlcblx0ZGVmZXIgcmVxdWlyZS5Ob0Vycm9yKHQsIFxuXHRcdGZhaWxwb2ludC5EaXNhYmxlKFwiZ2l0aHViLmNvbS9waW5nY2FwL3RpZGIvcGtnL2V4ZWN1dG9yL2pvaW4vdGVzdFJvd0NvbnRhaW5lclNwaWxsXCIpKVxufSJ9)

### Description

This rule detects a common anti-pattern in Go testing code where `defer` statements contain function calls with parameters that are evaluated immediately instead of when the defer executes.

In Go, `defer` schedules a function call to be executed when the surrounding function returns. However, the **arguments to the deferred function are evaluated immediately** when the defer statement is encountered, not when the defer executes.

This is particularly problematic when using assertion libraries in tests. For example:

```go
defer require.NoError(t, failpoint.Disable("some/path"))
```

In this case, `failpoint.Disable("some/path")` is called immediately when the defer statement is reached, not when the function exits. This means the failpoint is disabled right after being enabled, making the test ineffective.

### Pattern

```shell
ast-grep \
  --lang go \
  --pattern '{ defer $A.$B(t, failpoint.$M($$$)) } \
  --selector defer_statement'
```

### Example

```go{6-9,11-12}
func TestIssue16696(t *testing.T) {
	alarmRatio := vardef.MemoryUsageAlarmRatio.Load()
	vardef.MemoryUsageAlarmRatio.Store(0.0)
	defer vardef.MemoryUsageAlarmRatio.Store(alarmRatio)
	require.NoError(t, failpoint.Enable("github.com/pingcap/tidb/pkg/executor/sortexec/testSortedRowContainerSpill", "return(true)"))
	defer require.NoError(t,
	   failpoint.Disable(
		"github.com/pingcap/tidb/pkg/executor/sortexec/testSortedRowContainerSpill"
	))
	require.NoError(t, failpoint.Enable("github.com/pingcap/tidb/pkg/executor/join/testRowContainerSpill", "return(true)"))
	defer require.NoError(t,
		failpoint.Disable("github.com/pingcap/tidb/pkg/executor/join/testRowContainerSpill"))
}
```

### Fix

The correct way to defer a function with parameters is to wrap it in an anonymous function:

```go
defer func() {
    require.NoError(t, failpoint.Disable("some/path"))
}()
```

### Contributed by

Inspired by [YangKeao's tweet](https://x.com/YangKeao/status/1671420857565212672) about this common pitfall in TiDB codebase.

## Find function declarations with names of certain pattern

* [Playground Link](/playground#eyJtb2RlIjoiQ29uZmlnIiwibGFuZyI6ImdvIiwicXVlcnkiOiJyJ15bQS1aYS16MC05Xy1dKyciLCJyZXdyaXRlIjoiIiwiY29uZmlnIjoiaWQ6IHRlc3QtZnVuY3Rpb25zXG5sYW5ndWFnZTogZ29cbnJ1bGU6XG4gIGtpbmQ6IGZ1bmN0aW9uX2RlY2xhcmF0aW9uXG4gIGhhczpcbiAgICBmaWVsZDogbmFtZVxuICAgIHJlZ2V4OiBUZXN0LipcbiIsInNvdXJjZSI6InBhY2thZ2UgYWJzXG5pbXBvcnQgXCJ0ZXN0aW5nXCJcbmZ1bmMgVGVzdEFicyh0ICp0ZXN0aW5nLlQpIHtcbiAgICBnb3QgOj0gQWJzKC0xKVxuICAgIGlmIGdvdCAhPSAxIHtcbiAgICAgICAgdC5FcnJvcmYoXCJBYnMoLTEpID0gJWQ7IHdhbnQgMVwiLCBnb3QpXG4gICAgfVxufVxuIn0=)

### Description

ast-grep can find function declarations by their names. But not all names can be matched by a meta variable pattern. For instance, you cannot use a meta variable pattern to find function declarations whose names start with a specific prefix, e.g. `TestAbs` with the prefix `Test`. Attempting `Test$_` will fail because it is not a valid syntax.

Instead, you can use a [YAML rule](/reference/rule) to use the [`regex`](/guide/rule-config/atomic-rule#regex) atomic rule.

### YAML

```yaml
id: test-functions
language: go
rule:
  kind: function_declaration
  has:
    field: name
    regex: Test.*
```

### Example

```go{3-8}
package abs
import "testing"
func TestAbs(t *testing.T) {
    got := Abs(-1)
    if got != 1 {
        t.Errorf("Abs(-1) = %d; want 1", got)
    }
}
```

### Contributed by

[kevinkjt2000](https://twitter.com/kevinkjt2000) on [Discord](https://discord.com/invite/4YZjf6htSQ).

## Match Function Call in Golang

* [Playground Link](/playground#eyJtb2RlIjoiQ29uZmlnIiwibGFuZyI6ImdvIiwicXVlcnkiOiJhd2FpdCAkQSIsInJld3JpdGUiOiJ0cnkge1xuICAgIGF3YWl0ICRBXG59IGNhdGNoKGUpIHtcbiAgICAvLyB0b2RvXG59IiwiY29uZmlnIjoicnVsZTpcbiAgcGF0dGVybjpcbiAgICBjb250ZXh0OiAnZnVuYyB0KCkgeyBmbXQuUHJpbnRsbigkJCRBKSB9J1xuICAgIHNlbGVjdG9yOiBjYWxsX2V4cHJlc3Npb25cbiIsInNvdXJjZSI6ImZ1bmMgbWFpbigpIHtcbiAgICBmbXQuUHJpbnRsbihcIk9LXCIpXG59In0=)

### Description

One of the common questions of ast-grep is to match function calls in Golang.

A plain pattern like `fmt.Println($A)` will not work. This is because Golang syntax also allows type conversions, e.g. `int(3.14)`, that look like function calls. Tree-sitter, ast-grep's parser, will prefer parsing `func_call(arg)` as a type conversion instead of a call expression.

To avoid this ambiguity, ast-grep lets us write a [contextual pattern](/guide/rule-config/atomic-rule#pattern), which is a pattern inside a larger code snippet.
We can use `context` to write a pattern like this: `func t() { fmt.Println($A) }`. Then, we can use the selector `call_expression` to match only function calls.

Please also read the [deep dive](/advanced/pattern-parse) on [ambiguous pattern](/advanced/pattern-parse#ambiguous-pattern-code).

### YAML

```yaml
id: match-function-call
language: go
rule:
  pattern:
    context: 'func t() { fmt.Println($A) }'
    selector: call_expression
```

### Example

```go{2}
func main() {
    fmt.Println("OK")
}
```

### Contributed by

Inspired by [QuantumGhost](https://github.com/QuantumGhost) from [ast-grep/ast-grep#646](https://github.com/ast-grep/ast-grep/issues/646)

## Match package import in Golang

* [Playground Link](/playground#eyJtb2RlIjoiQ29uZmlnIiwibGFuZyI6ImdvIiwicXVlcnkiOiIiLCJyZXdyaXRlIjoiIiwic3RyaWN0bmVzcyI6InNtYXJ0Iiwic2VsZWN0b3IiOiIiLCJjb25maWciOiJpZDogbWF0Y2gtcGFja2FnZS1pbXBvcnRcbmxhbmd1YWdlOiBnb1xucnVsZTpcbiAga2luZDogaW1wb3J0X3NwZWNcbiAgaGFzOlxuICAgIHJlZ2V4OiBnaXRodWIuY29tL2dvbGFuZy1qd3Qvand0Iiwic291cmNlIjoicGFja2FnZSBtYWluXG5cbmltcG9ydCAoXG5cdFwiZm10XCJcblx0XCJnaXRodWIuY29tL2dvbGFuZy1qd3Qvand0XCIgIC8vIFRoaXMgbWF0Y2hlcyB0aGUgQVNUIHJ1bGVcbilcblxuZnVuYyBtYWluKCkge1xuXHQvLyBDcmVhdGUgYSBuZXcgdG9rZW5cblx0dG9rZW4gOj0gand0Lk5ldyhqd3QuU2lnbmluZ01ldGhvZEhTMjU2KVxuXHRcblx0Ly8gQWRkIHNvbWUgY2xhaW1zXG5cdHRva2VuLkNsYWltcyA9IGp3dC5NYXBDbGFpbXN7XG5cdFx0XCJ1c2VyXCI6IFwiYWxpY2VcIixcblx0XHRcInJvbGVcIjogXCJhZG1pblwiLFxuXHR9XG5cdFxuXHQvLyBTaWduIHRoZSB0b2tlblxuXHR0b2tlblN0cmluZywgZXJyIDo9IHRva2VuLlNpZ25lZFN0cmluZyhbXWJ5dGUoXCJteS1zZWNyZXRcIikpXG5cdGlmIGVyciAhPSBuaWwge1xuXHRcdGZtdC5QcmludGYoXCJFcnJvciBzaWduaW5nIHRva2VuOiAldlxcblwiLCBlcnIpXG5cdFx0cmV0dXJuXG5cdH1cblx0XG5cdGZtdC5QcmludGYoXCJHZW5lcmF0ZWQgdG9rZW46ICVzXFxuXCIsIHRva2VuU3RyaW5nKVxufSJ9)

### Description

A generic rule template for detecting imports of specific packages in Go source code. This rule can be customized to match any package by modifying the regex pattern, making it useful for security auditing, dependency management, and compliance checking.

This rule identifies Go import statements based on the configured regex pattern, including:

Direct imports: `import "package/name"`\
Versioned imports: `import "package/name/v4"`\
Subpackage imports: `import "package/name/subpkg"`\
Grouped imports within `import () blocks`

### YAML

```yaml
id: match-package-import
language: go
rule:
  kind: import_spec
  has:
    regex: PACKAGE_PATTERN_HERE
```

### Example

JWT Library Detection

```go{5}
package main

import (
	"fmt"
	"github.com/golang-jwt/jwt" // This matches the AST rule
)

func main() {
	token := jwt.New(jwt.SigningMethodHS256) // Create a new token
	// Add some claims
	token.Claims = jwt.MapClaims{"user": "alice", "role": "admin"}
	tokenString, err := token.SignedString([]byte("my-secret")) // Sign the token
	if err != nil {
		fmt.Printf("Error signing token: %v\n", err)
		return
	}
	fmt.Printf("Generated token: %s\n", tokenString)
}
```

### Contributed by

[Sudesh Gutta](https://github.com/sudeshgutta)

## Detect problematic JSON tags with dash prefix

* [Playground Link](/playground#eyJtb2RlIjoiQ29uZmlnIiwibGFuZyI6ImdvIiwicXVlcnkiOiJgJFRBR2AiLCJyZXdyaXRlIjoiIiwic3RyaWN0bmVzcyI6InNtYXJ0Iiwic2VsZWN0b3IiOiIiLCJjb25maWciOiJpZDogdW5tYXJzaGFsLXRhZy1pcy1kYXNoXG5zZXZlcml0eTogZXJyb3Jcbm1lc3NhZ2U6IFN0cnVjdCBmaWVsZCBjYW4gYmUgZGVjb2RlZCB3aXRoIHRoZSBgLWAga2V5IGJlY2F1c2UgdGhlIEpTT04gdGFnXG4gIHN0YXJ0cyB3aXRoIGEgYC1gIGJ1dCBpcyBmb2xsb3dlZCBieSBhIGNvbW1hLlxucnVsZTpcbiAgcGF0dGVybjogJ2AkVEFHYCdcbiAgaW5zaWRlOlxuICAgIGtpbmQ6IGZpZWxkX2RlY2xhcmF0aW9uXG5jb25zdHJhaW50czpcbiAgVEFHOiBcbiAgICByZWdleDoganNvbjpcIi0sLipcIiIsInNvdXJjZSI6InBhY2thZ2UgbWFpblxuXG50eXBlIFRlc3RTdHJ1Y3QxIHN0cnVjdCB7XG5cdC8vIG9rOiB1bm1hcnNoYWwtdGFnLWlzLWRhc2hcblx0QSBzdHJpbmcgYGpzb246XCJpZFwiYFxufVxuXG50eXBlIFRlc3RTdHJ1Y3QyIHN0cnVjdCB7XG5cdC8vIHJ1bGVpZDogdW5tYXJzaGFsLXRhZy1pcy1kYXNoXG5cdEIgc3RyaW5nIGBqc29uOlwiLSxvbWl0ZW1wdHlcImBcbn1cblxudHlwZSBUZXN0U3RydWN0MyBzdHJ1Y3Qge1xuXHQvLyBydWxlaWQ6IHVubWFyc2hhbC10YWctaXMtZGFzaFxuXHRDIHN0cmluZyBganNvbjpcIi0sMTIzXCJgXG59XG5cbnR5cGUgVGVzdFN0cnVjdDQgc3RydWN0IHtcblx0Ly8gcnVsZWlkOiB1bm1hcnNoYWwtdGFnLWlzLWRhc2hcblx0RCBzdHJpbmcgYGpzb246XCItLFwiYFxufSJ9)

### Description

This rule detects a security vulnerability in Go's JSON unmarshaling. When a struct field has a JSON tag that starts with `-,`, it can be unexpectedly unmarshaled with the `-` key.

According to the [Go documentation](https://pkg.go.dev/encoding/json#Marshal), if the field tag is `-`, the field should be omitted. However, a field with name `-` can still be unmarshaled using the tag `-,`.

This creates a security issue where developers think they are preventing a field from being unmarshaled (like `IsAdmin` in authentication), but attackers can still set that field by providing the `-` key in JSON input.

```go
type User struct {
    Username string `json:"username,omitempty"`
    Password string `json:"password,omitempty"`
    IsAdmin  bool   `json:"-,omitempty"`  // Intended to prevent marshaling
}

// This still works and sets IsAdmin to true!
json.Unmarshal([]byte(`{"-": true}`), &user)
// Result: main.User{Username:"", Password:"", IsAdmin:true}
```

### YAML

```yaml
id: unmarshal-tag-is-dash
severity: error
message: Struct field can be decoded with the `-` key because the JSON tag
  starts with a `-` but is followed by a comma.
rule:
  pattern: '`$TAG`'
  inside:
    kind: field_declaration
constraints:
  TAG:
    regex: json:"-,.*"
```

### Example

```go{8,12,16}
package main

type TestStruct1 struct {
	A string `json:"id"` // ok
}

type TestStruct2 struct {
	B string `json:"-,omitempty"` // wrong
}

type TestStruct3 struct {
	C string `json:"-,123"` // wrong
}

type TestStruct4 struct {
	D string `json:"-,"` // wrong
}
```

### Fix

To properly omit a field from JSON marshaling/unmarshaling, use just `-` without a comma:

```go
type User struct {
    Username string `json:"username,omitempty"`
    Password string `json:"password,omitempty"`
    IsAdmin  bool   `json:"-"`  // Correctly prevents marshaling/unmarshaling
}
```

### Contributed by

Inspired by [Trail of Bits blog post](https://blog.trailofbits.com/2025/06/17/unexpected-security-footguns-in-gos-parsers/) and their [public Semgrep rule](https://semgrep.dev/playground/r/trailofbits.go.unmarshal-tag-is-dash).

## Prefer `any` over `interface{}`&#x20;

* [Playground Link](/playground#eyJtb2RlIjoiQ29uZmlnIiwibGFuZyI6ImdvIiwicXVlcnkiOiIiLCJyZXdyaXRlIjoiIiwic3RyaWN0bmVzcyI6InNtYXJ0Iiwic2VsZWN0b3IiOiIiLCJjb25maWciOiJpZDogdXNlLWFueVxubGFuZ3VhZ2U6IEdvXG5ydWxlOlxuICBwYXR0ZXJuOiBpbnRlcmZhY2V7fVxuZml4OiBhbnkiLCJzb3VyY2UiOiJmdW5jIERlY29kZSh2IGludGVyZmFjZXt9KSBlcnJvciB7IHJldHVybiBuaWwgfSJ9)

### Description

Go 1.18 introduced `any` as an alias for `interface{}`. The shorter name makes unconstrained values and type parameters easier to recognize.

Use this rule only when the project targets Go 1.18 or newer, and review code that declares its own identifier named `any`.

### YAML

```yaml
id: use-any
language: Go
rule:
  pattern: interface{}
fix: any
```

### Example

```go {1}
func Decode(v interface{}) error { return nil }
```

### Diff

```go
func Decode(v interface{}) error { return nil } // [!code --]
func Decode(v any) error { return nil } // [!code ++]
```

### Credits

Inspired by [JetBrains' Go Modern Guidelines](https://github.com/JetBrains/go-modern-guidelines).

## Replace delete-all loops with `clear`&#x20;

* [Playground Link](/playground#eyJtb2RlIjoiQ29uZmlnIiwibGFuZyI6ImdvIiwicXVlcnkiOiIiLCJyZXdyaXRlIjoiIiwic3RyaWN0bmVzcyI6InNtYXJ0Iiwic2VsZWN0b3IiOiIiLCJjb25maWciOiJpZDogdXNlLWNsZWFyXG5sYW5ndWFnZTogR29cbnJ1bGU6XG4gIHBhdHRlcm46XG4gICAgY29udGV4dDogfC1cbiAgICAgIGZvciAkS0VZIDo9IHJhbmdlICRNQVAge1xuICAgICAgICBkZWxldGUoJE1BUCwgJEtFWSlcbiAgICAgIH1cbiAgICBzdHJpY3RuZXNzOiBjc3RcbmZpeDogY2xlYXIoJE1BUCkiLCJzb3VyY2UiOiJmdW5jIHJlc2V0KGVudHJpZXMgbWFwW3N0cmluZ11pbnQpIHtcbiAgZm9yIGtleSA6PSByYW5nZSBlbnRyaWVzIHtcbiAgICBkZWxldGUoZW50cmllcywga2V5KVxuICB9XG59In0=)

### Description

The `clear` built-in expresses removing every entry from a map without a handwritten loop. Concrete-syntax strictness ensures the fix is offered only when the loop body is exactly the matching `delete` call, without comments that the rewrite could discard.

Use this rule only when the project targets Go 1.21 or newer.

### YAML

```yaml
id: use-clear
language: Go
rule:
  pattern:
    context: |-
      for $KEY := range $MAP {
        delete($MAP, $KEY)
      }
    strictness: cst
fix: clear($MAP)
```

### Example

```go {2-4}
func reset(entries map[string]int) {
  for key := range entries {
    delete(entries, key)
  }
}
```

### Diff

```go
func reset(entries map[string]int) {
  for key := range entries { // [!code --]
    delete(entries, key) // [!code --]
  } // [!code --]
  clear(entries) // [!code ++]
}
```

### Credits

Inspired by [JetBrains' Go Modern Guidelines](https://github.com/JetBrains/go-modern-guidelines).

## Append formatted bytes with `fmt.Appendf`&#x20;

* [Playground Link](/playground#eyJtb2RlIjoiQ29uZmlnIiwibGFuZyI6ImdvIiwicXVlcnkiOiIiLCJyZXdyaXRlIjoiIiwiY29uZmlnIjoiaWQ6IHVzZS1mbXQtYXBwZW5kZlxubGFuZ3VhZ2U6IEdvXG5zZXZlcml0eTogaGludFxubWVzc2FnZTogQXBwZW5kIGZvcm1hdHRlZCBieXRlcyBkaXJlY3RseSB3aXRoIGZtdC5BcHBlbmRmLlxucnVsZTpcbiAgcGF0dGVybjpcbiAgICBjb250ZXh0OiBmdW5jIGYoKSB7ICRCVUZGRVIgPSBhcHBlbmQoJEJVRkZFUiwgW11ieXRlKGZtdC5TcHJpbnRmKCQkJEFSR1MpKS4uLikgfVxuICAgIHNlbGVjdG9yOiBhc3NpZ25tZW50X3N0YXRlbWVudFxuY29uc3RyYWludHM6XG4gIEJVRkZFUjpcbiAgICBraW5kOiBpZGVudGlmaWVyXG5maXg6ICRCVUZGRVIgPSBmbXQuQXBwZW5kZigkQlVGRkVSLCAkJCRBUkdTKSIsInNvdXJjZSI6ImltcG9ydCBcImZtdFwiXG5cbmZ1bmMgYXBwZW5kQ291bnQoYnVmIFtdYnl0ZSwgY291bnQgaW50KSBbXWJ5dGUge1xuXHRidWYgPSBhcHBlbmQoYnVmLCBbXWJ5dGUoZm10LlNwcmludGYoXCJjb3VudD0lZFwiLCBjb3VudCkpLi4uKVxuXHRyZXR1cm4gYnVmXG59In0=)

### Description

Since Go 1.19, `fmt.Appendf` can format directly into a byte slice. It avoids creating an intermediate `string` with `fmt.Sprintf` and then converting that string to `[]byte`. This rule matches only the exact nested append shape and keeps the buffer to a plain identifier.

It assumes `fmt` names the standard-library package and does not add the import.

### YAML

```yaml
id: use-fmt-appendf
language: Go
severity: hint
message: Append formatted bytes directly with fmt.Appendf.
rule:
  pattern:
    context: func f() { $BUFFER = append($BUFFER, []byte(fmt.Sprintf($$$ARGS))...) }
    selector: assignment_statement
constraints:
  BUFFER:
    kind: identifier
fix: $BUFFER = fmt.Appendf($BUFFER, $$$ARGS)
```

### Example

```go {4}
import "fmt"

func appendCount(buf []byte, count int) []byte {
	buf = append(buf, []byte(fmt.Sprintf("count=%d", count))...)
	return buf
}
```

### Diff

```go
import "fmt"

func appendCount(buf []byte, count int) []byte {
	buf = append(buf, []byte(fmt.Sprintf("count=%d", count))...) // [!code --]
	buf = fmt.Appendf(buf, "count=%d", count) // [!code ++]
	return buf
}
```

### Credits

Based on [JetBrains' Go Modern Guidelines](https://github.com/JetBrains/go-modern-guidelines).

## Remove redundant range-variable copies&#x20;

* [Playground Link](/playground#eyJtb2RlIjoiQ29uZmlnIiwibGFuZyI6ImdvIiwicXVlcnkiOiIiLCJyZXdyaXRlIjoiIiwic3RyaWN0bmVzcyI6InNtYXJ0Iiwic2VsZWN0b3IiOiIiLCJjb25maWciOiJpZDogbG9vcHZhci1jYXB0dXJlXG5sYW5ndWFnZTogR29cbnJ1bGU6XG4gIGFsbDpcbiAgICAtIHBhdHRlcm46XG4gICAgICAgIGNvbnRleHQ6IGZ1bmMgZigpIHsgJFZBUiA6PSAkVkFSIH1cbiAgICAgICAgc2VsZWN0b3I6IHNob3J0X3Zhcl9kZWNsYXJhdGlvblxuICAgIC0gaW5zaWRlOlxuICAgICAgICBraW5kOiBmb3Jfc3RhdGVtZW50XG4gICAgICAgIGhhczpcbiAgICAgICAgICBhbnk6XG4gICAgICAgICAgICAtIHBhdHRlcm46XG4gICAgICAgICAgICAgICAgY29udGV4dDogZm9yICRWQVIgOj0gcmFuZ2UgJFJBTkdFIHt9XG4gICAgICAgICAgICAgICAgc2VsZWN0b3I6IHJhbmdlX2NsYXVzZVxuICAgICAgICAgICAgICAgIHN0cmljdG5lc3M6IGNzdFxuICAgICAgICAgICAgLSBwYXR0ZXJuOlxuICAgICAgICAgICAgICAgIGNvbnRleHQ6IGZvciAkVkFSLCAkXyA6PSByYW5nZSAkUkFOR0Uge31cbiAgICAgICAgICAgICAgICBzZWxlY3RvcjogcmFuZ2VfY2xhdXNlXG4gICAgICAgICAgICAgICAgc3RyaWN0bmVzczogY3N0XG4gICAgICAgICAgICAtIHBhdHRlcm46XG4gICAgICAgICAgICAgICAgY29udGV4dDogZm9yICRfLCAkVkFSIDo9IHJhbmdlICRSQU5HRSB7fVxuICAgICAgICAgICAgICAgIHNlbGVjdG9yOiByYW5nZV9jbGF1c2VcbiAgICAgICAgICAgICAgICBzdHJpY3RuZXNzOiBjc3RcbiAgICAgICAgc3RvcEJ5OiBlbmRcbmZpeDogXCJcIiIsInNvdXJjZSI6ImZ1bmMgcHJvY2Vzc0FsbChpdGVtcyBbXUl0ZW0pIHtcblx0Zm9yIF8sIGl0ZW0gOj0gcmFuZ2UgaXRlbXMge1xuXHRcdGl0ZW0gOj0gaXRlbVxuXHRcdGdvIHByb2Nlc3MoaXRlbSlcblx0fVxufSJ9)

### Description

Since Go 1.22, variables declared by a `range` clause are recreated for each iteration. A direct `item := item` copy is therefore unnecessary, even when a closure captures `item` or code takes its address.

This rule deliberately matches only variables declared with `:=` in an enclosing range loop. Use it only when the module targets Go 1.22 or newer.

### YAML

```yaml
id: loopvar-capture
language: Go
rule:
  all:
    - pattern:
        context: func f() { $VAR := $VAR }
        selector: short_var_declaration
    - inside:
        kind: for_statement
        has:
          any:
            - pattern:
                context: for $VAR := range $RANGE {}
                selector: range_clause
                strictness: cst
            - pattern:
                context: for $VAR, $_ := range $RANGE {}
                selector: range_clause
                strictness: cst
            - pattern:
                context: for $_, $VAR := range $RANGE {}
                selector: range_clause
                strictness: cst
        stopBy: end
fix: ""
```

### Example

```go{3}
func processAll(items []Item) {
	for _, item := range items {
		item := item
		go process(item)
	}
}
```

### Diff

```go
func processAll(items []Item) {
	for _, item := range items {
		item := item // [!code --]
		go process(item)
	}
}
```

### Credits

Based on [JetBrains' Go Modern Guidelines](https://github.com/JetBrains/go-modern-guidelines).

## Find map copy loops that may use `maps.Copy`

* [Playground Link](/playground#eyJtb2RlIjoiQ29uZmlnIiwibGFuZyI6ImdvIiwicXVlcnkiOiIiLCJyZXdyaXRlIjoiIiwiY29uZmlnIjoiaWQ6IHVzZS1tYXBzLWNvcHlcbmxhbmd1YWdlOiBHb1xuc2V2ZXJpdHk6IGhpbnRcbm1lc3NhZ2U6IENvbnNpZGVyIG1hcHMuQ29weSBhZnRlciB2ZXJpZnlpbmcgY29tcGF0aWJsZSBtYXAgdHlwZXMuXG5ydWxlOlxuICBwYXR0ZXJuOlxuICAgIGNvbnRleHQ6IHxcbiAgICAgIGZvciAkS0VZLCAkVkFMVUUgOj0gcmFuZ2UgJFNPVVJDRSB7XG4gICAgICAgICRERVNUSU5BVElPTlskS0VZXSA9ICRWQUxVRVxuICAgICAgfVxuICAgIHNlbGVjdG9yOiBmb3Jfc3RhdGVtZW50XG4gICAgc3RyaWN0bmVzczogY3N0XG5jb25zdHJhaW50czpcbiAgREVTVElOQVRJT046XG4gICAga2luZDogaWRlbnRpZmllciIsInNvdXJjZSI6ImZ1bmMgbWVyZ2UoZHN0LCBzcmMgbWFwW3N0cmluZ11pbnQpIHtcbiAgZm9yIGtleSwgdmFsdWUgOj0gcmFuZ2Ugc3JjIHtcbiAgICBkc3Rba2V5XSA9IHZhbHVlXG4gIH1cbn0ifQ==)

### Description

Since Go 1.21, `maps.Copy(dst, src)` clearly expresses a shallow copy that overwrites matching destination keys. This rule finds loops whose body is exactly `dst[k] = v` and keeps the destination to a plain identifier.

No automatic fix is offered because ast-grep does not resolve Go types. Assignment permits cases such as copying `map[string]string` into `map[any]any`, while `maps.Copy` requires compatible key and value types. Verify the types before converting the loop, and add `import "maps"` when needed.

### YAML

```yaml
id: use-maps-copy
language: Go
severity: hint
message: Consider maps.Copy after verifying compatible map types.
rule:
  pattern:
    context: |
      for $KEY, $VALUE := range $SOURCE {
        $DESTINATION[$KEY] = $VALUE
      }
    selector: for_statement
    strictness: cst
constraints:
  DESTINATION:
    kind: identifier
```

### Example

```go {2-4}
func merge(dst, src map[string]int) {
  for key, value := range src {
    dst[key] = value
  }
}
```

### Credits

Based on [JetBrains' Go Modern Guidelines](https://github.com/JetBrains/go-modern-guidelines).

## Find loops that can range over an integer

* [Playground Link](/playground#eyJtb2RlIjoiQ29uZmlnIiwibGFuZyI6ImdvIiwicXVlcnkiOiIiLCJyZXdyaXRlIjoiIiwic3RyaWN0bmVzcyI6InNtYXJ0Iiwic2VsZWN0b3IiOiIiLCJjb25maWciOiJpZDogdXNlLXJhbmdlLW92ZXItaW50XG5sYW5ndWFnZTogR29cbnNldmVyaXR5OiBoaW50XG5tZXNzYWdlOiBDb25zaWRlciByYW5naW5nIG92ZXIgdGhlIGludGVnZXIgYWZ0ZXIgdmVyaWZ5aW5nIHRoZSBib3VuZCBhbmQgY291bnRlciBzdGF5IHN0YWJsZS5cbnJ1bGU6XG4gIHBhdHRlcm46XG4gICAgY29udGV4dDogfC1cbiAgICAgIGZvciAkSU5ERVggOj0gMDsgJElOREVYIDwgJEJPVU5EOyAkSU5ERVgrKyB7XG4gICAgICAgICQkJEJPRFlcbiAgICAgIH1cbiAgICBzdHJpY3RuZXNzOiBhc3RcbmNvbnN0cmFpbnRzOlxuICBCT1VORDpcbiAgICBhbnk6XG4gICAgICAtIGtpbmQ6IGludF9saXRlcmFsXG4gICAgICAtIGtpbmQ6IGlkZW50aWZpZXJcbiAgICAgIC0gcGF0dGVybjogbGVuKCRDT0xMRUNUSU9OKSIsInNvdXJjZSI6ImZ1bmMgdmlzaXQoaXRlbXMgW11zdHJpbmcpIHtcbiAgZm9yIGkgOj0gMDsgaSA8IGxlbihpdGVtcyk7IGkrKyB7XG4gICAgcHJvY2VzcyhpdGVtc1tpXSlcbiAgfVxufSJ9)

### Description

Go 1.22 can range directly over an integer, producing values from zero through `n-1`. This rule finds the equivalent zero-based loop with a unit increment and an identifier, integer literal, or `len` bound.

No automatic fix is offered because the traditional loop reevaluates its bound on every iteration, while a range expression evaluates it once. The loop body can also modify the counter. Use this suggestion only when the project targets Go 1.22 or newer and both the bound and counter remain stable.

### YAML

```yaml
id: use-range-over-int
language: Go
severity: hint
message: Consider ranging over the integer after verifying the bound and counter stay stable.
rule:
  pattern:
    context: |-
      for $INDEX := 0; $INDEX < $BOUND; $INDEX++ {
        $$$BODY
      }
    strictness: ast
constraints:
  BOUND:
    any:
      - kind: int_literal
      - kind: identifier
      - pattern: len($COLLECTION)
```

### Example

```go {2-4}
func visit(items []string) {
  for i := 0; i < len(items); i++ {
    process(items[i])
  }
}
```

### Credits

Inspired by [JetBrains' Go Modern Guidelines](https://github.com/JetBrains/go-modern-guidelines).

## Prefer `reflect.TypeFor`&#x20;

* [Playground Link](/playground#eyJtb2RlIjoiQ29uZmlnIiwibGFuZyI6ImdvIiwicXVlcnkiOiIiLCJyZXdyaXRlIjoiIiwic3RyaWN0bmVzcyI6InNtYXJ0Iiwic2VsZWN0b3IiOiIiLCJjb25maWciOiJpZDogcmVmbGVjdC10eXBlLWZvclxubGFuZ3VhZ2U6IEdvXG5ydWxlOlxuICBwYXR0ZXJuOiByZWZsZWN0LlR5cGVPZigoKiRUWVBFKShuaWwpKS5FbGVtKClcbmZpeDogcmVmbGVjdC5UeXBlRm9yWyRUWVBFXSgpIiwic291cmNlIjoiaW1wb3J0IFwicmVmbGVjdFwiXG5cbmZ1bmMgdHlwZU9mW1QgYW55XSgpIHJlZmxlY3QuVHlwZSB7XG5cdHJldHVybiByZWZsZWN0LlR5cGVPZigoKlQpKG5pbCkpLkVsZW0oKVxufSJ9)

### Description

Go 1.22 added `reflect.TypeFor[T]()`, a direct way to obtain the `reflect.Type` for a type argument. It replaces the less readable nil-pointer expression `reflect.TypeOf((*T)(nil)).Elem()`.

This is a syntactic rule: it assumes `reflect` names the standard-library package. Use it only when the module targets Go 1.22 or newer.

### YAML

```yaml
id: reflect-type-for
language: Go
rule:
  pattern: reflect.TypeOf((*$TYPE)(nil)).Elem()
fix: reflect.TypeFor[$TYPE]()
```

### Example

```go{4}
import "reflect"

func typeOf[T any]() reflect.Type {
	return reflect.TypeOf((*T)(nil)).Elem()
}
```

### Diff

```go
import "reflect"

func typeOf[T any]() reflect.Type {
	return reflect.TypeOf((*T)(nil)).Elem() // [!code --]
	return reflect.TypeFor[T]() // [!code ++]
}
```

### Credits

Based on [JetBrains' Go Modern Guidelines](https://github.com/JetBrains/go-modern-guidelines).

## Prefer `slices.Clip`&#x20;

* [Playground Link](/playground#eyJtb2RlIjoiQ29uZmlnIiwibGFuZyI6ImdvIiwicXVlcnkiOiIiLCJyZXdyaXRlIjoiIiwic3RyaWN0bmVzcyI6InNtYXJ0Iiwic2VsZWN0b3IiOiIiLCJjb25maWciOiJpZDogc2xpY2VzLWNsaXBcbmxhbmd1YWdlOiBHb1xucnVsZTpcbiAgcGF0dGVybjpcbiAgICBjb250ZXh0OiBmdW5jIGYoKSB7ICRTTElDRSA9ICRTTElDRVs6bGVuKCRTTElDRSk6bGVuKCRTTElDRSldIH1cbiAgICBzZWxlY3RvcjogYXNzaWdubWVudF9zdGF0ZW1lbnRcbmNvbnN0cmFpbnRzOlxuICBTTElDRTpcbiAgICBraW5kOiBpZGVudGlmaWVyXG5maXg6ICRTTElDRSA9IHNsaWNlcy5DbGlwKCRTTElDRSkiLCJzb3VyY2UiOiJpbXBvcnQgXCJzbGljZXNcIlxuXG5mdW5jIHJlbGVhc2VDYXBhY2l0eShpdGVtcyBbXXN0cmluZykge1xuXHRpdGVtcyA9IGl0ZW1zWzpsZW4oaXRlbXMpOmxlbihpdGVtcyldXG5cdHVzZShpdGVtcylcbn0ifQ==)

### Description

`slices.Clip` limits a slice's capacity to its length. It is the readable standard-library equivalent of the full slice expression `s[:len(s):len(s)]`.

This helper requires Go 1.21 or newer. The fix assumes the standard-library `slices` package is available under its usual name; add the import if needed.

### YAML

```yaml
id: slices-clip
language: Go
rule:
  pattern:
    context: func f() { $SLICE = $SLICE[:len($SLICE):len($SLICE)] }
    selector: assignment_statement
constraints:
  SLICE:
    kind: identifier
fix: $SLICE = slices.Clip($SLICE)
```

### Example

```go{4}
import "slices"

func releaseCapacity(items []string) {
	items = items[:len(items):len(items)]
	use(items)
}
```

### Diff

```go
import "slices"

func releaseCapacity(items []string) {
	items = items[:len(items):len(items)] // [!code --]
	items = slices.Clip(items) // [!code ++]
	use(items)
}
```

### Credits

Based on [JetBrains' Go Modern Guidelines](https://github.com/JetBrains/go-modern-guidelines).

## Prefer `slices.Reverse`&#x20;

* [Playground Link](/playground#eyJtb2RlIjoiQ29uZmlnIiwibGFuZyI6ImdvIiwicXVlcnkiOiIiLCJyZXdyaXRlIjoiIiwic3RyaWN0bmVzcyI6InNtYXJ0Iiwic2VsZWN0b3IiOiIiLCJjb25maWciOiJpZDogc2xpY2VzLXJldmVyc2Vcbmxhbmd1YWdlOiBHb1xucnVsZTpcbiAgcGF0dGVybjpcbiAgICBjb250ZXh0OiB8XG4gICAgICBmb3IgJEksICRKIDo9IDAsIGxlbigkU0xJQ0UpLTE7ICRJIDwgJEo7ICRJLCAkSiA9ICRJKzEsICRKLTEge1xuICAgICAgICAkU0xJQ0VbJEldLCAkU0xJQ0VbJEpdID0gJFNMSUNFWyRKXSwgJFNMSUNFWyRJXVxuICAgICAgfVxuICAgIHNlbGVjdG9yOiBmb3Jfc3RhdGVtZW50XG4gICAgc3RyaWN0bmVzczogY3N0XG5jb25zdHJhaW50czpcbiAgSTpcbiAgICBraW5kOiBpZGVudGlmaWVyXG4gIEo6XG4gICAga2luZDogaWRlbnRpZmllclxuICBTTElDRTpcbiAgICBraW5kOiBpZGVudGlmaWVyXG5maXg6IHNsaWNlcy5SZXZlcnNlKCRTTElDRSkiLCJzb3VyY2UiOiJpbXBvcnQgXCJzbGljZXNcIlxuXG5mdW5jIHJldmVyc2UoaXRlbXMgW11zdHJpbmcpIHtcblx0Zm9yIGksIGogOj0gMCwgbGVuKGl0ZW1zKS0xOyBpIDwgajsgaSwgaiA9IGkrMSwgai0xIHtcblx0XHRpdGVtc1tpXSwgaXRlbXNbal0gPSBpdGVtc1tqXSwgaXRlbXNbaV1cblx0fVxufSJ9)

### Description

`slices.Reverse` clearly expresses an in-place reversal and avoids hand-written index arithmetic. The rule uses CST strictness and identifier constraints so it fixes only the exact two-index swap loop shown below.

This helper requires Go 1.21 or newer. The fix assumes the standard-library `slices` package is available under its usual name; add the import if needed.

### YAML

```yaml
id: slices-reverse
language: Go
rule:
  pattern:
    context: |
      for $I, $J := 0, len($SLICE)-1; $I < $J; $I, $J = $I+1, $J-1 {
        $SLICE[$I], $SLICE[$J] = $SLICE[$J], $SLICE[$I]
      }
    selector: for_statement
    strictness: cst
constraints:
  I:
    kind: identifier
  J:
    kind: identifier
  SLICE:
    kind: identifier
fix: slices.Reverse($SLICE)
```

### Example

```go{4-6}
import "slices"

func reverse(items []string) {
	for i, j := 0, len(items)-1; i < j; i, j = i+1, j-1 {
		items[i], items[j] = items[j], items[i]
	}
}
```

### Diff

```go
import "slices"

func reverse(items []string) {
	for i, j := 0, len(items)-1; i < j; i, j = i+1, j-1 { // [!code --]
		items[i], items[j] = items[j], items[i] // [!code --]
	} // [!code --]
	slices.Reverse(items) // [!code ++]
}
```

### Credits

Based on [JetBrains' Go Modern Guidelines](https://github.com/JetBrains/go-modern-guidelines).

## Combine checks and trims with `CutPrefix` or `CutSuffix`&#x20;

* [Playground Link](/playground#eyJtb2RlIjoiQ29uZmlnIiwibGFuZyI6ImdvIiwicXVlcnkiOiIiLCJyZXdyaXRlIjoiIiwiY29uZmlnIjoiaWQ6IHVzZS1zdHJpbmdzLWN1dC1wcmVmaXgtc3VmZml4XG5sYW5ndWFnZTogR29cbnNldmVyaXR5OiBoaW50XG5tZXNzYWdlOiBDb21iaW5lIGFuIGFmZml4IGNoZWNrIGFuZCB0cmltIHdpdGggc3RyaW5ncy5DdXRQcmVmaXggb3Igc3RyaW5ncy5DdXRTdWZmaXguXG5ydWxlOlxuICBhbGw6XG4gICAgLSBwYXR0ZXJuOlxuICAgICAgICBjb250ZXh0OiB8XG4gICAgICAgICAgZnVuYyBmKCkge1xuICAgICAgICAgICAgaWYgJF9DSEVDSygkJCRDSEVDS19BUkdTKSB7XG4gICAgICAgICAgICAgICRSRVNUIDo9ICRUUklNX0NBTExcbiAgICAgICAgICAgICAgJCQkQk9EWVxuICAgICAgICAgICAgfVxuICAgICAgICAgIH1cbiAgICAgICAgc2VsZWN0b3I6IGlmX3N0YXRlbWVudFxuICAgIC0gYW55OlxuICAgICAgICAtIHBhdHRlcm46XG4gICAgICAgICAgICBjb250ZXh0OiB8XG4gICAgICAgICAgICAgIGZ1bmMgZigpIHtcbiAgICAgICAgICAgICAgICBpZiBzdHJpbmdzLkhhc1ByZWZpeCgkVkFMVUUsICRBRkZJWCkge1xuICAgICAgICAgICAgICAgICAgJFJFU1QgOj0gc3RyaW5ncy5UcmltUHJlZml4KCRWQUxVRSwgJEFGRklYKVxuICAgICAgICAgICAgICAgICAgJCQkQk9EWVxuICAgICAgICAgICAgICAgIH1cbiAgICAgICAgICAgICAgfVxuICAgICAgICAgICAgc2VsZWN0b3I6IGlmX3N0YXRlbWVudFxuICAgICAgICAtIHBhdHRlcm46XG4gICAgICAgICAgICBjb250ZXh0OiB8XG4gICAgICAgICAgICAgIGZ1bmMgZigpIHtcbiAgICAgICAgICAgICAgICBpZiBzdHJpbmdzLkhhc1N1ZmZpeCgkVkFMVUUsICRBRkZJWCkge1xuICAgICAgICAgICAgICAgICAgJFJFU1QgOj0gc3RyaW5ncy5UcmltU3VmZml4KCRWQUxVRSwgJEFGRklYKVxuICAgICAgICAgICAgICAgICAgJCQkQk9EWVxuICAgICAgICAgICAgICAgIH1cbiAgICAgICAgICAgICAgfVxuICAgICAgICAgICAgc2VsZWN0b3I6IGlmX3N0YXRlbWVudFxuICAgIC0gbm90OlxuICAgICAgICByZWdleDogJ1xcYm9rXFxiJ1xuY29uc3RyYWludHM6XG4gIFZBTFVFOlxuICAgIGtpbmQ6IGlkZW50aWZpZXJcbiAgQUZGSVg6XG4gICAgYW55OlxuICAgICAgLSBraW5kOiBpZGVudGlmaWVyXG4gICAgICAtIGtpbmQ6IGludGVycHJldGVkX3N0cmluZ19saXRlcmFsXG4gICAgICAtIGtpbmQ6IHJhd19zdHJpbmdfbGl0ZXJhbFxudHJhbnNmb3JtOlxuICBDVVRfQ0FMTDpcbiAgICByZXBsYWNlOlxuICAgICAgc291cmNlOiAkVFJJTV9DQUxMXG4gICAgICByZXBsYWNlOiAnXnN0cmluZ3NcXC5UcmltJ1xuICAgICAgYnk6IHN0cmluZ3MuQ3V0XG5maXg6IHwtXG4gIGlmICRSRVNULCBvayA6PSAkQ1VUX0NBTEw7IG9rIHtcbiAgICAkJCRCT0RZXG4gIH0iLCJzb3VyY2UiOiJpbXBvcnQgXCJzdHJpbmdzXCJcblxuZnVuYyBpbnNwZWN0KG5hbWUgc3RyaW5nKSB7XG4gIGlmIHN0cmluZ3MuSGFzUHJlZml4KG5hbWUsIFwibG9nOlwiKSB7XG4gICAgdmFsdWUgOj0gc3RyaW5ncy5UcmltUHJlZml4KG5hbWUsIFwibG9nOlwiKVxuICAgIHVzZSh2YWx1ZSlcbiAgfVxuICBpZiBzdHJpbmdzLkhhc1N1ZmZpeChuYW1lLCBcIi50bXBcIikge1xuICAgIHZhbHVlIDo9IHN0cmluZ3MuVHJpbVN1ZmZpeChuYW1lLCBcIi50bXBcIilcbiAgICB1c2UodmFsdWUpXG4gIH1cbn0ifQ==)

### Description

Since Go 1.20, `strings.CutPrefix` and `strings.CutSuffix` return both the remaining string and whether the affix matched. This rule replaces an adjacent check and trim only when they use the same simple value and affix. It also skips bodies containing `ok`, because the fix introduces that name in the `if` initializer.

The rule assumes `strings` is the standard-library package imported under its canonical name and does not add the import.

### YAML

```yaml
id: use-strings-cut-prefix-suffix
language: Go
severity: hint
message: Combine an affix check and trim with strings.CutPrefix or strings.CutSuffix.
rule:
  all:
    - pattern:
        context: |
          func f() {
            if $_CHECK($$$CHECK_ARGS) {
              $REST := $TRIM_CALL
              $$$BODY
            }
          }
        selector: if_statement
    - any:
        - pattern:
            context: |
              func f() {
                if strings.HasPrefix($VALUE, $AFFIX) {
                  $REST := strings.TrimPrefix($VALUE, $AFFIX)
                  $$$BODY
                }
              }
            selector: if_statement
        - pattern:
            context: |
              func f() {
                if strings.HasSuffix($VALUE, $AFFIX) {
                  $REST := strings.TrimSuffix($VALUE, $AFFIX)
                  $$$BODY
                }
              }
            selector: if_statement
    - not:
        regex: '\bok\b'
constraints:
  VALUE:
    kind: identifier
  AFFIX:
    any:
      - kind: identifier
      - kind: interpreted_string_literal
      - kind: raw_string_literal
transform:
  CUT_CALL:
    replace:
      source: $TRIM_CALL
      replace: '^strings\.Trim'
      by: strings.Cut
fix: |-
  if $REST, ok := $CUT_CALL; ok {
    $$$BODY
  }
```

### Example

```go {4-7,8-11}
import "strings"

func inspect(name string) {
  if strings.HasPrefix(name, "log:") {
    value := strings.TrimPrefix(name, "log:")
    use(value)
  }
  if strings.HasSuffix(name, ".tmp") {
    value := strings.TrimSuffix(name, ".tmp")
    use(value)
  }
}
```

### Diff

```go
import "strings"

func inspect(name string) {
  if strings.HasPrefix(name, "log:") { // [!code --]
    value := strings.TrimPrefix(name, "log:") // [!code --]
  if value, ok := strings.CutPrefix(name, "log:"); ok { // [!code ++]
    use(value)
  }
  if strings.HasSuffix(name, ".tmp") { // [!code --]
    value := strings.TrimSuffix(name, ".tmp") // [!code --]
  if value, ok := strings.CutSuffix(name, ".tmp"); ok { // [!code ++]
    use(value)
  }
}
```

### Credits

Based on [JetBrains' Go Modern Guidelines](https://github.com/JetBrains/go-modern-guidelines).

## Stream split results with `SplitSeq` and `FieldsSeq`&#x20;

* [Playground Link](/playground#eyJtb2RlIjoiQ29uZmlnIiwibGFuZyI6ImdvIiwicXVlcnkiOiIiLCJyZXdyaXRlIjoiIiwiY29uZmlnIjoiaWQ6IHVzZS1zcGxpdC1zZXFcbmxhbmd1YWdlOiBHb1xuc2V2ZXJpdHk6IGhpbnRcbm1lc3NhZ2U6IFN0cmVhbSBzcGxpdCByZXN1bHRzIHdpdGggYSBTZXEgaGVscGVyLlxucnVsZTpcbiAgcGF0dGVybjpcbiAgICBjb250ZXh0OiB8XG4gICAgICBmdW5jIGYoKSB7XG4gICAgICAgIGZvciBfLCAkSVRFTSA6PSByYW5nZSAkUEFDS0FHRS4kRlVOQ1RJT04oJCQkQVJHUykge1xuICAgICAgICAgICQkJEJPRFlcbiAgICAgICAgfVxuICAgICAgfVxuICAgIHNlbGVjdG9yOiBmb3Jfc3RhdGVtZW50XG5jb25zdHJhaW50czpcbiAgUEFDS0FHRTpcbiAgICByZWdleDogJ14oc3RyaW5nc3xieXRlcykkJ1xuICBGVU5DVElPTjpcbiAgICByZWdleDogJ14oU3BsaXR8RmllbGRzKSQnXG4gIElURU06XG4gICAgYWxsOlxuICAgICAgLSBraW5kOiBpZGVudGlmaWVyXG4gICAgICAtIG5vdDpcbiAgICAgICAgICByZWdleDogJ15fJCdcbnRyYW5zZm9ybTpcbiAgU0VRX0ZVTkNUSU9OOlxuICAgIHJlcGxhY2U6XG4gICAgICBzb3VyY2U6ICRGVU5DVElPTlxuICAgICAgcmVwbGFjZTogJyQnXG4gICAgICBieTogU2VxXG5maXg6IHwtXG4gIGZvciAkSVRFTSA6PSByYW5nZSAkUEFDS0FHRS4kU0VRX0ZVTkNUSU9OKCQkJEFSR1MpIHtcbiAgICAkJCRCT0RZXG4gIH0iLCJzb3VyY2UiOiJpbXBvcnQgKFxuICBcImJ5dGVzXCJcbiAgXCJzdHJpbmdzXCJcbilcblxuZnVuYyB2aXNpdCh0ZXh0IHN0cmluZywgZGF0YSBbXWJ5dGUpIHtcbiAgZm9yIF8sIHBhcnQgOj0gcmFuZ2Ugc3RyaW5ncy5TcGxpdCh0ZXh0LCBcIixcIikge1xuICAgIHVzZVN0cmluZyhwYXJ0KVxuICB9XG4gIGZvciBfLCBmaWVsZCA6PSByYW5nZSBieXRlcy5GaWVsZHMoZGF0YSkge1xuICAgIHVzZUJ5dGVzKGZpZWxkKVxuICB9XG59In0=)

### Description

Go 1.24 added `SplitSeq` and `FieldsSeq` to `strings` and `bytes`. When a range loop discards the slice index, these helpers stream each part without first allocating the complete result slice. The rule preserves the loop body and deliberately ignores loops that use the index.

It assumes `strings` and `bytes` are the canonical standard-library package names and does not manage imports.

### YAML

```yaml
id: use-split-seq
language: Go
severity: hint
message: Stream split results with a Seq helper.
rule:
  pattern:
    context: |
      func f() {
        for _, $ITEM := range $PACKAGE.$FUNCTION($$$ARGS) {
          $$$BODY
        }
      }
    selector: for_statement
constraints:
  PACKAGE:
    regex: '^(strings|bytes)$'
  FUNCTION:
    regex: '^(Split|Fields)$'
  ITEM:
    all:
      - kind: identifier
      - not:
          regex: '^_$'
transform:
  SEQ_FUNCTION:
    replace:
      source: $FUNCTION
      replace: '$'
      by: Seq
fix: |-
  for $ITEM := range $PACKAGE.$SEQ_FUNCTION($$$ARGS) {
    $$$BODY
  }
```

### Example

```go {7-9,10-12}
import (
  "bytes"
  "strings"
)

func visit(text string, data []byte) {
  for _, part := range strings.Split(text, ",") {
    useString(part)
  }
  for _, field := range bytes.Fields(data) {
    useBytes(field)
  }
}
```

### Diff

```go
import (
  "bytes"
  "strings"
)

func visit(text string, data []byte) {
  for _, part := range strings.Split(text, ",") { // [!code --]
  for part := range strings.SplitSeq(text, ",") { // [!code ++]
    useString(part)
  }
  for _, field := range bytes.Fields(data) { // [!code --]
  for field := range bytes.FieldsSeq(data) { // [!code ++]
    useBytes(field)
  }
}
```

### Credits

Based on [JetBrains' Go Modern Guidelines](https://github.com/JetBrains/go-modern-guidelines).

## Prefer `time.Since`&#x20;

* [Playground Link](/playground#eyJtb2RlIjoiQ29uZmlnIiwibGFuZyI6ImdvIiwicXVlcnkiOiIiLCJyZXdyaXRlIjoiIiwic3RyaWN0bmVzcyI6InNtYXJ0Iiwic2VsZWN0b3IiOiIiLCJjb25maWciOiJpZDogdXNlLXRpbWUtc2luY2Vcbmxhbmd1YWdlOiBHb1xucnVsZTpcbiAgcGF0dGVybjogdGltZS5Ob3coKS5TdWIoJFNUQVJUKVxuZml4OiB0aW1lLlNpbmNlKCRTVEFSVCkiLCJzb3VyY2UiOiJpbXBvcnQgXCJ0aW1lXCJcblxuZnVuYyBlbGFwc2VkKHN0YXJ0IHRpbWUuVGltZSkgdGltZS5EdXJhdGlvbiB7XG4gIHJldHVybiB0aW1lLk5vdygpLlN1YihzdGFydClcbn0ifQ==)

### Description

`time.Since(start)` states the intent directly and is equivalent to `time.Now().Sub(start)`.

This syntactic rule assumes `time` is the unaliased standard-library package. It does not add or change imports. `time.Since` is available in Go 1.0 and newer.

### YAML

```yaml
id: use-time-since
language: Go
rule:
  pattern: time.Now().Sub($START)
fix: time.Since($START)
```

### Example

```go {4}
import "time"

func elapsed(start time.Time) time.Duration {
  return time.Now().Sub(start)
}
```

### Diff

```go
import "time"

func elapsed(start time.Time) time.Duration {
  return time.Now().Sub(start) // [!code --]
  return time.Since(start) // [!code ++]
}
```

### Credits

Inspired by [JetBrains' Go Modern Guidelines](https://github.com/JetBrains/go-modern-guidelines).
