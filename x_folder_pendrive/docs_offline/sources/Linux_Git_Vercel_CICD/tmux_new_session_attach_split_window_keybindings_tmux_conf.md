# tmux — new-session attach split-window keybindings tmux.conf

- Category: Linux_Git_Vercel_CICD
- Library ID: /tmux/tmux
- Source: Context7 MCP

### new-session

Source: https://github.com/tmux/tmux/blob/master/tmux.1

Creates a new session with the given name. Supports various options for attaching, sizing, grouping, and environment variables.

```APIDOC
## new-session

### Description
Creates a new session with the given name. Supports various options for attaching, sizing, grouping, and environment variables.

### Method
CLI

### Command
`new-session` [-AdDEPX] [-c start-directory] [-e environment] [-f flags] [-F format] [-n window-name] [-s session-name] [-t group-name] [-x width] [-y height] [shell-command [argument ...]]

### Parameters
#### Options
- **-A** - Optional - If session-name already exists, behave like attach-session.
- **-d** - Optional - Do not attach the new session to the current terminal.
- **-D** - Optional - If -A is given, behaves like -d to attach-session.
- **-E** - Optional - Do not apply the update-environment option.
- **-P** - Optional - Print information about the new session after creation.
- **-X** - Optional - If -A is given, behaves like -x to attach-session.
- **-c** (start-directory) - Optional - Specify the start directory for the session.
- **-e** (environment) - Optional - Set an environment variable in the form VARIABLE=value; may be specified multiple times.
- **-f** (flags) - Optional - Comma-separated list of client flags.
- **-F** (format) - Optional - Format for the -P output.
- **-n** (window-name) - Optional - Name of the initial window.
- **-s** (session-name) - Optional - Name of the new session.
- **-t** (group-name) - Optional - Specify a session group.
- **-x** (width) - Optional - Width of the initial window.
- **-y** (height) - Optional - Height of the initial window.

#### Arguments
- **shell-command** - Optional - Shell command to execute in the initial window.
- **argument ...** - Optional - Arguments to the shell command.

```

--------------------------------

### Create new panes in the same working directory

Source: https://github.com/tmux/tmux/wiki/Recipes

Updates default key bindings to use the current pane's working directory when creating new windows or panes.

```tmux
bind '"' split-window -c "#{pane_current_path}"
bind % split-window -hc "#{pane_current_path}"
bind c new-window -c "#{pane_current_path}"
```

--------------------------------

### Create new key bindings in tmux.conf

Source: https://github.com/tmux/tmux/blob/master/tmux.1

Binds keys to toggle the status option, prompt for a split-window command, and prompt for a new-window SSH command. Use in ~/.tmux.conf.

```tmux
bind-key b set-option status
bind-key / command-prompt "split-window 'exec man %%'"
bind-key S command-prompt "new-window -n %1 'ssh %1'"
```

--------------------------------

### Attach to session

Source: https://github.com/tmux/tmux/wiki/Getting-Started

Commands for attaching to tmux sessions, including attaching to the most recent session or a specific session by name.

```bash
$ tmux attach
```

```bash
$ tmux attach -tmysession
```

```bash
$ tmux attach -dtmysession
```

--------------------------------

### attach-session

Source: https://github.com/tmux/tmux/blob/master/tmux.1

Attach the current terminal to an existing session, or switch the current attached session to another. Supports options for detaching other clients, setting working directory, and client flags.

```APIDOC
## attach-session

### Description
Attach the current terminal to an existing session, or switch the currently attached session to another. If run from outside tmux, attaches to the target session; if used from inside, switches the current session.

### Syntax
`attach-session [-dErx] [-c working-directory] [-f flags] [-t target-session]`

### Parameters
#### Options
- `-d` - Detach any other clients attached to the session.
- `-E` - Do not apply the update-environment option.
- `-r` - Alias for `-f read-only,ignore-size`.
- `-x` - Send SIGHUP to the parent process of the client as well as detaching.
- `-c working-directory` - Set the session working directory (used for new windows).
- `-f flags` - Comma-separated list of client flags. Flags: `ignore-size`, `new-layouts`, `no-detach-on-destroy`, `no-output`, `pause-after=seconds`, `read-only`, `wait-exit`. A leading `!` turns a flag off.
- `-t target-session` - Specify the target session.

### Notes
- If no server is started, attach-session will attempt to start it; this fails unless sessions are created in the configuration file.
- Target-session rules are adjusted: prefers the most recently used unattached session.

```
