# gh — github cli pr issue workflow run secret release api

- Category: Linux_Git_Vercel_CICD
- Library ID: /cli/go-gh
- Source: Context7 MCP

### gh.Exec

Source: https://github.com/cli/go-gh/blob/trunk/_autodocs/api-reference/gh.md

Invokes a gh command in a subprocess and captures the output and error streams. This is the primary way to run gh CLI commands from Go code.

```APIDOC
## gh.Exec

### Description
Invokes a `gh` command in a subprocess and captures the output and error streams.

### Signature
```go
func Exec(args ...string) (stdout, stderr bytes.Buffer, err error)
```

### Parameters
- **args** (`...string`) - Arguments to pass to the `gh` executable.

### Returns
- **stdout** (`bytes.Buffer`) - The command's standard output stream.
- **stderr** (`bytes.Buffer`) - The command's standard error stream.
- **err** (`error`) - A `*exec.ExitError` wrapped in `fmt.Errorf("gh execution failed: %w", err)` when the command exits non-zero, or an error from `Path()` if the `gh` executable cannot be found.

### Example
```go
stdOut, stdErr, err := gh.Exec("issue", "list", "--repo", "cli/cli", "--limit", "5")
if err != nil {
    log.Fatal(err)
}
fmt.Println(stdOut.String())
```
```

--------------------------------

### gh.ExecInteractive

Source: https://github.com/cli/go-gh/blob/trunk/_autodocs/api-reference/gh.md

Invokes a gh command in a subprocess with its stdin, stdout, and stderr streams connected to those of the parent process. This is suitable for running gh commands with interactive prompts (e.g. gh pr create).

```APIDOC
## gh.ExecInteractive

### Description
Invokes a `gh` command in a subprocess with its stdin, stdout, and stderr streams connected to those of the parent process. This is suitable for running `gh` commands with interactive prompts (e.g. `gh pr create`).

### Signature
```go
func ExecInteractive(ctx context.Context, args ...string) error
```

### Parameters
- **ctx** (`context.Context`) - Controls cancellation/deadline of the subprocess.
- **args** (`...string`) - Arguments to pass to the `gh` executable.

### Returns
- **err** (`error`) - `nil` on success; the wrapped `*exec.ExitError` if the command fails; an error from `Path()` when `gh` is not installed.

### Example
```go
err := gh.ExecInteractive(context.Background(), "pr", "create", "--fill")
if err != nil {
    log.Fatal(err)
}
```
```

--------------------------------

### gh.ExecContext example

Source: https://github.com/cli/go-gh/blob/trunk/_autodocs/api-reference/gh.md

Example usage of gh.ExecContext with a timeout context to call the GitHub API. The subprocess is killed if the context expires.

```go
ctx, cancel := context.WithTimeout(context.Background(), 10*time.Second)
defer cancel()

out, _, err := gh.ExecContext(ctx, "api", "user")
if err != nil {
    log.Fatal(err)
}
fmt.Println(out.String())
```

--------------------------------

### Package `gh` (root module)

Source: https://github.com/cli/go-gh/blob/trunk/_autodocs/api-reference/gh.md

Module path: `github.com/cli/go-gh/v2` — package name `gh`

The root package is the primary entry point for the library. It shells out to the
`gh` CLI executable in a subprocess so that extension authors can reuse the exact
behavior of the installed GitHub CLI (auth, configuration, output conventions)
without reimplementing it.

All functions in this package locate the `gh` executable first via `Path()`.

--------------------------------

### NewRESTClient

Source: https://github.com/cli/go-gh/blob/trunk/_autodocs/api-reference/api-rest-client.md

Constructs a RESTClient to send requests to GitHub REST API endpoints. Resolves hostname, auth token, default headers, API host, and unix domain socket from the gh environment, with overrides via ClientOptions. Returns an error on resolution or validation failures.

```APIDOC
## NewRESTClient

### Description
Builds a client to send requests to GitHub REST API endpoints. As part of the configuration a hostname, auth token, default set of headers, API host, and unix domain socket are resolved from the gh environment configuration; these can be overridden via `opts`.

### Method
Constructor

### Signature
```go
func NewRESTClient(opts ClientOptions) (*RESTClient, error)
```

### Parameters
| Parameter | Type           | Required | Default | Description |
|-----------|----------------|----------|---------|-------------|
| opts      | `ClientOptions` | yes      | —       | See [ClientOptions](api-client-options.md). |

### Return
- `*RESTClient`
- `error` — resolution or validation failures: `"authentication token not found for host <host>"`, `"invalid api_host for <host>: ..."`, or transport construction errors.

### Base URL Construction
| Host                                    | Base URL |
|-----------------------------------------|----------|
| `garage.github.com` (case-insensitive)  | `https://<host>/api/v3/` |
| Enterprise host (`auth.IsEnterprise`)   | `https://<host>/api/v3/` |
| `github.localhost`                      | `http://api.github.localhost/` |
| anything else (GitHub.com and tenancy)  | `https://api.<host>/` |

When `opts.APIHost` is set, the host of the base URL is swapped for it (`swapHost`), preserving the trailing slash.

```
