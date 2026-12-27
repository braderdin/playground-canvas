# asyncssh — connect run sftp upload download key auth

- Category: Network_WebSockets_Security
- Library ID: /ronf/asyncssh
- Source: Context7 MCP

### SFTP client download file

Source: https://github.com/ronf/asyncssh/blob/develop/docs/index.rst

Starts an SFTP client and downloads a file. Uses asyncssh.connect and start_sftp_client. Exits with 'SFTP operation failed' on OSError or asyncssh.Error.

```python3
import asyncio, asyncssh, sys

async def run_client() -> None:
    async with asyncssh.connect('localhost') as conn:
        async with conn.start_sftp_client() as sftp:
            await sftp.get('example.txt')

try:
    asyncio.run(run_client())
except (OSError, asyncssh.Error) as exc:
    sys.exit('SFTP operation failed: ' + str(exc))
```

--------------------------------

### SFTP client

Source: https://github.com/ronf/asyncssh/blob/develop/docs/index.rst

AsyncSSH also provides SFTP support. The following code shows an example
of starting an SFTP client and requesting the download of a file:

> ```python3
> import asyncio, asyncssh, sys

> async def run_client() -> None:
>     async with asyncssh.connect('localhost') as conn:
>         async with conn.start_sftp_client() as sftp:
>             await sftp.get('example.txt')

> try:
>     asyncio.run(run_client())
> except (OSError, asyncssh.Error) as exc:
>     sys.exit('SFTP operation failed: ' + str(exc))
> ```

To recursively download a directory, preserving access and modification
times and permissions on the files, the preserve and recurse arguments
can be included:

> ```python3
> await sftp.get('example_dir', preserve=True, recurse=True)
> ```

Wild card pattern matching is supported by the `mget`,
`mput`, and `mcopy` methods.
The following downloads all files with extension “txt”:

> ```python3
> await sftp.mget('*.txt')
> ```

See the `SFTPClient` documentation for the full list of available
actions.

--------------------------------

### SFTP recursive download with preserve and recurse

Source: https://github.com/ronf/asyncssh/blob/develop/docs/index.rst

Downloads a directory recursively while preserving access and modification times and permissions. Requires the preserve and recurse arguments.

```python3
await sftp.get('example_dir', preserve=True, recurse=True)
```

--------------------------------

### SCP upload file to remote

Source: https://github.com/ronf/asyncssh/blob/develop/docs/index.rst

Uploads a file to a remote system by specifying host information for the destination instead of the source.

```python3
await asyncssh.scp('example.txt', 'localhost:')
```

--------------------------------

### SFTP Client - Wildcard Download (mget)

Source: https://github.com/ronf/asyncssh/blob/develop/docs/index.rst

Downloads multiple files matching a wildcard pattern using the mget method.

```APIDOC
### Description
Downloads multiple files matching a wildcard pattern using the mget method.

### Method
SFTPClient.mget()

### Parameters
#### Arguments
- **patterns** (str or list) - Required - Wildcard pattern(s) for remote files to download.

### Request Example
```python3
await sftp.mget('*.txt')
```
```
