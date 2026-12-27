# cloudflared — tunnel create route dns ingress config.yml run

- Category: Workflow_SelfHost_Backup
- Library ID: /cloudflare/cloudflared
- Source: Context7 MCP

### Quick start: authenticate, create, route, run, and test cloudflared tunnel

Source: https://github.com/cloudflare/cloudflared

Step-by-step commands to set up a named tunnel: login, create, route DNS, run, and test with ad-hoc and quick tunnels. Also includes Access-protected application connection.

```sh
cloudflared tunnel login
```

```sh
cloudflared tunnel create my-tunnel
```

```sh
cloudflared tunnel route dns my-tunnel my-tunnel.example.com
```

```sh
cloudflared tunnel run my-tunnel
```

```sh
cloudflared tunnel --name my-tunnel --url http://localhost:8080
```

```sh
cloudflared tunnel --url http://localhost:8080
```

```sh
cloudflared access login https://app.example.com
cloudflared access curl https://app.example.com/api
```

--------------------------------

### Full configuration file structure

Source: https://github.com/cloudflare/cloudflared

Shows the main sections of the cloudflared YAML config: tunnel, ingress rules, global originRequest defaults, and warp-routing. The ingress rules include per-rule originRequest overrides and a catch-all rule that must be last.

```yaml
# 1. The tunnel to run when no argument is passed to `cloudflared tunnel run`
tunnel: <uuid-or-name>

# 2. Ingress routing (multi-origin). Ignore when you use --url.
ingress:
  - hostname: www.example.com
    service: https://localhost:8000
    originRequest:            # per-rule overrides (optional)
      noTLSVerify: true
  - hostname: "*.example.xyz"
    path: /[a-zA-Z]+\.html    # regex matched against the request path
    service: https://localhost:8001
  - hostname: "*"             # catch-all — the LAST rule must catch all
    service: http_status:503

# 3. Global defaults for all rules (merged with per-rule originRequest)
originRequest:
  connectTimeout: 30s
  tlsTimeout: 10s
  tcpKeepAlive: 30s
  keepAliveConnections: 100
  keepAliveTimeout: 90s

# 4. WARP private-network routing settings
warp-routing:
  connectTimeout: 5s
  maxActiveFlows: 0           # 0 = unlimited
  tcpKeepAlive: 30s

```

--------------------------------

### Guide: the configuration file > Structure

Source: https://github.com/cloudflare/cloudflared

## Structure

```yaml
# 1. The tunnel to run when no argument is passed to `cloudflared tunnel run`
tunnel: <uuid-or-name>

# 2. Ingress routing (multi-origin). Ignore when you use --url.
ingress:
  - hostname: www.example.com
    service: https://localhost:8000
    originRequest:            # per-rule overrides (optional)
      noTLSVerify: true
  - hostname: "*.example.xyz"
    path: /[a-zA-Z]+\.html    # regex matched against the request path
    service: https://localhost:8001
  - hostname: "*"             # catch-all — the LAST rule must catch all
    service: http_status:503

# 3. Global defaults for all rules (merged with per-rule originRequest)
originRequest:
  connectTimeout: 30s
  tlsTimeout: 10s
  tcpKeepAlive: 30s
  keepAliveConnections: 100
  keepAliveTimeout: 90s

# 4. WARP private-network routing settings
warp-routing:
  connectTimeout: 5s
  maxActiveFlows: 0           # 0 = unlimited
  tcpKeepAlive: 30s
```

--------------------------------

### Quick start

Source: https://github.com/cloudflare/cloudflared

## Quick start

```sh
# 1. Authenticate the machine to your Cloudflare account
cloudflared tunnel login

# 2. Create a named tunnel (writes <tunnel-id>.json credentials next to cert.pem)
cloudflared tunnel create my-tunnel

# 3. Route a hostname to the tunnel (creates the DNS CNAME record)
cloudflared tunnel route dns my-tunnel my-tunnel.example.com

# 4. Run the tunnel, proxying to a local origin
cloudflared tunnel run my-tunnel

# 5. Ad-hoc named tunnel in one command (--name + --url required)
cloudflared tunnel --name my-tunnel --url http://localhost:8080

# 6. Quick tunnel without an account (ephemeral, testing only)
cloudflared tunnel --url http://localhost:8080

# 7. Connect to an Access-protected application
cloudflared access login https://app.example.com
cloudflared access curl https://app.example.com/api
```

--------------------------------

### Command subcommands (compact entries) > tunnel.buildRouteCommand / routeDnsCommand / routeLbCommand / routeCommand / dnsRouteFromArg / lbRouteFromArg

Source: https://github.com/cloudflare/cloudflared

### `tunnel.buildRouteCommand` / `routeDnsCommand` / `routeLbCommand` / `routeCommand` / `dnsRouteFromArg` / `lbRouteFromArg`

`cloudflared tunnel route dns TUNNEL HOSTNAME [--overwrite-dns/-f]` and `route lb TUNNEL HOSTNAME LB-POOL`. Produces `cfapi.DNSRoute`/`cfapi.LBRoute` (see [cfapi.md](cfapi.md)) and logs the `HostnameRouteResult.SuccessSummary()`. Hostname/pool validated by `validateHostname`/`validateName` (punycode via `idna`). Errors are `cmd/cloudflared/cliutil.UsageError` on wrong arg counts.
