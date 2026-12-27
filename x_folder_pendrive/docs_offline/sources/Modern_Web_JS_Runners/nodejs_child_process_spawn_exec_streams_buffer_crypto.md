# nodejs — child_process spawn exec streams buffer crypto

- Category: Modern_Web_JS_Runners
- Library ID: /nodejs/node
- Source: Context7 MCP

### child_process.exec(command[, options][, callback])

Source: https://github.com/nodejs/node/blob/main/doc/api/child_process.md

Spawns a shell and executes the provided command, buffering any output. The callback receives (error, stdout, stderr). Supports options like encoding, timeout, killSignal, and signal. Returns a ChildProcess instance, or a Promise if promisified.

```APIDOC
## child_process.exec(command[, options][, callback])

### Description
Spawns a shell and executes the provided command, buffering any output. The callback receives (error, stdout, stderr). Supports options like encoding, timeout, killSignal, and signal. Returns a ChildProcess instance, or a Promise if promisified.

### Method
child_process.exec()

### Parameters
- **command** (string) - Required - The command to run, with space-separated arguments.
- **options** (Object) - Optional - Configuration options.
  - **encoding** (string) - Optional - Character encoding for stdout/stderr. Default: 'utf8'. If 'buffer' or unrecognized, Buffer objects are passed.
  - **timeout** (number) - Optional - Milliseconds to wait before killing the process. Default: 0 (no timeout).
  - **killSignal** (string) - Optional - Signal to use when killing due to timeout. Default: 'SIGTERM'.
  - **signal** (AbortSignal) - Optional - An AbortSignal that can be used to abort the process.
- **callback** (Function) - Optional - Called with (error, stdout, stderr). On success, error is null. On error, error is an Error instance with properties: code (exit code), signal (termination signal), timedOut (boolean).

### Return Value
- Returns a ChildProcess instance.
- If promisified, returns a Promise that resolves with an object containing stdout and stderr, and has a child property referencing the ChildProcess. On error, the promise rejects with the same error object plus stdout and stderr properties.

### Request Example
```mjs
import { exec } from 'node:child_process';

exec('"/path/to/test file/test.sh" arg1 arg2');
// Double quotes are used so that the space in the path is not interpreted as
// a delimiter of multiple arguments.

exec('echo "The \\$HOME variable is $HOME"');
// The $HOME variable is escaped in the first instance, but not in the second.
```

```cjs
const { exec } = require('node:child_process');
exec('cat *.js missing_file | wc -l', (error, stdout, stderr) => {
  if (error) {
    console.error(`exec error: ${error}`);
    return;
  }
  console.log(`stdout: ${stdout}`);
  console.error(`stderr: ${stderr}`);
});
```

```mjs
import { exec } from 'node:child_process';
exec('cat *.js missing_file | wc -l', (error, stdout, stderr) => {
  if (error) {
    console.error(`exec error: ${error}`);
    return;
  }
  console.log(`stdout: ${stdout}`);
  console.error(`stderr: ${stderr}`);
});
```

```cjs
const util = require('node:util');
const exec = util.promisify(require('node:child_process').exec);

async function lsExample() {
  const { stdout, stderr } = await exec('ls');
  console.log('stdout:', stdout);
  console.error('stderr:', stderr);
}
lsExample();
```

```mjs
import { promisify } from 'node:util';
import child_process from 'node:child_process';
const exec = promisify(child_process.exec);

async function lsExample() {
  const { stdout, stderr } = await exec('ls');
  console.log('stdout:', stdout);
  console.error('stderr:', stderr);
}
lsExample();
```

```cjs
const { exec } = require('node:child_process');
const controller = new AbortController();
const { signal } = controller;
const child = exec('grep ssh', { signal }, (error) => {
  console.error(error); // an AbortError
});
controller.abort();
```

```mjs
import { exec } from 'node:child_process';
const controller = new AbortController();
const { signal } = controller;
const child = exec('grep ssh', { signal }, (error) => {
  console.error(error); // an AbortError
});
controller.abort();
```

### Response Example
On success, callback receives (null, stdout, stderr). On error, callback receives an Error object with code, signal, and timedOut properties, along with stdout and stderr.
```

