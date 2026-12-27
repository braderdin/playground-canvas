# systemd — service unit file timer journalctl

- Category: WSL2_Hardware_Systemd_NVENC
- Library ID: /systemd/systemd
- Source: Context7 MCP

### systemctl(1): list-timers shows timers with next/last run times

Source: https://github.com/systemd/systemd/blob/main/man/systemctl.xml

The systemctl man page source answers the list-timers part of the query: list-timers lists timer units currently in memory, ordered by when they elapse next, with the columns NEXT/LEFT/LAST/PASSED/UNIT/ACTIVATES.

```xml
          <term><command>list-timers</command> <optional><replaceable>PATTERN</replaceable>…</optional></term>

          <listitem>
            <para>List timer units currently in memory, ordered by the time they elapse next. If one or more
            <replaceable>PATTERN</replaceable>s are specified, only units matching one of them are shown.
            Produces output similar to
            <programlisting>
NEXT                         LEFT          LAST                         PASSED     UNIT                         ACTIVATES
-                            -             Thu 2017-02-23 13:40:29 EST  3 days ago ureadahead-stop.timer        ureadahead-stop.service
Sun 2017-02-26 18:55:42 EST  1min 14s left Thu 2017-02-23 13:54:44 EST  3 days ago systemd-tmpfiles-clean.timer systemd-tmpfiles-clean.service
Sun 2017-02-26 20:37:16 EST  1h 42min left Sun 2017-02-26 11:56:36 EST  6h ago     apt-daily.timer              apt-daily.service
Sun 2017-02-26 20:57:49 EST  2h 3min left  Sun 2017-02-26 11:56:36 EST  6h ago     snapd.refresh.timer          snapd.refresh.service
</programlisting>
            </para>

            <para><emphasis>NEXT</emphasis> shows the next time the timer will run.</para>
            <para><emphasis>LEFT</emphasis> shows how long till the next time the timer runs.</para>
            <para><emphasis>LAST</emphasis> shows the last time the timer ran.</para>
            <para><emphasis>PASSED</emphasis> shows how long has passed since the timer last ran.</para>
            <para><emphasis>UNIT</emphasis> shows the name of the timer</para>
            <para><emphasis>ACTIVATES</emphasis> shows the name the service the timer activates when it runs.</para>

            <para>Also see <option>--all</option> and <option>--state=</option>.</para>

            <xi:include href="version-info.xml" xpointer="v209"/>
          </listitem>
```

--------------------------------

### Check service status and journal output

Source: https://github.com/systemd/systemd/blob/main/docs/DEBUGGING.md

Run systemctl status foo.service to see the service's state, exit code, and recent journal entries. The output shows the process ID, exit status, and any error messages the service wrote.

```sh
# systemctl status foo.service
foo.service - mmm service
Loaded: loaded (/etc/systemd/system/foo.service; static)
Active: failed (Result: exit-code) since Fri, 11 May 2012 20:26:23 +0200; 4s ago
Process: 1329 ExecStart=/usr/local/bin/foo (code=exited, status=1/FAILURE)
CGroup: name=systemd:/system/foo.service

May 11 20:26:23 scratch foo[1329]: Failed to parse config
```

--------------------------------

### Timer Unit Settings

Source: https://github.com/systemd/systemd/blob/main/docs/TRANSIENT-SETTINGS.md

Most timer unit settings are available to transient units.

```
✓ WakeSystem=
✓ RemainAfterElapse=
✓ Persistent=
✓ OnTimezoneChange=
✓ OnClockChange=
✓ FixedRandomDelay=
✓ DeferReactivation=
✓ AccuracySec=
✓ RandomizedDelaySec=
✓ OnActiveSec=
✓ OnBootSec=
✓ OnStartupSec=
✓ OnUnitActiveSec=
✓ OnUnitInactiveSec=
✓ OnCalendar=
  Unit=
```

--------------------------------

### Shipped oneshot service triggered by a timer with IOSchedulingClass=idle

Source: https://github.com/systemd/systemd/blob/main/units/systemd-tmpfiles-clean.service

The systemd-shipped systemd-tmpfiles-clean.service, the corresponding service for a timer unit, configured with Type=oneshot and IOSchedulingClass=idle so the low-priority I/O job runs without impacting other processes. Directly answers the 'oneshot corresponding service ... IOSchedulingClass idle' part of the query.

```ini
[Service]
Type=oneshot
ExecStart=systemd-tmpfiles --clean
SuccessExitStatus=DATAERR
IOSchedulingClass=idle
ImportCredential=tmpfiles.*
```

--------------------------------

### systemctl(1): --now enables and starts a unit in one step

Source: https://github.com/systemd/systemd/blob/main/man/systemctl.xml

The systemctl man page source answers the 'enable and start' part of the query: the --now option makes enable (of an existing timer unit, e.g. foo.timer) also start the unit immediately after the enable operation succeeds.

```xml
        <term><option>--now</option></term>

        <listitem>
          <para>When used with <command>enable</command>, <command>disable</command>, <command>mask</command>,
          <command>unmask</command> or <command>reenable</command>, also start/stop/try-restart the units
          after the specified unit file operations succeed.</para>

          <xi:include href="version-info.xml" xpointer="v220"/>
        </listitem>
```
