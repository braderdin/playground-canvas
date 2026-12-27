# traefik — dynamic config router service middleware letsencrypt

- Category: IDE_Testing_Packaging_Infra
- Library ID: /traefik/traefik
- Source: Context7 MCP

### HTTP router and router TLS configuration (dynamic/file provider)

Source: https://github.com/traefik/traefik/blob/master/pkg/config/dynamic/http_config.go

The Router struct used by the file (and other dynamic) providers: the Rule string holds HTTP matchers such as Host() and PathPrefix(), Priority sets the explicit routing priority, Middlewares references middlewares like redirectScheme, and the optional TLS field is a RouterTLSConfig carrying the named TLS Options (which select ALPN/HTTP-2 settings), CertResolver, and per-host Domains.

```go
// Router holds the router configuration.
type Router struct {
	ext.Router `yaml:",inline"`

	EntryPoints []string `json:"entryPoints,omitempty" toml:"entryPoints,omitempty" yaml:"entryPoints,omitempty" export:"true"`
	Middlewares []string `json:"middlewares,omitempty" toml:"middlewares,omitempty" yaml:"middlewares,omitempty" export:"true"`
	Service     string   `json:"service,omitempty" toml:"service,omitempty" yaml:"service,omitempty" export:"true"`
	Rule        string   `json:"rule,omitempty" toml:"rule,omitempty" yaml:"rule,omitempty"`
	ParentRefs  []string `json:"parentRefs,omitempty" toml:"parentRefs,omitempty" yaml:"parentRefs,omitempty" label:"-" export:"true"`
	// Deprecated: Please do not use this field and rewrite the router rules to use the v3 syntax.
	RuleSyntax                  string                             `json:"ruleSyntax,omitempty" toml:"ruleSyntax,omitempty" yaml:"ruleSyntax,omitempty" export:"true"`
	Priority                    int                                `json:"priority,omitempty" toml:"priority,omitempty,omitzero" yaml:"priority,omitempty" export:"true"`
	TLS                         *RouterTLSConfig                   `json:"tls,omitempty" toml:"tls,omitempty" yaml:"tls,omitempty" label:"allowEmpty" file:"allowEmpty" kv:"allowEmpty" export:"true"`
	Observability               *RouterObservabilityConfig         `json:"observability,omitempty" toml:"observability,omitempty" yaml:"observability,omitempty" export:"true"`
	RespondingTimeouts          *RouterRespondingTimeouts          `json:"respondingTimeouts,omitempty" toml:"respondingTimeouts,omitempty" yaml:"respondingTimeouts,omitempty" export:"true"`
	DefaultRule                 bool                               `json:"-" toml:"-" yaml:"-" label:"-" file:"-"`
	DeniedEncodedPathCharacters *RouterDeniedEncodedPathCharacters `json:"-" toml:"-" yaml:"-" label:"-" file:"-" kv:"-"`

	Metadata *Metadata `json:"metadata,omitempty" toml:"-" yaml:"-" label:"-" file:"-" kv:"-"`
}
// ...
// RouterTLSConfig holds the TLS configuration for a router.
type RouterTLSConfig struct {
	Options         string `json:"options,omitempty" toml:"options,omitempty" yaml:"options,omitempty" export:"true"`
	ResolvedOptions string `json:"-" toml:"-" yaml:"-" label:"-" file:"-" kv:"-" export:"false"`
	// ConflictingOptions is set when the router conflicts with another router configured with different TLS options for the same host.
	ConflictingOptions bool           `json:"-" toml:"-" yaml:"-" label:"-" file:"-" kv:"-" export:"false"`
	CertResolver       string         `json:"certResolver,omitempty" toml:"certResolver,omitempty" yaml:"certResolver,omitempty" export:"true"`
	Domains            []types.Domain `json:"domains,omitempty" toml:"domains,omitempty" yaml:"domains,omitempty" export:"true"`
}
```

--------------------------------

### Configure ACME TLS in YAML dynamic configuration file

Source: https://github.com/traefik/traefik/blob/master/docs/content/https/include-acme-single-domain-example.md

Applies ACME certResolver settings to an HTTP router within a YAML file provider configuration.

```yaml
## Dynamic configuration
http:
  routers:
    blog:
      rule: "Host(`example.com`) && Path(`/blog`)"
      tls:
        certResolver: myresolver
```

--------------------------------

### Configure authentication-based multi-layer routing with parent and child routers in YAML

Source: https://github.com/traefik/traefik/blob/master/docs/content/reference/routing-configuration/http/routing/multi-layer-routing.md

Defines a parent router with auth middleware and no service, plus child routers that route admin and regular users by X-User-Role header. Child routers reference the parent via parentRefs and each define their own service.

```yaml
## Dynamic configuration
http:
  routers:
    # Parent router with authentication
    api-parent:
      rule: "PathPrefix(`/api`)"
      middlewares:
        - auth-middleware
      entryPoints:
        - websecure
      tls: {}
      # Note: No service defined - this is a parent router

    # Child router for admin users
    api-admin:
      rule: "HeaderRegexp(`X-User-Role`, `admin`)"
      service: admin-service
      parentRefs:
        - api-parent

    # Child router for regular users
    api-user:
      rule: "HeaderRegexp(`X-User-Role`, `user`)"
      service: user-service
      parentRefs:
        - api-parent

  middlewares:
    auth-middleware:
      forwardAuth:
        address: "http://auth-service:8080/auth"
        authResponseHeaders:
          - X-User-Role
          - X-User-Name

  services:
    admin-service:
      loadBalancer:
        servers:
          - url: "http://admin-backend:8080"

    user-service:
      loadBalancer:
        servers:
          - url: "http://user-backend:8080"
```

--------------------------------

### Configure service router to use Let's Encrypt certresolver

Source: https://github.com/traefik/traefik/blob/master/docs/content/expose/docker/advanced.md

Assigns the configured Let's Encrypt certificate resolver 'le' to the router using Docker service labels.

```yaml
labels:
  - "traefik.http.routers.whoami.tls.certresolver=le"
```

--------------------------------

### Configure Multi-Layer Routers in dynamic/mlr.yml

Source: https://github.com/traefik/traefik/blob/master/docs/content/expose/swarm/advanced.md

Configures parent and child routers using parentRefs to route requests hierarchically through an authentication middleware to Swarm services.

```yaml
http:
  routers:
    # Parent router with authentication middleware
    api-parent:
      rule: "Host(`api.swarm.localhost`) && PathPrefix(`/api`)"
      middlewares:
        - auth-middleware
      entryPoints:
        - websecure
      # Note: No service and no TLS config - this is a parent router

    # Child router for admin users
    api-admin:
      rule: "HeadersRegexp(`X-Auth-User`, `admin`)"
      service: admin-backend@swarm  # Reference Swarm service
      parentRefs:
        - api-parent@file  # Explicit reference to parent in file provider

    # Child router for regular users
    api-user:
      rule: "HeadersRegexp(`X-Auth-User`, `user`)"
      service: user-backend@swarm  # Reference Swarm service
      parentRefs:
        - api-parent@file  # Explicit reference to parent in file provider

  middlewares:
    auth-middleware:
      basicAuth:
        users:
          - "admin:$apr1$DmXR3Add$wfdbGw6RWIhFb0ffXMM4d0"
          - "user:$apr1$GJtcIY1o$mSLdsWYeXpPHVsxGDqadI."
        headerField: X-Auth-User
```
