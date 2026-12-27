# supervisor — supervisord.conf program autostart autorestart supervisorctl

- Category: Workflow_SelfHost_Backup
- Library ID: /supervisor/supervisor
- Source: Context7 MCP

### Example [program:x] section in INI configuration

Source: https://github.com/supervisor/supervisor/blob/main/docs/configuration.rst

Shows a complete [program:x] section with all documented options, including environment, directory, umask, and serverurl. Use as a template for defining a supervised process in supervisord.conf.

```ini
[program:cat]
command=/bin/cat
process_name=%(program_name)s
numprocs=1
directory=/tmp
umask=022
priority=999
autostart=true
autorestart=unexpected
startsecs=10
startretries=3
exitcodes=0
stopsignal=TERM
stopwaitsecs=10
stopasgroup=false
killasgroup=false
user=chrism
redirect_stderr=false
stdout_logfile=/a/path
stdout_logfile_maxbytes=1MB
stdout_logfile_backups=10
stdout_capture_maxbytes=1MB
stdout_events_enabled=false
stderr_logfile=/a/path
stderr_logfile_maxbytes=1MB
stderr_logfile_backups=10
stderr_capture_maxbytes=1MB
stderr_events_enabled=false
environment=A="1",B="2"
serverurl=AUTO

```

--------------------------------

### [program:x] Section Values > autostart

Source: https://github.com/supervisor/supervisor/blob/main/docs/configuration.rst

> If true, this program will start automatically when supervisord is
> started.

> *Default*: true

> *Required*:  No.

> *Introduced**: 3.0

--------------------------------

### [program:x] Section Values > autorestart

Source: https://github.com/supervisor/supervisor/blob/main/docs/configuration.rst

`autorestart`

> Specifies if **supervisord** should automatically restart a
> process if it exits when it is in the `RUNNING` state.  May be
> one of `false`, `unexpected`, or `true`.  If `false`, the
> process will not be autorestarted.  If `unexpected`, the process
> will be restarted when the program exits with an exit code that is
> not one of the exit codes associated with this process’ configuration
> (see `exitcodes`).  If `true`, the process will be unconditionally
> restarted when it exits, without regard to its exit code.

> #### NOTE
> `autorestart` controls whether **supervisord** will
> autorestart a program if it exits after it has successfully started
> up (the process is in the `RUNNING` state).

> **supervisord** has a different restart mechanism for when the
> process is starting up (the process is in the `STARTING` state).
> Retries during process startup are controlled by `startsecs`
> and `startretries`.

> *Default*: unexpected

> *Required*:  No.

> *Introduced*: 3.0

--------------------------------

### Process States

Source: https://github.com/supervisor/supervisor/blob/main/docs/subprocess.rst

State transitions which always require user action to invoke are
these:

`FATAL`   -> `STARTING`

`RUNNING` -> `STOPPING`

State transitions which typically, but not always, require user
action to invoke are these, with exceptions noted:

`STOPPED` -> `STARTING` (except at supervisord startup if process
is configured to autostart)

`EXITED` -> `STARTING` (except if process is configured to
autorestart)

All other state transitions are managed by supervisord automatically.

--------------------------------

### [program:x] Section Values > exitcodes

Source: https://github.com/supervisor/supervisor/blob/main/docs/configuration.rst

`exitcodes`

> The list of “expected” exit codes for this program used with `autorestart`.
> If the `autorestart` parameter is set to `unexpected`, and the process
> exits in any other way than as a result of a supervisor stop
> request, **supervisord** will restart the process if it exits
> with an exit code that is not defined in this list.

> *Default*: 0

> *Required*:  No.

> *Introduced*: 3.0

> #### NOTE
> In Supervisor versions prior to 4.0, the default was `0,2`.  In
> Supervisor 4.0, the default was changed to `0`.