--------------------------------

### child_process.spawn(command[, args][, options])

Source: https://github.com/nodejs/node/blob/main/doc/api/child_process.md

Spawns a new process using the given command with optional arguments and options. Returns a ChildProcess instance that provides streams for stdin, stdout, and stderr, and emits events such as 'close' and 'error'. The method is used to execute external commands and interact with them programmatically.

```APIDOC
## child_process.spawn(command[, args][, options])

### Description
Spawns a new process using the given command with optional arguments and options. Returns a ChildProcess instance that provides streams for stdin, stdout, and stderr, and emits events such as 'close' and 'error'. The method is used to execute external commands and interact with them programmatically.

### Method
spawn

### Endpoint
child_process.spawn(command[, args][, options])

### Parameters
- **command** (string) - Required - The command to run.
- **args** (string[]) - Optional - List of string arguments.
- **options** (object) - Optional - Options object.
  - **signal** (AbortSignal) - Optional - An AbortSignal that can be used to abort the child process.

### Response
Returns a ChildProcess instance.

### Request Example
```cjs
const { spawn } = require('node:child_process');
const ps = spawn('ps', ['ax']);
const grep = spawn('grep', ['ssh']);

ps.stdout.on('data', (data) => {
  grep.stdin.write(data);
});

ps.stderr.on('data', (data) => {
  console.error(`ps stderr: ${data}`);
});

ps.on('close', (code) => {
  if (code !== 0) {
    console.log(`ps process exited with code ${code}`);
  }
  grep.stdin.end();
});

grep.stdout.on('data', (data) => {
  console.log(data.toString());
});

grep.stderr.on('data', (data) => {
  console.error(`grep stderr: ${data}`);
});

grep.on('close', (code) => {
  if (code !== 0) {
    console.log(`grep process exited with code ${code}`);
  }
});
```

```mjs
import { spawn } from 'node:child_process';
const ps = spawn('ps', ['ax']);
const grep = spawn('grep', ['ssh']);

ps.stdout.on('data', (data) => {
  grep.stdin.write(data);
});

ps.stderr.on('data', (data) => {
  console.error(`ps stderr: ${data}`);
});

ps.on('close', (code) => {
  if (code !== 0) {
    console.log(`ps process exited with code ${code}`);
  }
  grep.stdin.end();
});

grep.stdout.on('data', (data) => {
  console.log(data.toString());
});

grep.stderr.on('data', (data) => {
  console.error(`grep stderr: ${data}`);
});

grep.on('close', (code) => {
  if (code !== 0) {
    console.log(`grep process exited with code ${code}`);
  }
});
```

Example of checking for failed `spawn`:

```cjs
const { spawn } = require('node:child_process');
const subprocess = spawn('bad_command');

subprocess.on('error', (err) => {
  console.error('Failed to start subprocess.');
});
```

```mjs
import { spawn } from 'node:child_process';
const subprocess = spawn('bad_command');

subprocess.on('error', (err) => {
  console.error('Failed to start subprocess.');
});
```

If the `signal` option is enabled, calling `.abort()` on the corresponding `AbortController` is similar to calling `.kill()` on the child process except the error passed to the callback will be an `AbortError`:

```cjs
const { spawn } = require('node:child_process');
const controller = new AbortController();
const { signal } = controller;
const grep = spawn('grep', ['ssh'], { signal });
grep.on('error', (err) => {
  // This will be called with err being an AbortError if the controller aborts
});
controller.abort(); // Stops the child process
```

```mjs
import { spawn } from 'node:child_process';
const controller = new AbortController();
const { signal } = controller;
const grep = spawn('grep', ['ssh'], { signal });
grep.on('error', (err) => {
  // This will be called with err being an AbortError if the controller aborts
});
controller.abort(); // Stops the child process
```
```

