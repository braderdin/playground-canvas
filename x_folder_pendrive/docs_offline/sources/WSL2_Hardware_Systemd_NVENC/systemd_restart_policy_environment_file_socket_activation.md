# systemd — restart policy environment file socket activation

- Category: WSL2_Hardware_Systemd_NVENC
- Library ID: /systemd/systemd
- Source: Context7 MCP

### Basic Mechanism

Source: https://github.com/systemd/systemd/blob/main/docs/FILE_DESCRIPTOR_STORE.md

Whenever the service is restarted the fds in its fdstore will be passed to the
new instance following the same protocol as for socket activation fds. i.e. the
`$LISTEN_FDS`, `$LISTEN_PID`, `$LISTEN_PIDFDID`, and `$LISTEN_FDNAMES`
environment variables will be set (the latter will be populated from the
`FDNAME=…` field mentioned above). See
[`sd_listen_fds()`](https://www.freedesktop.org/software/systemd/man/latest/sd_listen_fds.html)
for details on receiving such fds in a service. (Note that the name set in
`FDNAME=…` does not need to be unique, which is useful when operating with
multiple fully equivalent sockets or similar, for example for a service that
both operates on IPv4 and IPv6 and treats both more or less the same.).

--------------------------------

### The File Descriptor Store

Source: https://github.com/systemd/systemd/blob/main/docs/FILE_DESCRIPTOR_STORE.md

Since its inception `systemd` has supported the *socket* *activation*
mechanism: the service manager creates and listens on some sockets (and similar
UNIX file descriptors) on behalf of a service, and then passes them to the
service during activation of the service via UNIX file descriptor (short: *fd*)
passing over `execve()`. This is primarily exposed in the
[.socket](https://www.freedesktop.org/software/systemd/man/latest/systemd.socket.html)
unit type.

--------------------------------

### Stopping a socket only closes systemd's fds; the service's copies keep working

Source: https://github.com/systemd/systemd/blob/main/src/core/socket.c

socket_close_fds() (called from socket_set_state() whenever the socket leaves the listening/running states, e.g. during stop/restart) closes the socket unit's own file descriptors and event sources, but deliberately does not unlink file-system sockets - the comment explains that a process the socket unit spawned (the activated service) may still hold a reference to the same fd and wants to keep using it (established connections keep living). Only if RemoveOnStop= is explicitly enabled are the file system nodes deleted. Hence restarting the socket affects only the listening end supervised by systemd, not the already-running service holding the socket.

```c
static void socket_close_fds(Socket *s) {
        assert(s);

        LIST_FOREACH(port, p, s->ports) {
                bool was_open = p->fd >= 0;

                p->event_source = sd_event_source_disable_unref(p->event_source);
                p->fd = safe_close(p->fd);
                socket_port_close_auxiliary_fds(p);

                /* One little note: we should normally not delete any sockets in the file system here! After all some
                 * other process we spawned might still have a reference of this fd and wants to continue to use
                 * it. Therefore we normally delete sockets in the file system before we create a new one, not after we
                 * stopped using one! That all said, if the user explicitly requested this, we'll delete them here
                 * anyway, but only then. */

                if (!was_open || !s->remove_on_stop)
                        continue;
...
}
```

--------------------------------

### PHP-FPM > First, the configuration files

Source: https://github.com/systemd/systemd/blob/main/docs/DAEMON_SOCKET_ACTIVATION.md

### First, the configuration files

**/etc/php-fpm.d/my-php-fpm-pool.conf**

```
[global]
pid = /run/my-php-fpm-pool.pid ; Not really used by anything with daemonize = no, but needs to be writable.
error_log = syslog             ; Will aggregate to the service's systemd journal.
daemonize = no                 ; systemd handles the forking.

[www]
listen = /var/run/my-php-fpm-pool.socket  ; Must match systemd socket unit.
user = nginx ; Ignored but required.
group = nginx ; Ignored but required.
pm = static
pm.max_children = 10
slowlog = syslog
```

**/etc/systemd/system/my-php-fpm-pool.service**

```
[Service]
User=nginx
Group=nginx
Environment="FPM_SOCKETS=/var/run/my-php-fpm-pool.socket=3"
ExecStart=/usr/sbin/php-fpm --fpm-config=/etc/php-fpm.d/my-php-fpm-pool.conf
KillMode=process
```

**/etc/systemd/system/my-php-fpm-pool.socket**

```
[Socket]
ListenStream=/var/run/my-php-fpm-pool.socket

[Install]
WantedBy=sockets.target
```

--------------------------------

### PHP-FPM systemd service unit: /etc/systemd/system/my-php-fpm-pool.service

Source: https://github.com/systemd/systemd/blob/main/docs/DAEMON_SOCKET_ACTIVATION.md

Defines the PHP-FPM service that uses the FPM_SOCKETS environment variable for socket passing. It runs as user and group nginx, with KillMode=process.

```ini
[Service]
User=nginx
Group=nginx
Environment="FPM_SOCKETS=/var/run/my-php-fpm-pool.socket=3"
ExecStart=/usr/sbin/php-fpm --fpm-config=/etc/php-fpm.d/my-php-fpm-pool.conf
KillMode=process
```
