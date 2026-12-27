# wireguard — wg0.conf wg-quick private key peer allowedips

- Category: IDE_Network_Security_VPN
- Library ID: /wireguard/wireguard-tools
- Source: Context7 MCP

### wg configuration file example

Source: https://github.com/wireguard/wireguard-tools

INI-style configuration for wg setconf/addconf/syncconf and wg showconf. Contains one [Interface] and any number of [Peer] sections. PrivateKey is required; ListenPort defaults to random; FwMark defaults to off. AllowedIPs may appear multiple times with + or - prefixes for incremental changes.

```ini
[Interface]
PrivateKey = yAnz5TF+lXXJte14tji3zlMNq+hd2rYUIgJBgB3fBmk=
ListenPort = 51820
FwMark = 0x10

[Peer]
PublicKey = xTIBA5rboUvnH4htodjb6e697QjLERt1NAB4mZqp8Dg=
PresharedKey = /UwcSPg38hW/D9Y3tcS1FOV0K1wuURMbS0sesJEP5ak=
Endpoint = [2607:5300:60:6b0::c05f:543]:2468
AllowedIPs = 10.192.122.3/32, 192.168.0.0/16
PersistentKeepalive = 25
```

--------------------------------

### WireGuard INI-style configuration file example

Source: https://github.com/wireguard/wireguard-tools/blob/master/src/man/wg.8

Model configuration file using INI-like syntax. Lines starting with '#' are comments. Defines one [Interface] with a private key and listen port, followed by three [Peer] sections with public keys, endpoints, and allowed IPs.

```ini
[Interface]
PrivateKey = yAnz5TF+lXXJte14tji3zlMNq+hd2rYUIgJBgB3fBmk=
ListenPort = 51820

[Peer]
PublicKey = xTIBA5rboUvnH4htodjb6e697QjLERt1NAB4mZqp8Dg=
Endpoint = 192.95.5.67:1234
AllowedIPs = 10.192.122.3/32, 10.192.124.1/24

[Peer]
PublicKey = TrMvSoP4jYQlY6RIzBgbssQqY3vxI2Pi+y71lOWWXX0=
Endpoint = [2607:5300:60:6b0::c05f:543]:2468
AllowedIPs = 10.192.122.4/32, 192.168.0.0/16

[Peer]
PublicKey = gN65BkIKy1eCE9pP1wdc8ROUtkHLF2PfAqYdyYBz6EA=
Endpoint = test.wireguard.com:18981
AllowedIPs = 10.10.10.230/32
```

--------------------------------

### Configuration > The `wg` configuration-file format

Source: https://github.com/wireguard/wireguard-tools

Example:

```ini
[Interface]
PrivateKey = yAnz5TF+lXXJte14tji3zlMNq+hd2rYUIgJBgB3fBmk=
ListenPort = 51820
FwMark = 0x10

[Peer]
PublicKey = xTIBA5rboUvnH4htodjb6e697QjLERt1NAB4mZqp8Dg=
PresharedKey = /UwcSPg38hW/D9Y3tcS1FOV0K1wuURMbS0sesJEP5ak=
Endpoint = [2607:5300:60:6b0::c05f:543]:2468
AllowedIPs = 10.192.122.3/32, 192.168.0.0/16
PersistentKeepalive = 25
```

--------------------------------

### Quick start: key generation, interface configuration, and show commands

Source: https://github.com/wireguard/wireguard-tools

Creates a key pair with umask 077 to keep the private key private, configures an existing wg0 interface with wg set, optionally uses an INI-style config file with wg setconf, and shows the interface in human-readable or dump format. Requires root and an existing wg0 interface (e.g., created with ip link add dev wg0 type wireguard).

```sh
# Create a key pair (umask 077 keeps the private key private)
$ umask 077
$ wg genkey | tee private.key | wg pubkey > public.key

# Configure an interface (requires root and an existing "wg0" interface,
# e.g. created with: ip link add dev wg0 type wireguard)
$ sudo wg set wg0 listen-port 51820 private-key private.key \
      peer "$(cat peer-public.key)" allowed-ips 10.0.0.2/32,fd00::2/128 \
      endpoint 192.95.5.67:1234 persistent-keepalive 25

# Or configure from an INI-style file (see configuration.md):
$ sudo cat > /etc/wireguard/wg0.conf << 'EOF'
[Interface]
PrivateKey = yAnz5TF+lXXJte14tji3zlMNq+hd2rYUIgJBgB3fBmk=
ListenPort = 51820

[Peer]
PublicKey = xTIBA5rboUvnH4htodjb6e697QjLERt1NAB4mZqp8Dg=
Endpoint = 192.95.5.67:1234
AllowedIPs = 10.192.122.3/32, 10.192.124.1/24
EOF

$ sudo wg setconf wg0 /etc/wireguard/wg0.conf
$ sudo wg show wg0            # human-readable
$ sudo wg show wg0 dump       # tab-separated, script-friendly
```

--------------------------------

### Configuration > The `wg` configuration-file format > `[Peer]` fields

Source: https://github.com/wireguard/wireguard-tools

| Key | Type | Required | Default | Description |
|-----|------|----------|---------|-------------|
| PublicKey | base64 key | yes | — | The peer's public key (from `wg pubkey`). A peer without one fails at `config_read_finish` with `A peer is missing a public key`. |
| PresharedKey | base64 key from `wg genpsk` | no | none | Symmetric PSK mixed with the public-key crypto (post-quantum resistance). |
| AllowedIPs | comma-separated `[+|-]<ip>/<cidr>` list | no | (none) | Traffic selector per peer (v4 cidr ≤ 32, v6 ≤ 128; default cidr 32/128 when omitted). May appear multiple times; a bare list replaces, `+`/`-` prefixes add/remove incrementally; an empty value clears all. Non-zero host bits print a warning: `Warning: AllowedIP has nonzero host part`. |
| Endpoint | `<host|ipv4>[:port]`, `[ipv6]:port` | no | (none) | UDP endpoint; hostnames resolved with retry (see `WG_ENDPOINT_RESOLUTION_RETRIES`). The kernel updates it to the source of valid packets. |
| PersistentKeepalive | `off` or 1–65535 | no | off | Seconds between authenticated empty packets (NAT/firewall keep-alive); `0`/`off` disables. |
