# fail2ban — jail.local filter regex banaction status cli

- Category: IDE_Network_Security_VPN
- Library ID: /fail2ban/fail2ban
- Source: Context7 MCP

### status

Source: https://github.com/fail2ban/fail2ban/blob/master/man/fail2ban-client.1

Gets the current status of the fail2ban server.

```APIDOC
## status

### Description
Gets the current status of the fail2ban server.

### Usage
`fail2ban-client status`

```

--------------------------------

### status <JAIL> [FLAVOR]

Source: https://github.com/fail2ban/fail2ban/blob/master/man/fail2ban-client.1

Gets the current status of a specific jail with optional output style.

```APIDOC
## status <JAIL> [FLAVOR]

### Description
Gets the current status of <JAIL>, with optional output style [FLAVOR]. Flavors: 'basic' (default), 'cymru', 'short', 'stats'.

### Usage
`fail2ban-client status <JAIL> [FLAVOR]`

### Parameters
- `<JAIL>` (string) - Required - Name of the jail.
- `[FLAVOR]` (string) - Optional - Output style: basic, cymru, short, stats.

```

--------------------------------

### JAIL CONFIGURATION FILE(S) (_jail.conf_**)** > banaction

Source: https://github.com/fail2ban/fail2ban/blob/master/man/jail.conf.5

**banaction**

banning action (default iptables-multiport) typically specified in the _[DEFAULT]_ section for all jails.  
This parameter will be used by the standard substitution of _action_ and can be redefined central in the _[DEFAULT]_ section inside _jail.local_ (to apply it to all jails at once) or separately in each jail, where this substitution will be used.

--------------------------------

### COMMAND > BASIC

Source: https://github.com/fail2ban/fail2ban/blob/master/man/fail2ban-client.1

**status**

gets the current status of the server

--------------------------------

### COMMAND > BASIC

Source: https://github.com/fail2ban/fail2ban/blob/master/man/fail2ban-client.1

**status** **\--all** \[FLAVOR\]

gets the current status of all jails, with optional output style \[FLAVOR\]. Flavors: 'basic' (default), 'cymru', 'short', 'stats'
