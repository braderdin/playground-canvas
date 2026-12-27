# deno — permissions kv serve test bundle typescript

- Category: IDE_Languages_Build_Protocols
- Library ID: /denoland/deno
- Source: Context7 MCP

### Deno.test() simple and complex test examples

Source: https://github.com/denoland/deno/blob/main/tests/unit/README.md

Shows how to define Deno runtime tests using Deno.test(). The simple test uses a function name, while the complex test includes options for ignore and permissions.

```typescript
import {} from "./test_util.ts";

Deno.test(function simpleTestFn(): void {
  // test code here
});

Deno.test(
  {
    ignore: Deno.build.os === "windows",
    permissions: { read: true, write: true },
  },
  function complexTestFn(): void {
    // test code here
  },
);
```

--------------------------------

### Permissions

Source: https://github.com/denoland/deno/blob/main/tests/specs/fmt/with_config/subdir/c.md

Deno is secure by default. Therefore,
unless you specifically enable it, a
program run with Deno has no file,
network, or environment access. Access
to security sensitive functionality
requires that permissions have been
granted to an executing script through
command line flags, or a runtime
permission prompt.

For the following example `mod.ts` has
been granted read-only access to the
file system. It cannot write to the file
system, or perform any other security
sensitive functions.

--------------------------------

### Flag definitions for --ext (TypeScript), read/env permissions, --no-check, --frozen and --cached-only

Source: https://github.com/denoland/deno/blob/main/libs/cli_parser/src/defs.rs

Gathers the verbatim CLI flag definitions that answer each part of the query: EXECUTABLE_EXTS allows 'ts' (TypeScript local code via --ext), PERMISSION_ARGS defines -R/--allow-read and -E/--allow-env, COMPILE_ARGS defines --no-check (skip type-checking, with --no-check=remote variant) and --frozen-lockfile (aliased --frozen), and RUNTIME_MISC_ARGS defines --cached-only (require remote deps already cached). These arg groups are attached to both the test and eval subcommands.

```rust
/// Allowed values for the executable `--ext` flag (run/serve/eval/test/bench/
/// compile/desktop/lint), mirroring clap's `executable_ext_arg`.
const EXECUTABLE_EXTS: &[&str] =
  &["ts", "tsx", "js", "jsx", "mts", "mjs", "cts", "cjs"];
// ...
  ArgDef::new("allow-read")
    .short('R')
    .long("allow-read")
    .action(ArgAction::Append)
    .num_args(NumArgs::ZeroOrMore)
    .require_equals()
    .value_delimiter(',')
.hidden(),
// ...
  ArgDef::new("allow-env")
    .short('E')
    .long("allow-env")
    .action(ArgAction::Append)
    .num_args(NumArgs::ZeroOrMore)
    .require_equals()
    .value_delimiter(',')
.hidden(),
// ...
  ArgDef::new("no-check")
    .long("no-check")
    .action(ArgAction::Set)
    .num_args(NumArgs::Optional)
    .require_equals()
    .conflicts_with(&["check"])
.help("Skip type-checking. If the value of \"remote\" is supplied, diagnostic errors from remote modules will be ignored"),
// ...
  ArgDef::new("frozen-lockfile")
    .long("frozen-lockfile")
    .long_aliases(&["frozen"])
    .action(ArgAction::Set)
    .num_args(NumArgs::Optional)
    .require_equals()
    .value_parser(ValueParser::Bool)
.help("Error out if lockfile is out of date"),
// ...
  ArgDef::new("cached-only").long("cached-only").set_true()
.help("Require that remote dependencies are already cached"),
```

--------------------------------

### deno test subcommand definition

Source: https://github.com/denoland/deno/blob/main/libs/cli_parser/src/defs.rs

Shows the `deno test` command accepts `--ext` (TypeScript via 'ts') and `--check`, and attaches the same PERMISSION_ARGS (read/env permissions), COMPILE_ARGS (--no-check, --frozen-lockfile/--frozen) and RUNTIME_MISC_ARGS (--cached-only) arg groups as eval, directly confirming the requested combination works for `deno test`.

```rust
    ArgDef::new("ext")
      .long("ext")
      .action(ArgAction::Set)
      .num_args(NumArgs::Exact(1))
      .value_parser(ValueParser::Choices(EXECUTABLE_EXTS))
.help("Set content type of the supplied file"),
    ArgDef::new("check")
      .long("check")
      .action(ArgAction::Set)
      .num_args(NumArgs::Optional)
      .require_equals()
.help("Set type-checking behavior. This subcommand type-checks local modules by default, so passing --check is redundant; pass --check=all to also type-check remote modules. Alternatively, use the 'deno check' subcommand."),
  ],
  arg_groups: &[
    UNSTABLE_DEPRECATED_ARG, UNSTABLE_FEATURE_ARGS,
    PERMISSION_ARGS,
    COMPILE_ARGS,
    INSPECT_ARGS,
    RUNTIME_MISC_ARGS,
    ALLOW_SCRIPTS_ARG,
  ],
```

--------------------------------

### Deno.serve hostname and port binding

Source: https://github.com/denoland/deno/blob/main/ext/http/00_serve.ts

The core of Deno.serve's TCP listener setup: binds the HTTP server to the hostname and port from the serve options, defaulting to 0.0.0.0:8000. Users can pass { hostname, port } to Deno.serve to control the bind address (e.g. a local isolated test server on 127.0.0.1:8080).

```typescript
  const listenOpts = {
    hostname: options.hostname ?? "0.0.0.0",
    port: options.port ?? 8000,
    reusePort: options.reusePort ?? false,
    loadBalanced: options[kLoadBalanced] ?? false,
    tcpBacklog: options.tcpBacklog,
  };
```
