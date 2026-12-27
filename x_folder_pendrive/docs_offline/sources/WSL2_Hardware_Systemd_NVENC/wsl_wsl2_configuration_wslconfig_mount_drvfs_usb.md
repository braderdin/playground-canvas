# wsl — wsl2 configuration wslconfig mount drvfs usb

- Category: WSL2_Hardware_Systemd_NVENC
- Library ID: /microsoft/wsl
- Source: Context7 MCP

### Accessing Windows drives from Linux > Mounting a drive from Linux

Source: https://github.com/microsoft/wsl/blob/master/doc/docs/technical-documentation/drvfs.md

As long as the Windows plan9 server is running, drives can be mounted simply by calling [mount](https://linux.die.net/man/8/mount). For instance mounting the C: drive manually can be done via: 

```
mount -t drvfs C: /tmp/my-mount-point
```

Internally, this is handled by `/usr/sbin/mount.drvfs`, which is a symlink to `/init`. When `/init` starts, it looks at `argv[0]` to determine which entrypoint to run. If `argv[0]` is `mount.drvfs`, then `/init` runs the `mount.drvfs` entrypoint (see `MountDrvfsEntry()` in `src/linux/init/drvfs.cpp`).

Depending on the distribution configuration, `mount.drvfs` will either mount the drive as `drvfs` (WSL1), or `plan9`, `virtio-plan9` or `virtiofs` (WSL), depending on [.wslconfig](https://learn.microsoft.com/windows/wsl/wsl-config).

--------------------------------

### Mount C: drive manually with mount -t drvfs

Source: https://github.com/microsoft/wsl/blob/master/doc/docs/technical-documentation/drvfs.md

Mounts the Windows C: drive to a Linux mount point using the drvfs filesystem type. Requires the Windows plan9 server to be running. The command is handled internally by /usr/sbin/mount.drvfs, a symlink to /init.

```bash
mount -t drvfs C: /tmp/my-mount-point
```

--------------------------------

### Accessing Windows drives from Linux > Mounting a Windows drive

Source: https://github.com/microsoft/wsl/blob/master/doc/docs/technical-documentation/drvfs.md

*Note: This section only applies to WSL2 distributions. *

When a [session leader](session-leader.md) is created, [wslservice.exe](wslservice.exe.md) starts a [plan9](https://9fans.github.io/plan9port/man/man9/intro.html) file server. This file server can be connected to from the WSL2 virtual machine to mount Windows drives. 

When the WSL distribution is created, [wslservice.exe](wslservice.exe.md) uses the `LX_INIT_CONFIGURATION_INFORMATION` message to indicate whether the process that created the distribution is elevated or not. Based on this, [init](init.md) will mount either the elevated, or un-elevated version of the plan9 server.

Later when the first command is created in the namespace that hasn't been mounted yet, (either elevated, or non-elevated), [wslservice.exe](wslservice.exe.md) sends a `LxInitMessageRemountDrvfs` to [init](init.md), which tells `init` to mount the other namespace. 

See: `src/windows/service/exe/WslCoreInstance.cpp` and `src/linux/init/drvfs.cpp`.

--------------------------------

### Parsing .wslconfig [wsl2] keys: memory, processors, defaultVhdSize

Source: https://github.com/microsoft/wsl/blob/master/src/windows/common/WslCoreConfig.cpp

Shows how the user's %UserProfile%\.wslconfig [wsl2] section is parsed. The Memory key (values like '8GB' accepted via MemoryString) is mapped to MemorySizeBytes, Processors to ProcessorCount, and DefaultVhdSize (the virtual disk max size, e.g. ext4.vhdx) to VhdSizeBytes.

```cpp
        ConfigKey(ConfigSetting::Memory, MemoryString(MemorySizeBytes)),
        ConfigKey(ConfigSetting::Processors, ProcessorCount),
// ...
        ConfigKey(ConfigSetting::DefaultVhdSize, MemoryString(VhdSizeBytes)),
```

--------------------------------

### Accessing Windows drives from Linux

Source: https://github.com/microsoft/wsl/blob/master/doc/docs/technical-documentation/drvfs.md

WSL offers mountpoints to access Windows drives from Linux. These mountpoints are mounted under `/mnt` by default, and point to the root of Windows drives.
