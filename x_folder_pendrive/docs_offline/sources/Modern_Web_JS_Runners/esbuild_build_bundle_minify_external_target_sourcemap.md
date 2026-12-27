# esbuild — build bundle minify external target sourcemap

- Category: Modern_Web_JS_Runners
- Library ID: /evanw/esbuild
- Source: Context7 MCP

### CLI options reference covering bundling, externals, format, platform, sourcemap, and target

Source: https://github.com/evanw/esbuild/blob/main/cmd/esbuild/main.go

The "Simple options" section of esbuild's CLI help text (printed by `esbuild --help`) documents every flag needed to answer the request: `--bundle` to bundle all dependencies, `--external:M` to exclude the `vscode` module, `--platform=node` and `--target=node18` for the Node.js environment, `--sourcemap` to emit source maps, and `--outfile=dist/extension.cjs` for the output file (the default format is `cjs` when platform is `node` and bundling, matching the `.cjs` extension). Combined, these flags form the command: `esbuild src/extension.ts --bundle --external:vscode --platform=node --target=node18 --sourcemap --outfile=dist/extension.cjs`.

```go
` + colors.Bold + `Simple options:` + colors.Reset + `
  --bundle              Bundle all dependencies into the output files
  --define:K=V          Substitute K with V while parsing
  --external:M          Exclude module M from the bundle (can use * wildcards)
  --format=...          Output format (iife | cjs | esm, no default when not
                        bundling, otherwise default is iife when platform
                        is browser and cjs when platform is node)
  --loader:X=L          Use loader L to load file extension X, where L is
                        one of: base64 | binary | copy | css | dataurl |
                        empty | file | global-css | js | json | jsx |
                        local-css | text | ts | tsx
  --minify              Minify the output (sets all --minify-* flags)
  --outdir=...          The output directory (for multiple entry points)
  --outfile=...         The output file (for one entry point)
  --packages=...        Set to "external" to avoid bundling any package
  --platform=...        Platform target (browser | node | neutral,
                        default browser)
  --serve=...           Start a local HTTP server on this host:port for outputs
  --sourcemap           Emit a source map
  --splitting           Enable code splitting (currently only for esm)
  --target=...          Environment target (e.g. es2017, chrome58, firefox57,
                        safari11, edge16, node10, ie9, opera45, default esnext)
  --watch               Watch mode: rebuild on file system changes (stops when
                        stdin is closed, use "--watch=forever" to ignore stdin)
```

--------------------------------

### CLI flags for multi-entry Node ESM bundling with external packages

Source: https://github.com/evanw/esbuild/blob/main/cmd/esbuild/main.go

The "Simple options" section of esbuild's built-in CLI help. Multiple entry points are passed as positional arguments with --outdir writing one output per entry point; --format=esm and --platform=node produce Node ESM; --bundle enables bundling while --external:M excludes specific modules and --packages=external leaves all packages external; --sourcemap emits a source map (omit it to disable). --loader handles .ts/.tsx TypeScript input.

```go
  --bundle              Bundle all dependencies into the output files
  --define:K=V          Substitute K with V while parsing
  --external:M          Exclude module M from the bundle (can use * wildcards)
  --format=...          Output format (iife | cjs | esm, no default when not
                        bundling, otherwise default is iife when platform
                        is browser and cjs when platform is node)
  --loader:X=L          Use loader L to load file extension X, where L is
                        one of: base64 | binary | copy | css | dataurl |
                        empty | file | global-css | js | json | jsx |
                        local-css | text | ts | tsx
  --minify              Minify the output (sets all --minify-* flags)
  --outdir=...          The output directory (for multiple entry points)
  --outfile=...         The output file (for one entry point)
  --packages=...        Set to "external" to avoid bundling any package
  --platform=...        Platform target (browser | node | neutral,
                        default browser)
  --serve=...           Start a local HTTP server on this host:port for outputs
  --sourcemap           Emit a source map
  --splitting           Enable code splitting (currently only for esm)
  --target=...          Environment target (e.g. es2017, chrome58, firefox57,
                        safari11, edge16, node10, ie9, opera45, default esnext)
  --watch               Watch mode: rebuild on file system changes (stops when
                        stdin is closed, use "--watch=forever" to ignore stdin)
```

--------------------------------

### Identifier minification without property mangling

Source: https://github.com/evanw/esbuild/blob/main/cmd/esbuild/main.go

These advanced flags show that shortening identifiers (--minify-identifiers, or --minify which sets all --minify-* flags) never touches property names: property mangling is a separate, explicitly-enabled mechanism (--mangle-props with a regex, plus --mangle-cache/--mangle-quoted). Do not pass --mangle-props if you only want identifier minification.

```go
  --mangle-cache=...        Save "mangle props" decisions to a JSON file
  --mangle-props=...        Rename all properties matching a regular expression
  --mangle-quoted=...       Enable renaming of quoted properties (true | false)
  --metafile=...            Write metadata about the build to a JSON file
                            (see also: ` + colors.Underline + `https://esbuild.github.io/analyze/` + colors.Reset + `)
  --minify-whitespace       Remove whitespace in output files
  --minify-identifiers      Shorten identifiers in output files
  --minify-syntax           Use equivalent but shorter syntax in output files
```

--------------------------------

### Source map modes: disabled or external

Source: https://github.com/evanw/esbuild/blob/main/cmd/esbuild/main.go

Source-map related flags: omitting --sourcemap disables source maps, --sourcemap=external writes a .map file without an inline comment link in the JS, --sourcemap=inline embeds the map, and --sources-content=false and --source-root customize generated maps.

```go
  --source-root=...         Sets the "sourceRoot" field in generated source maps
  --sourcefile=...          Set the source file for the source map (for stdin)
  --sourcemap=external      Do not link to the source map with a comment
  --sourcemap=inline        Emit the source map with an inline data URL
  --sources-content=false   Omit "sourcesContent" in generated source maps
```

--------------------------------

### 0.5.14 > Exclude external child paths from the bundle

Source: https://github.com/evanw/esbuild/blob/main/CHANGELOG-2020.md

Marking a module as external via `--external:foo` means any imports for the module `foo` will be preserved in the output instead of being traversed by the bundler. This is helpful if the module contains problematic code such as a native node module that can't be bundled.

However, code often uses child paths to import a file within a module directly such as `import "foo/bar"`. These paths accidentally bypassed the external module check. The fix means all paths under an external module are now also considered external. This was contributed by [@floydspace](https://github.com/floydspace).
