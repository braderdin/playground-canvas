# logrotate — config daily rotate compress copytruncate postrotate

- Category: Workflow_SelfHost_Backup
- Library ID: /logrotate/logrotate
- Source: Context7 MCP

### postrotate script runs after rotation and before compression (rsyslog reopen hook)

Source: https://github.com/logrotate/logrotate/blob/main/logrotate.c

rotateLogSet() runs rotateSingleLog() first (which, when copytruncate/copy are NOT set, renames the log and creates a fresh file) and then executes the postrotate script; only afterwards does postrotateSingleLog() compress the rotated file. This is the point where a postrotate script tells rsyslog to reopen its log (e.g. kill -HUP with the rsyslog pid), which is the recommended alternative to copytruncate — copytruncate instead truncates the file the daemon still has open, with a small window of lost data.

```c
        for (i = j;
                ((log->flags & LOG_FLAG_SHAREDSCRIPTS) && i < log->numFiles)
                || (!(log->flags & LOG_FLAG_SHAREDSCRIPTS) && i == j); i++) {
            if (! ( (logHasErrors[i] && !(log->flags & LOG_FLAG_SHAREDSCRIPTS))
                        || (hasErrors && (log->flags & LOG_FLAG_SHAREDSCRIPTS)) ) ) {
                logHasErrors[i] |=
                    rotateSingleLog(log, i, state[i], rotNames[i]);
                hasErrors |= logHasErrors[i];
            }
        }

        if (log->post
                && (!(
                        (!(log->flags & LOG_FLAG_SHAREDSCRIPTS) && (logHasErrors[j] || !state[j]->doRotate))
                        || (hasErrors && (log->flags & LOG_FLAG_SHAREDSCRIPTS))
                     ))
           ) {
            if (!numRotated) {
                message(MESS_DEBUG, "not running postrotate script, "
                        "since no logs were rotated\n");
            } else {
                const char *logfn = (log->flags & LOG_FLAG_SHAREDSCRIPTS) ? log->pattern : log->files[j];

                /* It only makes sense to pass in a final rotated filename if scripts are not shared */
                const char *logrotfn = (log->flags & LOG_FLAG_SHAREDSCRIPTS) ? NULL : rotNames[j]->finalName;

                message(MESS_DEBUG, "running postrotate script\n");
                if (runScript(log, logfn, logrotfn, log->post, &errmsg) < 0) {
```

--------------------------------

### File creation and rotation mode

Source: https://github.com/logrotate/logrotate

| Directive | Syntax | Default | Description |
|-----------|--------|---------|-------------|
| create | `create [mode] owner [group]` | off (unless set globally) | Recreate the log right after rotation, before `postrotate`. Omitted attributes inherit from the rotated file. Mode is octal. |
| nocreate | `nocreate` | — | Cancel `create`. |
| createolddir | `createolddir [mode] [owner [group]]` | off | Create the `olddir` directory if missing; mode defaults to 0755. |
| nocreateolddir | `nocreateolddir` | — | Cancel `createolddir`. |
| copy | `copy` | off | Copy the log, leave the original untouched (snapshot use case); allows `olddir` on other devices. |
| nocopy | `nocopy` | — | Cancel `copy`. |
| copytruncate | `copytruncate` | off | Copy then truncate the original in place (for programs that keep the file open); implies `norenamecopy`; small window may lose data. |
| nocopytruncate | `nocopytruncate` | — | Cancel `copytruncate`. |
| renamecopy | `renamecopy` | off | Rename to `<file>.tmp`, run `postrotate`, then copy the tmp file to the final name and remove the tmp; implies `nocopytruncate`; allows `olddir` on other devices. |
| norenamecopy | `norenamecopy` | — | Cancel `renamecopy`. |
| shred | `shred` | off | Delete old logs with `shred -u` instead of `unlink()`. |
| noshred | `noshred` | — | Cancel `shred`. |
| shredcycles | `shredcycles count` | shred default | Pass `-n count` to GNU shred. |
| su | `su user group` | off | Rotate as the given user/group instead of the default (root); numeric ids accepted, `:id` forces a possibly non-existent id. |
| olddir ownership | (see createolddir) | — | — |

--------------------------------

### Frequency > daily

