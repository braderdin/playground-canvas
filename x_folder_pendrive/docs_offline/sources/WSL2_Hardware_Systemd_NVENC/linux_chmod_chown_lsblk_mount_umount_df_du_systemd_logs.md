# linux — chmod chown lsblk mount umount df du systemd logs

- Category: WSL2_Hardware_Systemd_NVENC
- Library ID: /torvalds/linux
- Source: Context7 MCP

### Unmount command: umount A

Source: https://github.com/torvalds/linux/blob/master/Documentation/filesystems/sharedsubtree.rst

Shows the unmount command used to illustrate unmount semantics. 'A' is a mount mounted on mount 'B' at dentry 'b'. If 'B' is shared, then all most-recently-mounted mounts at dentry 'b' on mounts that receive propagation from 'B' are unmounted as well, if every mount below them is also unmounted.

```shell
umount A
```

--------------------------------

### f2fs_io dev_alias release and df -h output

Source: https://github.com/torvalds/linux/blob/master/Documentation/filesystems/f2fs.rst

Shows the effect of releasing a device alias on an F2FS filesystem. The df -h output after the command displays the filesystem usage.

```bash
# f2fs_io dev_alias release /mnt/f2fs/vdc.file
# df -h
/dev/vdb                            64G  753M   64G   2% /mnt/f2fs
```

--------------------------------

### tmpfs

Source: https://github.com/torvalds/linux/blob/master/Documentation/filesystems/tmpfs.rst

To specify the initial root directory you can use the following mount
options:

====	==================================
mode	The permissions as an octal number
uid	The user id
gid	The group id
====	==================================

These options do not have any effect on remount. You can change these
parameters with chmod(1), chown(1) and chgrp(1) on a mounted filesystem.

--------------------------------

### Mount pstore filesystem

Source: https://github.com/torvalds/linux/blob/master/Documentation/admin-guide/pstore-blk.rst

Mounts the pstore filesystem to access logs written by pstore/blk after a crash.

```shell
mount -t pstore pstore /sys/fs/pstore
```

--------------------------------

### Mount sysfs

Source: https://github.com/torvalds/linux/blob/master/Documentation/block/switching-sched.rst

Command to mount the sysfs filesystem if it is not already mounted.

```bash
# mount none /sys -t sysfs
```
