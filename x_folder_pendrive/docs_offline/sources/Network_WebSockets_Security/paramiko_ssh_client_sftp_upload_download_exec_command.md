# paramiko — ssh client sftp upload download exec_command

- Category: Network_WebSockets_Security
- Library ID: /paramiko/paramiko
- Source: Context7 MCP

### exec_command and open_sftp

Source: https://github.com/paramiko/paramiko/blob/main/paramiko/client.py

`exec_command` opens a session channel on the connected transport, executes the command, and returns (stdin, stdout, stderr) file-like objects. `open_sftp` opens an SFTP subsystem session and returns an `.SFTPClient`, which is the object that provides the `get(remotepath, localpath)` and `put(localpath, remotepath)` transfer methods (their bodies live in paramiko/sftp_client.py, with `put` delegating to `putfo` and `get` to `getfo`).

```python
    def exec_command(
        self,
        command,
        bufsize=-1,
        timeout=None,
        get_pty=False,
        environment=None,
    ):
        """
        Execute a command on the SSH server.  A new `.Channel` is opened and
        the requested command is executed.  The command's input and output
        streams are returned as Python ``file``-like objects representing
        stdin, stdout, and stderr.

        :param str command: the command to execute
        :param int bufsize:
            interpreted the same way as by the built-in ``file()`` function in
            Python
        :param int timeout:
            set command's channel timeout. See `.Channel.settimeout`
        :param bool get_pty:
            Request a pseudo-terminal from the server (default ``False``).
            See `.Channel.get_pty`
        :param dict environment:
            a dict of shell environment variables, to be merged into the
            default environment that the remote command executes within.

            .. warning::
                Servers may silently reject some environment variables; see the
                warning in `.Channel.set_environment_variable` for details.

        :return:
            the stdin, stdout, and stderr of the executing command, as a
            3-tuple

        :raises: `.SSHException` -- if the server fails to execute the command

        .. versionchanged:: 1.10
            Added the ``get_pty`` kwarg.
        """
        chan = self._transport.open_session(timeout=timeout)
        if get_pty:
            chan.get_pty()
        chan.settimeout(timeout)
        if environment:
            chan.update_environment(environment)
        chan.exec_command(command)
        stdin = chan.makefile_stdin("wb", bufsize)
        stdout = chan.makefile("r", bufsize)
        stderr = chan.makefile_stderr("r", bufsize)
        return stdin, stdout, stderr
# ...
    def open_sftp(self):
        """
        Open an SFTP session on the SSH server.

        :return: a new `.SFTPClient` session object
        """
        return self._transport.open_sftp_client()
```

--------------------------------

### SFTPClient.put() copies a local file to the server with the confirm option

Source: https://github.com/paramiko/paramiko/blob/main/paramiko/sftp_client.py

Copies localpath to remotepath over SFTP; the confirm=True parameter (the default) makes it stat() the remote file afterwards to confirm the size, and the method returns an SFTPAttributes object.

```python
    def put(self, localpath, remotepath, callback=None, confirm=True):
        """
        Copy a local file (``localpath``) to the SFTP server as ``remotepath``.
        Any exception raised by operations will be passed through.  This
        method is primarily provided as a convenience.

        The SFTP operations use pipelining for speed.

        :param str localpath: the local file to copy
        :param str remotepath: the destination path on the SFTP server. Note
            that the filename should be included. Only specifying a directory
            may result in an error.
        :param callable callback:
            optional callback function (form: ``func(int, int)``) that accepts
            the bytes transferred so far and the total bytes to be transferred
        :param bool confirm:
            whether to do a stat() on the file afterwards to confirm the file
            size

        :return: an `.SFTPAttributes` object containing attributes about the
            given file

        .. versionadded:: 1.4
        .. versionchanged:: 1.7.4
            ``callback`` and rich attribute return value added.
        .. versionchanged:: 1.7.7
            ``confirm`` param added.
        """
        file_size = os.stat(localpath).st_size
        with open(localpath, "rb") as fl:
            return self.putfo(fl, remotepath, file_size, callback, confirm)
```

--------------------------------

### SFTPClient.get: download remote file to a local file and check its size

Source: https://github.com/paramiko/paramiko/blob/main/paramiko/sftp_client.py

SSHClient.open_sftp() returns an SFTPClient; SFTPClient.get(remotepath, localpath) copies a remote file to a local file. getfo (used internally, and usable directly with an open file object) returns the number of bytes written, and get then verifies the downloaded size via os.stat(localpath), raising IOError on a size mismatch.

