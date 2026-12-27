# certbot — certonly webroot standalone renew nginx hook

- Category: IDE_Network_Security_VPN
- Library ID: /certbot/certbot
- Source: Context7 MCP

### Run pre and post hooks with certbot renew

Source: https://github.com/certbot/certbot/blob/main/certbot/docs/using.rst

Use --pre-hook and --post-hook to stop and start a webserver around renewal. Hooks run only if a certificate is due for renewal, so this command can be run frequently without unnecessary downtime.

```default
certbot renew --pre-hook "service nginx stop" --post-hook "service nginx start"
```

--------------------------------

### SEE ALSO

Source: https://github.com/certbot/certbot/blob/main/certbot/docs/using.rst

The `renew` command includes hooks for running commands or scripts before or after a certificate is
renewed. For example, if you have a single certificate obtained using
the [standalone]() plugin, you might need to stop the webserver
before renewing so standalone can bind to the necessary ports, and
then restart it after the plugin is finished.

--------------------------------

### SEE ALSO

Source: https://github.com/certbot/certbot/blob/main/certbot/docs/using.rst

When Certbot detects that a certificate is due for renewal, `--pre-hook`
and `--post-hook` hooks run before and after each attempt to renew it.
If you want your hook to run only after a successful renewal, use
`--deploy-hook` in a command like this.

`certbot renew --deploy-hook /path/to/deploy-hook-script`

--------------------------------

### Using Certbot Plugins > Webroot

Source: https://github.com/certbot/certbot/blob/main/certbot/docs/using.rst

### Webroot

If you’re running a local webserver for which you have the ability
to modify the content being served, and you’d prefer not to stop the
webserver during the certificate issuance process, you can use the webroot
plugin to obtain a certificate by including `certonly` and `--webroot` on
the command line. In addition, you’ll need to specify `--webroot-path`
or `-w` with the top-level directory (“web root”) containing the files
served by your webserver. For example, `--webroot-path /var/www/html`
or `--webroot-path /usr/share/nginx/html` are two common webroot paths.

If you’re getting a certificate for many domains at once, the plugin
needs to know where each domain’s files are served from, which could
potentially be a separate directory for each domain. When requesting a
certificate for multiple domains, each domain will use the most recently
specified `--webroot-path`. So, for instance,

```default
certbot certonly --webroot -w /var/www/example -d www.example.com -d example.com -w /var/www/other -d other.example.net -d another.other.example.net
```

would obtain a single certificate for all of those names, using the
`/var/www/example` webroot directory for the first two, and
`/var/www/other` for the second two.

The webroot plugin works by creating a temporary file for each of your requested
domains in `${webroot-path}/.well-known/acme-challenge`. Then the Let’s Encrypt
validation server makes HTTP requests to validate that the DNS for each
requested domain resolves to the server running certbot. An example request
made to your web server would look like:

```default
66.133.109.36 - - [05/Jan/2016:20:11:24 -0500] "GET /.well-known/acme-challenge/HGr8U1IeTW4kY_Z6UIyaakzOkyQgPr_7ArlLgtZE8SX HTTP/1.1" 200 87 "-" "Mozilla/5.0 (compatible; Let's Encrypt validation server; +https://www.letsencrypt.org)"
```

Note that to use the webroot plugin, your server must be configured to serve
files from hidden directories. If `/.well-known` is treated specially by
your webserver configuration, you might need to modify the configuration
to ensure that files inside `/.well-known/acme-challenge` are served by
the webserver.

Under Windows, Certbot will generate a `web.config` file, if one does not already exist,
in `/.well-known/acme-challenge` in order to let IIS serve the challenge files even if they
do not have an extension.

--------------------------------

### Run deploy hook after successful renewal

Source: https://github.com/certbot/certbot/blob/main/certbot/docs/using.rst

Use --deploy-hook to run a script only after a certificate is successfully renewed. The hook runs once per certificate renewed.

```default
certbot renew --deploy-hook /path/to/deploy-hook-script
```
