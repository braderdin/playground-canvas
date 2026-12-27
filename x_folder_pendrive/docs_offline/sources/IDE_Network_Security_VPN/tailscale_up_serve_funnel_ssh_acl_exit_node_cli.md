# tailscale — up serve funnel ssh acl exit node cli

- Category: IDE_Network_Security_VPN
- Library ID: /websites/tailscale
- Source: Context7 MCP

### tailscale up command

Source: https://tailscale.com/docs/reference/tailscale-cli/up

* `--ssh` Run a [Tailscale SSH][docs-tailscale-ssh] server, permitting access per the tailnet administrator's declared
  [access policy][docs-acls], or the [default policy][docs-acl-samples-all-default] if none is
  defined. Defaults to `false`.

--------------------------------

### tailscale up command

Source: https://tailscale.com/docs/reference/tailscale-cli/up

* `--advertise-exit-node` Offer to be an [exit node][docs-exit-nodes] for outbound internet traffic from the Tailscale network. Defaults to not offering to be an exit node.

--------------------------------

### Run Tailscale Funnel with HTTPS port and target

Source: https://tailscale.com/docs/reference/tailscale-cli/funnel

Use the `tailscale funnel` command to serve content over HTTPS. The `--https` flag must be one of the allowed ports: 443, 8443, or 10000. The target can be a reverse proxy, file, directory, or static text.

```shell
tailscale funnel --https=<port> <target> [off]
```

--------------------------------

### tailscale up command

Source: https://tailscale.com/docs/reference/tailscale-cli/up

* `--exit-node-allow-lan-access` Allow the client node access to its own LAN while connected to an exit node. Defaults to not allowing access while connected to an exit node.

--------------------------------

### Serve content with tailscale funnel

Source: https://tailscale.com/docs/reference/tailscale-cli

Serves content and local servers from your Tailscale node to the internet. Serving a file, directory, or Unix socket requires root; forwarding a port does not.

```shell
tailscale funnel <target>
```

```shell
tailscale funnel <subcommand> [flags] <args>
```