```python
    def get(
        self,
        remotepath,
        localpath,
        callback=None,
        prefetch=True,
        max_concurrent_prefetch_requests=None,
    ):
        """
        Copy a remote file (``remotepath``) from the SFTP server to the local
        host as ``localpath``.  Any exception raised by operations will be
        passed through.  This method is primarily provided as a convenience.

        :param str remotepath: the remote file to copy
        :param str localpath: the destination path on the local host
        :param callable callback:
            optional callback function (form: ``func(int, int)``) that accepts
            the bytes transferred so far and the total bytes to be transferred
        :param bool prefetch:
            controls whether prefetching is performed (default: True)
        :param int max_concurrent_prefetch_requests:
            The maximum number of concurrent read requests to prefetch.
            When this is ``None`` (the default), do not limit the number of
            concurrent prefetch requests. Note: OpenSSH's sftp internally
            imposes a limit of 64 concurrent requests, while Paramiko imposes
            no limit by default; consider setting a limit if a file can be
            successfully received with sftp but hangs with Paramiko.

        .. versionadded:: 1.4
        .. versionchanged:: 1.7.4
            Added the ``callback`` param
        .. versionchanged:: 2.8
            Added the ``prefetch`` keyword argument.
        .. versionchanged:: 3.3
            Added ``max_concurrent_prefetch_requests``.
        """
        with open(localpath, "wb") as fl:
            size = self.getfo(
                remotepath,
                fl,
                callback,
                prefetch,
                max_concurrent_prefetch_requests,
            )
        s = os.stat(localpath)
        if s.st_size != size:
            raise IOError(
                "size mismatch in get!  {} != {}".format(s.st_size, size)
            )
```

--------------------------------

### SSHClient.exec_command: run commands over a channel with timeout and buffered streams

Source: https://github.com/paramiko/paramiko/blob/main/paramiko/client.py

Opens a session Channel on the transport, applies the optional channel timeout and PTY/environment settings, executes the command via the channel, and returns bounded, file-like stdin/stdout/stderr streams whose buffering is controlled by bufsize. This directly answers how exec_command maps to an SSH channel and returns bounded-line-readable streams.

```python
    def exec_command(
        self,
        command,
        bufsize=-1,
        timeout=None,
        get_pty=False,
        environment=None,
    ):
        # ...
        chan = self._transport.open_session(timeout=timeout)
        if get_pty:
            chan.get_pty()
        chan.settimeout(timeout)
        if environment:
            chan.update_environment(environment)
        chan.exec_command(command)
        stdin = chan.makefile_stdin("wb", bufsize)
        stdout = chan.makefile("r", bufsize)
        stderr = chan.makefile_stderr("r", bufsize)
        return stdin, stdout, stderr
```

--------------------------------

### SFTP put and get_channel().settimeout()

Source: https://github.com/paramiko/paramiko/blob/main/paramiko/sftp_client.py

SFTPClient.get_channel() returns the underlying Channel of the SFTP session specifically so a timeout can be set on it (e.g. sftp.get_channel().settimeout(...)), which bounds blocking SFTP operations such as put().

```python
    def get_channel(self):
        """
        Return the underlying `.Channel` object for this SFTP session.  This
        might be useful for doing things like setting a timeout on the channel.

        .. versionadded:: 1.7.1
        """
        return self.sock
# ...
    def put(self, localpath, remotepath, callback=None, confirm=True):
        """
        Copy a local file (``localpath``) to the SFTP server as ``remotepath``.
        Any exception raised by operations will be passed through.  This
        method is primarily provided as a convenience.

        The SFTP operations use pipelining for speed.

        :param str localpath: the local file to copy
        :param str remotepath: the destination path on the SFTP server. Note
            that the filename should be included. Only specifying a directory
            may result in an error.
        :param callable callback:
            optional callback function (form: ``func(int, int)``) that accepts
            the bytes transferred so far and the total bytes to be transferred
        :param bool confirm:
            whether to do a stat() on the file afterwards to confirm the file
            size

        :return: an `.SFTPAttributes` object containing attributes about the
            given file
# ...
        """
        file_size = os.stat(localpath).st_size
        with open(localpath, "rb") as fl:
            return self.putfo(fl, remotepath, file_size, callback, confirm)
```
