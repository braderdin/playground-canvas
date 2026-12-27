# cargo — Cargo.toml build test clippy features workspace

- Category: IDE_Languages_Build_Protocols
- Library ID: /rust-lang/cargo
- Source: Context7 MCP

### Define workspace dependencies in root Cargo.toml

Source: https://github.com/rust-lang/cargo/blob/master/doc/book/src/reference/workspaces.md

Declares shared dependencies in the [workspace.dependencies] table. Dependencies cannot be optional, and features are additive with member dependencies. Requires Rust 1.64+.

```toml
# [PROJECT_DIR]/Cargo.toml
[workspace]
members = ["bar"]

[workspace.dependencies]
cc = "1.0.73"
rand = "0.8.5"
regex = { version = "1.6.0", default-features = false, features = ["std"] }
serde = { version = "1.0.190", default-features = true }

```

```toml
# [PROJECT_DIR]/bar/Cargo.toml
[package]
name = "bar"
version = "0.2.0"
edition = "2024"

[dependencies]
regex = { workspace = true, features = ["unicode"] }
serde = { workspace = true, default-features = false }

[build-dependencies]
cc.workspace = true

[dev-dependencies]
rand.workspace = true

```

--------------------------------

### Check for warnings with clippy in GitHub Actions

Source: https://github.com/rust-lang/cargo/blob/master/doc/book/src/guide/continuous-integration.md

GitHub Actions job that fails CI on warnings by setting CARGO_BUILD_WARNINGS to deny and running clippy with all targets and features. Consider pinning the toolchain version to avoid failures from new toolchain warnings.

```yaml
jobs:
  warnings:
    runs-on: ubuntu-latest
    env:
      CARGO_BUILD_WARNINGS: deny
    steps:
      - uses: actions/checkout@v6
      - run: rustup update stable && rustup default stable
      - run: rustup component add clippy
      - run: cargo clippy --all-targets --all-features --keep-going
```

--------------------------------

### Clippy job with warnings denied

Source: https://github.com/rust-lang/cargo/blob/master/.github/workflows/main.yml

CI job that runs clippy on all targets with warnings treated as errors. It sets the job-level env `CARGO_BUILD_WARNINGS: deny` (the repo's way of denying warnings, equivalent to `-D warnings`) and runs `cargo clippy --workspace --all-targets --no-deps --keep-going`.

```yaml
  clippy:
    # ...
    env:
      CARGO_BUILD_WARNINGS: deny
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1  # v7.0.1
      - run: rustup update stable && rustup default stable
      - run: rustup component add clippy
      - run: cargo clippy --workspace --all-targets --no-deps --keep-going
```

--------------------------------

### Features > Feature resolver version 2

Source: https://github.com/rust-lang/cargo/blob/master/doc/book/src/reference/resolver.md

When `resolver = "2"` is specified in `Cargo.toml` (see [resolver
versions](#resolver-versions) below), a different feature resolver is used
which uses a different algorithm for unifying features. The version `"1"`
resolver will unify features for a package no matter where it is specified.
The version `"2"` resolver will avoid unifying features in the following
situations:

* Features for target-specific dependencies are not enabled if the target is
  not currently being built. For example:

  ```toml
  [dependencies.common]
  version = "1.0"
  features = ["f1"]

  [target.'cfg(windows)'.dependencies.common]
  version = "1.0"
  features = ["f2"]
  ```

  When building this example for a non-Windows platform, the `f2` feature will
  *not* be enabled.

* Features enabled on [build-dependencies] or proc-macros will not be unified
  when those same dependencies are used as a normal dependency. For example:

  ```toml
  [dependencies]
  log = "0.4"

  [build-dependencies]
  log = {version = "0.4", features=['std']}
  ```

  When building the build script, the `log` crate will be built with the `std`
  feature. When building the library of your package, it will not enable the
  feature.

* Features enabled on [dev-dependencies] will not be unified when those same
  dependencies are used as a normal dependency, unless those dev-dependencies
  are currently being built. For example:

  ```toml
  [dependencies]
  serde = {version = "1.0", default-features = false}

  [dev-dependencies]
  serde = {version = "1.0", features = ["std"]}
  ```

  In this example, the library will normally link against `serde` without the
  `std` feature. However, when built as a test or example, it will include the
  `std` feature. For example, `cargo test` or `cargo build --all-targets` will
  unify these features. Note that dev-dependencies in dependencies are always
  ignored, this is only relevant for the top-level package or workspace
  members.

--------------------------------

### Define workspace members and exclude with TOML

Source: https://github.com/rust-lang/cargo/blob/master/doc/book/src/reference/workspaces.md

Sets the workspace members and excluded directories in Cargo.toml. The members list supports glob patterns like crates/*, and exclude prevents paths from being included.

```toml
[workspace]
members = ["member1", "path/to/member2", "crates/*"]
exclude = ["crates/foo", "path/to/other"]
```