--------------------------------

### spawn() options: no shell by default, timeout, and stdout stream example

Source: https://github.com/nodejs/node/blob/main/doc/api/child_process.md

The child_process.spawn() options list documents `shell` defaulting to `false` (no shell, i.e. the command is executed directly with the given args) and the `timeout` option (maximum run time in ms, kills with `killSignal`), followed by the canonical example that streams a spawned command's stdout via the `'data'` event.

```markdown
  * `shell` {boolean|string} If `true`, runs `command` inside of a shell. Uses
    `'/bin/sh'` on Unix, and `process.env.ComSpec` on Windows. A different
    shell can be specified as a string. See [Shell requirements][] and
    [Default Windows shell][]. **Default:** `false` (no shell).
  * `windowsVerbatimArguments` {boolean} No quoting or escaping of arguments is
    done on Windows. Ignored on Unix. This is set to `true` automatically
    when `shell` is specified and is CMD. **Default:** `false`.
  * `windowsHide` {boolean} Hide the subprocess console window that would
    normally be created on Windows systems. **Default:** `false`.
  * `signal` {AbortSignal} allows aborting the child process using an
    AbortSignal.
  * `timeout` {number} In milliseconds the maximum amount of time the process
    is allowed to run. **Default:** `undefined`.
  * `killSignal` {string|integer} The signal value to be used when the spawned
    process will be killed by timeout or abort signal. **Default:** `'SIGTERM'`.
// ...
```cjs
const { spawn } = require('node:child_process');
const ls = spawn('ls', ['-lh', '/usr']);

ls.stdout.on('data', (data) => {
  console.log(`stdout: ${data}`);
});
```

--------------------------------

### Spawn a child process with child_process.spawn() in CommonJS

Source: https://github.com/nodejs/node/blob/main/doc/api/child_process.md

Use `child_process.spawn()` to asynchronously spawn a subprocess without blocking the event loop. The example spawns `ls -lh /usr` and logs stdout, stderr, and the exit code. Requires the `node:child_process` module.

```cjs
const { spawn } = require('node:child_process');
const ls = spawn('ls', ['-lh', '/usr']);

ls.stdout.on('data', (data) => {
  console.log(`stdout: ${data}`);
});

ls.stderr.on('data', (data) => {
  console.error(`stderr: ${data}`);
});

ls.on('close', (code) => {
  console.log(`child process exited with code ${code}`);
});
```

--------------------------------

### child_process.spawn()

Source: https://github.com/nodejs/node/blob/main/doc/api/child_process.md

Spawns a subprocess asynchronously without blocking the Node.js event loop. Provides pipes for stdin, stdout, and stderr by default. Command lookup uses options.env.PATH if provided, otherwise process.env.PATH.

```APIDOC
## child_process.spawn()

### Description
Spawns a subprocess asynchronously without blocking the Node.js event loop. Provides pipes for stdin, stdout, and stderr by default. Command lookup uses options.env.PATH if provided, otherwise process.env.PATH.

### Method
Function

### Parameters
- **command** (string) - Required - The command to run.
- **args** (string[]) - Optional - List of string arguments.
- **options** (object) - Optional - Options for spawning the process.

### Request Example
```cjs
const { spawn } = require('node:child_process');
const ls = spawn('ls', ['-lh', '/usr']);

ls.stdout.on('data', (data) => {
  console.log(`stdout: ${data}`);
});

ls.stderr.on('data', (data) => {
  console.error(`stderr: ${data}`);
});

ls.on('close', (code) => {
  console.log(`child process exited with code ${code}`);
});
```

```mjs
import { spawn } from 'node:child_process';
import { once } from 'node:events';
const ls = spawn('ls', ['-lh', '/usr']);

ls.stdout.on('data', (data) => {
  console.log(`stdout: ${data}`);
});

ls.stderr.on('data', (data) => {
  console.error(`stderr: ${data}`);
});

const [code] = await once(ls, 'close');
console.log(`child process exited with code ${code}`);
```
```
