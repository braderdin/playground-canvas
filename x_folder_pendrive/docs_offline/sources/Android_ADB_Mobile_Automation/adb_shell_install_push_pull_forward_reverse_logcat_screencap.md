# adb — shell install push pull forward reverse logcat screencap

- Category: Android_ADB_Mobile_Automation
- Library ID: /jefflirion/adb_shell
- Source: Context7 MCP

### pull(device_path, local_path, progress_callback=None, transport_timeout_s=None, read_timeout_s=10.0)

Source: https://github.com/jefflirion/adb_shell/blob/master/docs/source/adb_shell.adb_device.rst

Pulls a file from the device to a local path or BytesIO stream, with optional progress callback.

```APIDOC
## pull(device_path, local_path, progress_callback=None, transport_timeout_s=None, read_timeout_s=10.0)

### Description
Pull a file from the device.

### Method
pull

### Parameters
- **device_path** (str) - Required - The file on the device that will be pulled.
- **local_path** (str, BytesIO) - Required - The path or BytesIO stream where the file will be downloaded.
- **progress_callback** (function, None) - Optional - Callback method that accepts device_path, bytes_written, and total_bytes.
- **transport_timeout_s** (float, None) - Optional - Expected timeout for any part of the pull.
- **read_timeout_s** (float) - Required - The total time in seconds to wait for a b'CLSE' or b'OKAY' command in _AdbIOManager.read().
```

--------------------------------

### push(local_path, device_path, st_mode=33272, mtime=0, progress_callback=None, transport_timeout_s=None, read_timeout_s=10.0)

Source: https://github.com/jefflirion/adb_shell/blob/master/docs/source/adb_shell.adb_device.rst

Pushes a file or directory from the local machine to the device. Supports both file paths and BytesIO streams, with options for setting file permissions, modification time, and progress tracking.

```APIDOC
## push(local_path, device_path, st_mode=33272, mtime=0, progress_callback=None, transport_timeout_s=None, read_timeout_s=10.0)

### Description
Push a file or directory to the device.

### Method
push

### Parameters
- **local_path** (str, BytesIO) - Required - A filename, directory, or BytesIO stream to push to the device
- **device_path** (str) - Required - Destination on the device to write to.
- **st_mode** (int) - Optional - Stat mode for `local_path`
- **mtime** (int) - Optional - Modification time to set on the file.
- **progress_callback** (function, None) - Optional - Callback method that accepts `device_path`, `bytes_written`, and `total_bytes`
- **transport_timeout_s** (float, None) - Optional - Expected timeout for any part of the push.
- **read_timeout_s** (float) - Optional - The total time in seconds to wait for a `b'CLSE'` or `b'OKAY'` command in [`_AdbIOManager.read()`](#adb_shell.adb_device._AdbIOManager.read)

### Returns
None
```

--------------------------------

### adb_shell.adb_device_async

Source: https://github.com/jefflirion/adb_shell/blob/master/docs/source/adb_shell.adb_device_async.rst

#### *async* pull(device_path, local_path, progress_callback=None, transport_timeout_s=None, read_timeout_s=10.0)

Pull a file from the device.

* **Parameters:**
  * **device_path** (*str*) – The file on the device that will be pulled
  * **local_path** (*str* *,* *BytesIO*) – The path or BytesIO stream where the file will be downloaded
  * **progress_callback** (*function* *,* *None*) – Callback method that accepts `device_path`, `bytes_written`, and `total_bytes`
  * **transport_timeout_s** (*float* *,* *None*) – Expected timeout for any part of the pull.
  * **read_timeout_s** (*float*) – The total time in seconds to wait for a `b'CLSE'` or `b'OKAY'` command in [`_AdbIOManagerAsync.read()`](#adb_shell.adb_device_async._AdbIOManagerAsync.read)

--------------------------------

### AdbDevice.pull()

Source: https://github.com/jefflirion/adb_shell/blob/master/docs/source/adb_shell.adb_device.rst

Pulls a file from the device to the local filesystem.

```APIDOC
## AdbDevice.pull()

### Description
Pulls a file from the device to the local filesystem.
```

--------------------------------

### AdbDevice.push()

Source: https://github.com/jefflirion/adb_shell/blob/master/docs/source/adb_shell.adb_device.rst

Pushes a local file to the device.

```APIDOC
## AdbDevice.push()

### Description
Pushes a local file to the device.
```
