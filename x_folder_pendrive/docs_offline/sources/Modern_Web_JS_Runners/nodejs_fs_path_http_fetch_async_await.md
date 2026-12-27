# nodejs — fs path http fetch async await

- Category: Modern_Web_JS_Runners
- Library ID: /nodejs/node
- Source: Context7 MCP

### Reading a file relative to the current ES module (node:fs/promises readFile + new URL + import.meta.url)

Source: https://github.com/nodejs/node/blob/main/doc/api/fs.md

Official example from the fs docs (doc/api/fs.md): an ES module imports readFile from node:fs/promises and builds the path with new URL('./package.json', import.meta.url) so the file is resolved relative to the running module, then awaits readFile with an encoding. This directly covers 'node:fs/promises readFile new URL relative import.meta.url'.

```javascript
import { readFile } from 'node:fs/promises';
try {
  const filePath = new URL('./package.json', import.meta.url);
  const contents = await readFile(filePath, { encoding: 'utf8' });
  console.log(contents);
} catch (err) {
  console.error(err.message);
}
```

--------------------------------

### fsPromises.opendir(path[, options])

Source: https://github.com/nodejs/node/blob/main/doc/api/fs.md

Asynchronously opens a directory for iterative scanning, returning a Promise that fulfills with an fs.Dir object. The Dir object provides methods for reading and cleaning up the directory, and can be used with async iteration to process directory entries.

```APIDOC
## fsPromises.opendir(path[, options])

### Description
Asynchronously open a directory for iterative scanning. See the POSIX opendir(3) documentation for more detail. Creates an fs.Dir, which contains all further functions for reading from and cleaning up the directory. The `encoding` option sets the encoding for the `path` while opening the directory and subsequent read operations.

### Method
fsPromises.opendir

### Endpoint
fsPromises.opendir(path[, options])

### Parameters
- **path** (string|Buffer|URL) - Required - The directory path to open.
- **options** (Object) - Optional - Configuration options.
  - **encoding** (string|null) - Optional - Default: 'utf8'. The encoding for the path and subsequent read operations.
  - **bufferSize** (number) - Optional - Default: 32. Number of directory entries that are buffered internally when reading from the directory. Higher values lead to better performance but higher memory usage.
  - **recursive** (boolean) - Optional - Default: false. If true, the resolved Dir will be an AsyncIterable containing all sub files and directories.

### Returns
- **Promise** - Fulfills with an fs.Dir object.

### Request Example
```mjs
import { opendir } from 'node:fs/promises';

try {
  const dir = await opendir('./');
  for await (const dirent of dir)
    console.log(dirent.name);
} catch (err) {
  console.error(err);
}
```

### Response Example
When using the async iterator, the fs.Dir object will be automatically closed after the iterator exits.
```

--------------------------------

### fs/promises readFile — async file reads

Source: https://github.com/nodejs/node/blob/main/lib/internal/fs/promises.js

The promise-based readFile implementation: an async function that resolves with the file contents (Buffer, or a string when an encoding option is given), so files discovered during traversal can be read with await without blocking the event loop.

```javascript
async function readFile(path, options) {
  const h = vfsState.handlers;
  if (h !== null) {
    checkAborted(options?.signal);
    const result = h.readFile(path, options);
    if (result !== undefined) return result;
  }
  options = getOptions(options, { flag: 'r' });
  validateReadFileBufferOptions(options);
  const flag = options.flag || 'r';

  if (path instanceof FileHandle)
    return readFileHandle(path, options);

  checkAborted(options.signal);

  if (options.buffer === undefined && vfsState.handlers === null) {
    // Open + fstat + read + close in one thread pool round trip for regular
    // files of up to one chunk; larger and non-regular files (size 0) come
    // back as an open fd + size and are read by readFileHandle() as before.
    path = getValidatedPath(path);
    const flagsNumber = stringToFlags(flag);
    let result;
    try {
      result = await readFileInOneRoundTrip(path, flagsNumber);
    } catch (err) {
      ErrorCaptureStackTrace(err);
      throw err;
    }
    const { 0: buffer, 1: fd, 2: size } = result;
    if (fd === -1) {
      checkAborted(options.signal);  // An abort during the read still wins.
      return options.encoding ? buffer.toString(options.encoding) : buffer;
    }
    const filehandle = new FileHandle(new binding.FileHandle(fd));
    return handleFdClose(readFileHandle(filehandle, options, size), filehandle.close);
  }

  const fd = await open(path, flag, 0o666);
  return handleFdClose(readFileHandle(fd, options), fd.close);
}
```

--------------------------------

### Async iteration over an http.IncomingMessage

Source: https://github.com/nodejs/node/blob/main/test/parallel/test-http-client-abort-completed-keepalive.js

Test code demonstrating that an http.IncomingMessage (here the client-side response 'res', which is the same Readable class used for the server-side 'req') supports async iteration with for await...of, reading body chunks and ending when the stream is done.

```javascript
    for await (const chunk of res) {
      assert.strictEqual(chunk.length, 1);
      assert.strictEqual(res.complete, true);
      assert.strictEqual(req.writableFinished, true);
      controller.abort(new Error('stop reading'));
      break;
    }
```

--------------------------------

### Set global origin with setGlobalOrigin

Source: https://github.com/nodejs/node/blob/main/deps/undici/src/README.md

Sets the global origin used in fetch. After setting, relative paths in fetch are resolved against this origin.

```javascript
setGlobalOrigin('http://localhost:3000')

const response = await fetch('/api/ping')

console.log(response.url) // http://localhost:3000/api/ping
```
