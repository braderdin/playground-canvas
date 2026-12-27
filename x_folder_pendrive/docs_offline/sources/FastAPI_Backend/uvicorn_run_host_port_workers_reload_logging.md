# uvicorn — run host port workers reload logging

- Category: FastAPI_Backend
- Library ID: /kludex/uvicorn
- Source: Context7 MCP

### Socket Binding

Source: https://github.com/kludex/uvicorn/blob/main/docs/settings.md

* `--host <str>` - Bind socket to this host. Use `--host 0.0.0.0` to make the application available on your local network. IPv6 addresses are supported, for example: `--host '::'`. **Default:** *'127.0.0.1'*.
* `--port <int>` - Bind to a socket with this port. If set to 0, an available port will be picked. **Default:** *8000*.
* `--uds <path>` - Bind to a UNIX domain socket, for example `--uds /tmp/uvicorn.sock`. Useful if you want to run Uvicorn behind a reverse proxy.
* `--fd <int>` - Bind to socket from this file descriptor. Useful if you want to run Uvicorn within a process manager.

--------------------------------

### Logging

Source: https://github.com/kludex/uvicorn/blob/main/docs/settings.md

* `--log-config <path>` - Logging configuration file. **Options:** *`dictConfig()` formats: .json, .yaml*. Any other format will be processed with `fileConfig()`. Set the `formatters.default.use_colors` and `formatters.access.use_colors` values to override the auto-detected behavior.
    * If you wish to use a YAML file for your logging config, you will need to include PyYAML as a dependency for your project or install uvicorn with the `[standard]` optional extras.
* `--log-level <str>` - Set the log level. **Options:** *'critical', 'error', 'warning', 'info', 'debug', 'trace'.* **Default:** *'info'*.
* `--no-access-log` - Disable access log only, without changing log level.
* `--use-colors / --no-use-colors` - Enable / disable colorized formatting of the log records. If not set, colors will be auto-detected. This option is ignored if the `--log-config` CLI option is used.

--------------------------------

### Production

Source: https://github.com/kludex/uvicorn/blob/main/docs/settings.md

* `--workers <int>` - Number of worker processes. Defaults to the `$WEB_CONCURRENCY` environment variable if available, or 1. Not valid with `--reload`.
* `--env-file <path>` - Environment configuration file for the ASGI application. **Default:** *None*.
* `--timeout-worker-healthcheck <int>` - Maximum number of seconds to wait for a worker to respond to a healthcheck. **Default:** *5*.

!!! note
    The `--reload` and `--workers` arguments are mutually exclusive. You cannot use both at the same time.

--------------------------------

### Run Uvicorn from command line with host and port

Source: https://github.com/kludex/uvicorn/blob/main/docs/settings.md

Use command line options when running Uvicorn directly. This example starts the ASGI application 'main:app' on host 0.0.0.0 and port 8000.

```bash
uvicorn main:app --host 0.0.0.0 --port 8000
```

--------------------------------

### Run Uvicorn from command line with reload and port

Source: https://github.com/kludex/uvicorn/blob/main/docs/deployment/index.md

Starts the ASGI application defined in main:app with auto-reload enabled on port 5000. The --reload and --workers arguments are mutually exclusive.

```bash
$ uvicorn main:app --reload --port 5000
```
