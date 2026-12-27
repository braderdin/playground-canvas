# docker — docker compose networks depends_on env_file restart logging

- Category: DevOps_Docker_Caddy_Testing
- Library ID: /docker/compose
- Source: Context7 MCP

### Mapping compose logging options to container LogConfig

Source: https://github.com/docker/compose/blob/main/pkg/compose/create.go

When creating a container, Docker Compose converts the service's compose-file `logging` attribute into a container LogConfig: the `logging.driver` (e.g. `json-file`) becomes LogConfig.Type and `logging.options` (e.g. `max-size: 10m`, `max-file: 3`) becomes LogConfig.Config, which is then set on the container's HostConfig. This is how json-file max-size/max-file settings from a compose file reach the daemon.

```go
	// MISC
	resources := getDeployResources(service)
	var logConfig container.LogConfig
	if service.Logging != nil {
		logConfig = container.LogConfig{
			Type:   service.Logging.Driver,
			Config: service.Logging.Options,
		}
	}

```

--------------------------------

### Restart keeps only depends_on relations declaring restart:true and includes dependents of the named services

Source: https://github.com/docker/compose/blob/main/pkg/compose/restart.go

prepareRestartProject is what gives the depends_on `restart` option its meaning for `docker compose restart`: it drops every depends_on relation whose Restart flag is false ("ignore depends_on relations which are not impacted by restarting service"), then, when services are named, selects them with types.IncludeDependents — so services that depend_on the named service with restart: true are also included in the project to restart, while dependencies (and restart:false dependents) are not.

```go
// prepareRestartProject resolves the project restart applies to, restricted
// to the requested services and the depends_on relations with restart: true
func (s *composeService) prepareRestartProject(ctx context.Context, containers Containers, projectName string, options api.RestartOptions) (*types.Project, error) {
	project, err := s.projectOrFromResources(ctx, options.Project, containers, projectName)
	if err != nil {
		return nil, err
	}

	if options.NoDeps {
		project, err = project.WithSelectedServices(options.Services, types.IgnoreDependencies)
		if err != nil {
			return nil, err
		}
	}

	// ignore depends_on relations which are not impacted by restarting service or not required
	project, err = project.WithServicesTransform(func(_ string, s types.ServiceConfig) (types.ServiceConfig, error) {
		for name, r := range s.DependsOn {
			if !r.Restart {
				delete(s.DependsOn, name)
			}
		}
		return s, nil
	})
	if err != nil {
		return nil, err
	}

	if len(options.Services) != 0 {
		project, err = project.WithSelectedServices(options.Services, types.IncludeDependents)
		if err != nil {
			return nil, err
		}
	}
	return project, nil
}
```

--------------------------------

### Fluentd logging driver configuration with depends_on restart

Source: https://github.com/docker/compose/blob/main/internal/e2e/testdata/TestLoggingDriver/compose.yaml

The only fluentd-related code in the repo: an e2e test fixture showing how a compose service configures the fluentd Docker log driver via the `logging` section (driver + fluentd-address option), and `depends_on` with `condition: service_started` and `restart: true` so the app waits for the fluentd/fluent-bit collector. The repo contains no async/healthcheck fluentd logging code.

```yaml
  app:
    image: alpine
    init: true
    command: sleep infinity
    depends_on:
      fluentbit:
        condition: service_started
        restart: true
    logging:
      driver: fluentd
      options:
        fluentd-address: ${HOST:-127.0.0.1}:24224
```

--------------------------------

### Restart runs in dependency order, waiting for each dependency's condition again before restarting its dependent

Source: https://github.com/docker/compose/blob/main/pkg/compose/restart.go

restart() walks the (already trimmed) project in dependency order and, for every service, calls waitDependencies on its DependsOn first: so when a dependent declares depends_on with restart: true, the dependency is restarted first and the dependent is only restarted once the dependency's condition (e.g. service_healthy) holds again. This is the runtime behavior of the depends_on restart option during `docker compose restart`.

```go
	return depgraph.InDependencyOrder(ctx, project, func(c context.Context, service string) error {
		config := project.Services[service]
		err := s.waitDependencies(ctx, project, service, config.DependsOn, containers)
		if err != nil {
			return err
		}

		return concurrency.ForEach(ctx, limiter, containers.filter(isService(service)), func(ctx context.Context, ctr container.Summary) error {
			return s.restartContainer(ctx, project.Services[service], ctr, options)
		})
	})
}
```

--------------------------------

### Production Compose file: healthcheck, image, depends_on with restart

Source: https://github.com/docker/compose/blob/main/pkg/e2e/fixtures/restart-test/compose-depends-on.yaml

A real Compose file used in e2e tests showing production patterns: image-based services, healthcheck with test/interval/timeout/retries, depends_on with condition: service_healthy and restart: true for dependency restart propagation, init for signal handling, and stop_signal for graceful shutdown.

```yaml
services:
  with-restart:
    image: nginx:alpine
    init: true
    command: tail -f /dev/null
    stop_signal: SIGTERM
    depends_on:
      nginx: {condition: service_healthy, restart: true}

  no-restart:
    image: nginx:alpine
    init: true
    command: tail -f /dev/null
    stop_signal: SIGTERM
    depends_on:
      nginx: { condition: service_healthy }

  nginx:
    image: nginx:alpine
    labels:
      TEST: ${LABEL:-test}
    stop_signal: SIGTERM
    healthcheck:
      test:     "echo | nc -w 5 localhost:80"
      interval: 2s
      timeout:  1s
      retries:  10
```
