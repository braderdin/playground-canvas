# docker — buildx cache mount non-root user entrypoint cmd

- Category: DevOps_Docker_Caddy_Testing
- Library ID: /docker/compose
- Source: Context7 MCP

### Non-root user and supplementary groups forwarded to the container

Source: https://github.com/docker/compose/blob/main/pkg/compose/create.go

Compose passes the service's `user:` value as the container's User (so the container can run as a non-root user) and forwards the service's `group_add:` entries as HostConfig.GroupAdd, i.e. the supplementary groups the non-root user is launched with. Omitted middle lines marked with // ....

```go
	containerConfig := container.Config{
		Hostname:        service.Hostname,
		Domainname:      service.DomainName,
		User:            service.User,
// ...
		Isolation:      container.Isolation(service.Isolation),
		Runtime:        service.Runtime,
		LogConfig:      logConfig,
		GroupAdd:       service.GroupAdd,
```

--------------------------------

### Options

Source: https://github.com/docker/compose/blob/main/docs/reference/compose_run.md

| Name | Type | Default | Description |
|:---|:---|:---|:---|
| `--build` | `bool` | | Build image before starting container |
| `--cap-add` | `list` | | Add Linux capabilities |
| `--cap-drop` | `list` | | Drop Linux capabilities |
| `-d`, `--detach` | `bool` | | Run container in background and print container ID |
| `--dry-run` | `bool` | | Execute command in dry run mode |
| `--entrypoint` | `string` | | Override the entrypoint of the image |
| `-e`, `--env` | `stringArray` | | Set environment variables |
| `--env-from-file` | `stringArray` | | Set environment variables from file |
| `-i`, `--interactive` | `bool` | `true` | Keep STDIN open even if not attached |
| `-l`, `--label` | `stringArray` | | Add or override a label |
| `--name` | `string` | | Assign a name to the container |
| `--no-deps` | `bool` | | Don't start linked services |
| `--no-recreate` | `bool` | | If dependent containers already exist, don't recreate them, even if their configuration diverged |
| `-T`, `--no-tty` | `bool` | `true` | Disable pseudo-TTY allocation (default: auto-detected) |
| `-p`, `--publish` | `stringArray` | | Publish a container's port(s) to the host |
| `--pull` | `string` | `policy` | Pull image before running ("always"\|"missing"\|"never") |
| `-q`, `--quiet` | `bool` | | Don't print anything to STDOUT |
| `--quiet-build` | `bool` | | Suppress progress output from the build process |
| `--quiet-pull` | `bool` | | Pull without printing progress information |
| `--remove-orphans` | `bool` | | Remove containers for services not defined in the Compose file |
| `--rm` | `bool` | | Automatically remove the container when it exits |
| `-P`, `--service-ports` | `bool` | | Run command with all service's ports enabled and mapped to the host |
| `--use-aliases` | `bool` | | Use the service's network useAliases in the network(s) the container connects to |
| `-u`, `--user` | `string` | | Run as specified username or uid |
| `-v`, `--volume` | `stringArray` | | Bind mount a volume |
| `-w`, `--workdir` | `string` | | Working directory inside the container |

--------------------------------

### Build cache and multi-stage named target mapping to bake targets

Source: https://github.com/docker/compose/blob/main/internal/build/bake.go

In the BuildKit (bake) path, Compose maps the service's build.cache_from, build.cache_to and build.target (the multi-stage Dockerfile named target) fields straight into the buildx bake target, so the bake JSON handed to buildx carries cache-from/cache-to/target for the image build.

```go
			CacheFrom:     buildConfig.CacheFrom,
			CacheTo:       buildConfig.CacheTo,
			NetworkMode:   buildConfig.Network,
			NoCacheFilter: buildConfig.NoCacheFilter,
			Platforms:     buildConfig.Platforms,
			Target:        buildConfig.Target,
```