Source: https://github.com/logrotate/logrotate/blob/main/logrotate.8.in

**daily**

Log files are rotated every day.

--------------------------------

### CONFIGURATION FILE

Source: https://github.com/logrotate/logrotate/blob/main/logrotate.8.in

# CONFIGURATION FILE

**logrotate** reads everything about the log files it should be handling from the series of configuration files specified on the command line. Each configuration file can set global options (local definitions override global ones, and later definitions override earlier ones) and specify logfiles to rotate. Global options do not affect preceding include directives. A simple configuration file looks like this:

```
# sample logrotate configuration file
compress
/var/log/messages {

    rotate 5

    weekly

    postrotate

        /usr/bin/killall -HUP syslogd

    endscript
}
"/var/log/httpd/access.log" /var/log/httpd/error.log {

    rotate 5

    mail recipient@example.org

    size 100k

    sharedscripts

    postrotate

        /usr/bin/killall -HUP httpd

    endscript
}
/var/log/news/* {

    monthly

    rotate 2

    olddir /var/log/news/old

    missingok

    sharedscripts

    postrotate

        kill -HUP $(cat /var/run/inn.pid)

    endscript

    nocompress
}
~/log/*.log {}
```

The first few lines set global options; in the example, logs are compressed after they are rotated. Note that comments may appear anywhere in the config file as long as the first non-whitespace character on the line is a **#**.

Values are separated from directives by whitespace and/or an optional =. Numbers must be specified in a format understood by **strtoul**(3).

The next section of the config file defines how to handle the log file _/var/log/messages_. The log will go through five weekly rotations before being removed. After the log file has been rotated (but before the old version of the log has been compressed), the command _/usr/bin/killall -HUP syslogd_ will be executed.

The next section defines the parameters for both _/var/log/httpd/access.log_ and _/var/log/httpd/error.log_. Each is rotated whenever it grows over 100 kilobytes in size, and the old logs files are mailed (uncompressed) to recipient@example.org after going through 5 rotations, rather than being removed. The **sharedscripts** means that the **postrotate** script will only be run once for this section, not once for each log which is rotated. Note that log file names may be enclosed in quotes (and that quotes are required if the name contains spaces). Normal shell quoting rules apply, with **'**, **"**, and **\\** characters supported.

The next section defines the parameters for all of the files in _/var/log/news_. Each file is rotated on a monthly basis.

The last section uses tilde expansion to rotate log files in the home directory of the current user. This is only available, if your glob library supports tilde expansion. GNU glob does support this.

Please use wildcards with caution. If you specify \*, **logrotate** will rotate all files, including previously rotated ones. A way around this is to use the **olddir** directive or a more exact wildcard (such as \*.log).

Please note, by default when using **systemd**(1), the option _ProtectSystem=full_ is set in the _logrotate.service_ file. This prevents **logrotate** from modifying logs in _/etc_ and _/usr_.

Numeric values of directives are always interpreted as decimal numbers, e.g. **rotate 010** means 10 rotations, except for file modes, which are interpreted as octal numbers. Signs (other than in **rotate -1**), hexadecimal numbers and values out of range are rejected.

--------------------------------

### Sample logrotate configuration file

Source: https://github.com/logrotate/logrotate/blob/main/logrotate.8.in

A complete example showing global options, multiple log file sections, and directives like compress, rotate, weekly, postrotate, mail, size, sharedscripts, olddir, missingok, nocompress, and tilde expansion. Comments start with #. Numeric values are decimal except file modes; rotate 010 means 10 rotations.

```plaintext
# sample logrotate configuration file
compress
/var/log/messages {

    rotate 5

    weekly

    postrotate

        /usr/bin/killall -HUP syslogd

    endscript
}
"/var/log/httpd/access.log" /var/log/httpd/error.log {

    rotate 5

    mail recipient@example.org

    size 100k

    sharedscripts

    postrotate

        /usr/bin/killall -HUP httpd

    endscript
}
/var/log/news/* {

    monthly

    rotate 2

    olddir /var/log/news/old

    missingok

    sharedscripts

    postrotate

        kill -HUP $(cat /var/run/inn.pid)

    endscript

    nocompress
}
~/log/*.log {}
```
