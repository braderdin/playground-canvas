# wsl — systemd networking interop

- Category: WSL2_Hardware_Systemd_NVENC
- Library ID: /microsoft/wsl
- Source: Context7 MCP

### Systemd > Additional systemd configuration

Source: https://github.com/microsoft/wsl/blob/master/doc/docs/technical-documentation/systemd.md

To improve compatibility with systemd, WSL creates various systemd configuration files during boot (under `/run`). These configurations files are used to:

- Protect the WSL [binfmt interpreter](interop.md) from being deleted by `systemd-binfmt.service`
- Protect the X11 socket from being deleted by `systemd-tmpfiles-setup.service`

--------------------------------

### Running Windows executables from Linux > Connecting to interop servers

Source: https://github.com/microsoft/wsl/blob/master/doc/docs/technical-documentation/interop.md

When the user tries to execute a Windows process, the kernel will launch `/init` with the Windows process's command line as arguments. 

To start a new Windows process `/init` needs to connect to an interop server. Interop servers are special Linux processes that act as bridges between Linux and Windows. They maintain secure communication channels (through hvsocket connections) with Windows processes ([wsl.exe](wsl.exe.md) or [wslhost.exe](wslhost.exe.md)) to launch Windows executables.

Inside Linux, each [session leader](session-leader.md), and each instance of [init](init.md) has an associated interop server, which is serving via an unix socket under `/run/WSL`.

`/init` uses the `$WSL_INTEROP` environment variable to know which server to connect to. If the variable is not set, `/init` will try to connect to `/run/WSL/${pid}_interop`, with its own PID. If that doesn't work, `/init` will try its parent's pid, and then will continue to go up the chain until it reached [init](init.md).

Once connected `/init` sends a `LxInitMessageCreateProcess` (WSL1) or a `LxInitMessageCreateProcessUtilityVm` (WSL2), which then forwards that message to the associated Windows process, which will launch the requested command and relay its output to `/init`. 

See `src/linux/init/binfmt.cpp`

--------------------------------

### Running Windows executables from Linux

Source: https://github.com/microsoft/wsl/blob/master/doc/docs/technical-documentation/interop.md

The ability to launch Windows processes from Linux is controlled by 2 different levels of settings: 

- The `HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\LxssManager\DistributionFlags` registry value, which controls the settings for all Windows users (setting the lowest significance bit disables interop)
- The `[interop]` section in [/etc/wsl.conf](https://learn.microsoft.com/windows/wsl/wsl-config#wslconf), which controls the setting for a given WSL distribution.

--------------------------------

### Init > Distribution initialization

Source: https://github.com/microsoft/wsl/blob/master/doc/docs/technical-documentation/init.md

Once started, the `init` process performs various initialization tasks such as:

- Mounting `/proc`, `/sys` and `/dev`
- Configuring cgroups
- Registering the binfmt interpreter (see [interop](interop.md))
- Parsing [/etc/wsl.conf](https://learn.microsoft.com/windows/wsl/wsl-config)
- Starting systemd (see [systemd](systemd.md))
- Mounting `drvfs` drives (See [drvfs](drvfs.md))
- Configuring `wslg` (see [wslg](https://github.com/microsoft/wslg))

--------------------------------

### Windows PATH appending gated by the [interop] appendWindowsPath setting

Source: https://github.com/microsoft/wsl/blob/master/src/linux/init/config.cpp

ConfigAppendNtPath is what appends the translated Windows PATH entries to the new process's $PATH. It is only invoked when Config.InteropAppendWindowsPath is true, which is set from the [interop] appendWindowsPath key in /etc/wsl.conf (WslDistributionConfig.cpp maps the "interop.appendWindowsPath" option to InteropAppendWindowsPath). The comment documents that individual path elements that fail to translate are silently skipped, which is the behavior implemented in UtilTranslatePathList above.

```cpp
void ConfigAppendNtPath(EnvironmentBlock& Environment, char* NtPath)

/*++

Routine Description:

    This routine updates the $PATH variable of the provided environment block.

Arguments:

    Environment - Supplies the environment block to update.

    NtPath - Supplies a semicolon-separated list of NT paths to translate and
        append to the $PATH variable. If no $PATH variable exists, one is
        created.

Return Value:

    None.

--*/

try
{
    auto TranslatedPath = UtilTranslatePathList(NtPath, true);
    if (!TranslatedPath.has_value())
    {
        return;
    }

    ConfigAppendToPath(Environment, TranslatedPath.value());
    return;
}
CATCH_LOG()

// ...

    //
    // Translate the NT path into a list of Linux paths and add it to the PATH
    // environment variable. Individual path elements that fail to translate
    // are skipped.
    //
    // N.B. Failure to append the NT path is non-fatal.
    //

    std::string NtPath{wsl::shared::string::FromSpan(Buffer, NtPathOffset)};
    if (Config.InteropAppendWindowsPath && !NtPath.empty())
    {
        ConfigAppendNtPath(Environment, NtPath.data());
    }
```
