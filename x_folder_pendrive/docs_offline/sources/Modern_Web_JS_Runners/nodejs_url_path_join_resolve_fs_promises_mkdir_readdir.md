# nodejs — url path join resolve fs promises mkdir readdir

- Category: Modern_Web_JS_Runners
- Library ID: /nodejs/node
- Source: Context7 MCP

### fsPromises.mkdir(path[, options])

Source: https://github.com/nodejs/node/blob/main/doc/api/fs.md

Asynchronously creates a directory. The optional options argument can specify mode and recursive behavior. Returns a Promise that fulfills with undefined if recursive is false, or the first directory path created if recursive is true.

```APIDOC
## fsPromises.mkdir(path[, options])

### Description
Asynchronously creates a directory. The optional options argument can specify mode and recursive behavior. Returns a Promise that fulfills with undefined if recursive is false, or the first directory path created if recursive is true.

### Method
fsPromises.mkdir

### Endpoint
fsPromises.mkdir(path[, options])

### Parameters
- **path** (string|Buffer|URL) - Required - The directory path to create.
- **options** (Object|integer) - Optional - Can be an integer specifying mode, or an object with mode and recursive properties.
  - **recursive** (boolean) - Optional - Whether to create parent directories. Default: false.
  - **mode** (string|integer) - Optional - Not supported on Windows. Default: 0o777.

### Response
- **Promise** - Upon success, fulfills with undefined if recursive is false, or the first directory path created if recursive is true.

### Request Example
```mjs
import { mkdir } from 'node:fs/promises';

try {
  const projectFolder = new URL('./test/project/', import.meta.url);
  const createDir = await mkdir(projectFolder, { recursive: true });

  console.log(`created ${createDir}`);
} catch (err) {
  console.error(err.message);
}
```

```cjs
const { mkdir } = require('node:fs/promises');
const { join } = require('node:path');

async function makeDirectory() {
  const projectFolder = join(__dirname, 'test', 'project');
  const dirCreation = await mkdir(projectFolder, { recursive: true });

  console.log(dirCreation);
  return dirCreation;
}

makeDirectory().catch(console.error);
```
```

--------------------------------

### fsPromises.readdir(path[, options])

Source: https://github.com/nodejs/node/blob/main/doc/api/fs.md

Reads the contents of a directory and returns a Promise that fulfills with an array of the names of the files in the directory, excluding '.' and '..'. The optional options argument can specify encoding or return fs.Dirent objects when withFileTypes is true.

```APIDOC
## fsPromises.readdir(path[, options])

### Description
Reads the contents of a directory. The optional `options` argument can be a string specifying an encoding, or an object with an `encoding` property specifying the character encoding to use for the filenames. If the `encoding` is set to `'buffer'`, the filenames returned will be passed as Buffer objects. If `options.withFileTypes` is set to `true`, the returned array will contain fs.Dirent objects.

### Method
fsPromises.readdir

### Endpoint
fsPromises.readdir(path[, options])

### Parameters
- **path** (string|Buffer|URL) - Required - The directory path to read.
- **options** (string|Object) - Optional - If a string, specifies the encoding. If an object, can contain:
  - **encoding** (string) - Optional - Default: 'utf8'. The character encoding to use for filenames.
  - **withFileTypes** (boolean) - Optional - Default: false. If true, the returned array will contain fs.Dirent objects.
  - **recursive** (boolean) - Optional - Default: false. If true, reads the contents of a directory recursively. In recursive mode, it will list all files, sub files, and directories.

### Returns
- **Promise** - Fulfills with an array of the names of the files in the directory excluding '.' and '..'.

### Request Example
```mjs
import { readdir } from 'node:fs/promises';

try {
  const files = await readdir(path);
  for (const file of files)
    console.log(file);
} catch (err) {
  console.error(err);
}
```
```

--------------------------------

### Joining path segments with path.join()

Source: https://github.com/nodejs/node/blob/main/doc/api/path.md

Joins path segments using the platform-specific delimiter and normalizes the resulting path. Throws a TypeError if any provided segment is not a string.

```javascript
path.join('/foo', 'bar', 'baz/asdf', 'quux', '..');
// Returns: '/foo/bar/baz/asdf'

path.join('foo', {}, 'bar');
// Throws 'TypeError: Path must be a string. Received {}'
```

--------------------------------

### fsPromises.readdir(path[, options])

Source: https://github.com/nodejs/node/blob/main/doc/api/fs.md

* `path` {string|Buffer|URL}
* `options` {string|Object}
  * `encoding` {string} **Default:** `'utf8'`
  * `withFileTypes` {boolean} **Default:** `false`
  * `recursive` {boolean} If `true`, reads the contents of a directory
    recursively. In recursive mode, it will list all files, sub files, and
    directories. **Default:** `false`.
* Returns: {Promise}  Fulfills with an array of the names of the files in
  the directory excluding `'.'` and `'..'`.

Reads the contents of a directory.

The optional `options` argument can be a string specifying an encoding, or an
object with an `encoding` property specifying the character encoding to use for
the filenames. If the `encoding` is set to `'buffer'`, the filenames returned
will be passed as {Buffer} objects.

If `options.withFileTypes` is set to `true`, the returned array will contain
{fs.Dirent} objects.

--------------------------------

### Create a directory recursively with fsPromises.mkdir (ESM)

Source: https://github.com/nodejs/node/blob/main/doc/api/fs.md

Use `fsPromises.mkdir` with `recursive: true` to create a directory and any missing parent directories. The promise resolves with the first directory path created. The example uses an ESM import and a `URL` for the path.

```mjs
import { mkdir } from 'node:fs/promises';

try {
  const projectFolder = new URL('./test/project/', import.meta.url);
  const createDir = await mkdir(projectFolder, { recursive: true });

  console.log(`created ${createDir}`);
} catch (err) {
  console.error(err.message);
}
```
