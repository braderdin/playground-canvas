# tauri — invoke command rust frontend fs dialog build config

- Category: IDE_Web_Editor_Desktop
- Library ID: /tauri-apps/tauri
- Source: Context7 MCP

### FrontendDist enum and frontendDist build config option

Source: https://github.com/tauri-apps/tauri/blob/dev/crates/tauri-utils/src/config.rs

The `build > frontendDist` configuration value from tauri.conf.json: it can be a remote/custom-protocol URL, a directory whose files are read recursively and embedded in the binary (serving `index.html`), or a list of files to embed. Maps to `BuildConfig::frontend_dist` (serde alias `frontend-dist`).

```rust
/// Defines the URL or assets to embed in the application.
#[derive(Debug, PartialEq, Eq, Clone, Deserialize, Serialize)]
#[cfg_attr(feature = "schema", derive(JsonSchema))]
#[serde(untagged, deny_unknown_fields)]
#[non_exhaustive]
pub enum FrontendDist {
  /// An external URL that should be used as the default application URL. No assets are embedded in the app in this case.
  Url(Url),
  /// Path to a directory containing the frontend dist assets.
  Directory(PathBuf),
  /// An array of files to embed in the app.
  Files(Vec<PathBuf>),
}

// ...

  /// The path to the application assets (usually the `dist` folder of your javascript bundler)
  /// or a URL that could be either a custom protocol registered in the tauri app (for example: `myprotocol://`)
  /// or a remote URL (for example: `https://site.com/app`).
  ///
  /// When a path relative to the configuration file is provided,
  /// it is read recursively and all files are embedded in the application binary.
  /// Tauri then looks for an `index.html` and serves it as the default entry point for your application.
  ///
  /// You can also provide a list of paths to be embedded, which allows granular control over what files are added to the binary.
  /// In this case, all files are added to the root and you must reference it that way in your HTML files.
  ///
  /// When a URL is provided, the application won't have bundled assets
  /// and the application will load that URL by default.
  #[serde(alias = "frontend-dist")]
  pub frontend_dist: Option<FrontendDist>,
```

--------------------------------

### `beforeBuildCommand` runs during build setup

Source: https://github.com/tauri-apps/tauri/blob/dev/crates/tauri-cli/src/build.rs

In `setup()`, called before `interface.build()`, the CLI reads `build.beforeBuildCommand` from the tauri config and executes it via `helpers::run_hook` with the frontend directory (`dirs.frontend`) as the working directory target, so the frontend hook runs before the Rust binary is compiled.

```rust
  if let Some(before_build) = config.build.before_build_command.clone() {
    helpers::run_hook(
      "beforeBuildCommand",
      before_build,
      interface,
      options.debug,
      dirs.frontend,
    )?;
  }
```

--------------------------------

### Command invocation with invoke and promisified in JS and Rust

Source: https://github.com/tauri-apps/tauri/wiki/11.-API

Demonstrates invoking Rust commands from JavaScript using window.tauri.invoke and window.tauri.promisified. The Rust side matches the command names (normalized from camelCase to PascalCase) and uses tauri::execute_promise for promise-based communication. The Rust code is a sample that should live inside the invoke_handler function.

```js
// Tauri will invoke the "logOperation" command
window.tauri.invoke({
  cmd: "logOperation",
  event: "tauri-click",
  payload: "this payload is optional because we used Option in Rust"
});

// promisified will use invoke but with a promise
window.tauri
  .promisified({
    cmd: "performRequest",
    endpoint: "dummy endpoint arg",
    body: {
      id: 5,
      name: "test"
    }
  })
  .then(registerResponse)
  .catch(registerResponse);
```

```rust
use cmd::Cmd::*;
match serde_json::from_str(arg) {
    Err(e) => {
        Err(e.to_string())
    }
    Ok(command) => {
        match command {
            LogOperation { event, payload } => {
                println!("{} {:?}", event, payload);
            },
            PerformRequest { endpoint, body, callback, error } => {
                // tauri::execute_promise is a helper for APIs that uses the tauri.promisified JS function
                // so you can easily communicate between JS and Rust with promises
                tauri::execute_promise(
                    _webview,
                    move || {
                        println!("{} {:?}", endpoint, body);
                        // perform an async operation here
                        // if the returned value is Ok, the promise will be resolved with its value
                        // if the returned value is Err, the promise will be rejected with its value
                        // the value is a string that will be eval'd
                        Ok("{ key: 'response', value: [{ id: 3 }] }".to_string())
                    },
                    callback,
                    error
                )
              },
            }
            Ok(())
    }
}
```

--------------------------------

### Run tauri build (local and global)

Source: https://github.com/tauri-apps/tauri/wiki/07.-App-Publishing

Build the application. The first run takes time to compile Rust crates; subsequent runs are faster. The final bundle is placed in src-tauri/target/release/bundle.

```bash
local:  yarn tauri build
global: tauri build
```

--------------------------------

### Registering the async command with invoke_handler

Source: https://github.com/tauri-apps/tauri/blob/dev/examples/commands/main.rs

Registers the async command so the frontend can call it with invoke() by passing it to tauri::generate_handler! inside .invoke_handler(...) on the Builder. The async_simple_command_with_result entry is the command from the first snippet; the surrounding entries are other commands in the same example app.

```rust
    .invoke_handler(tauri::generate_handler![
      borrow_cmd,
      borrow_cmd_async,
      raw_request,
      window_label,
      force_async,
      force_async_with_result,
      commands::simple_command,
      commands::stateful_command,
      cmd,
      invoke,
      message,
      resolver,
      async_simple_command,
      future_simple_command,
      async_stateful_command,
      command_arguments_wild,
      renamed_command,
      renamed_command_in_mod,
      command_arguments_struct,
      simple_command_with_result,
      async_simple_command_snake,
      future_simple_command_snake,
      future_simple_command_with_return_snake,
      future_simple_command_with_result_snake,
      force_async_snake,
      force_async_with_result_snake,
      simple_command_with_result_snake,
      stateful_command_with_result_snake,
      stateful_command_with_result,
      command_arguments_tuple_struct,
      async_simple_command_with_result,
      future_simple_command_with_return,
      future_simple_command_with_result,
      async_stateful_command_with_result,
    ])
```
