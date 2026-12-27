# docker — dockerfile multistage compose volumes healthcheck

- Category: DevOps_Docker_Caddy_Testing
- Library ID: /docker/docs
- Source: Context7 MCP

### HEALTHCHECK options including --start-period and --start-interval

Source: https://github.com/docker/docs/blob/main/_vendor/github.com/moby/buildkit/frontend/dockerfile/docs/reference.md

From the Dockerfile reference (vendor buildkit reference used for the docs site's /reference/dockerfile.md): lists all HEALTHCHECK options with defaults, including `--start-period` (grace period for bootstrap; probe failures during it don't count toward retries) and `--start-interval` (frequency of checks during the start period, requires Docker Engine 25.0+). Directly answers the HEALTHCHECK part of the query.

```markdown
The options that can appear before `CMD` are:

- `--interval=DURATION` (default: `30s`)
- `--timeout=DURATION` (default: `30s`)
- `--start-period=DURATION` (default: `0s`)
- `--start-interval=DURATION` (default: `5s`)
- `--retries=N` (default: `3`)

The health check will first run **interval** seconds after the container is
started, and then again **interval** seconds after each previous check completes.
During the **start period**, health checks run at **start interval** frequency
instead.

If a single run of the check takes longer than **timeout** seconds then the check
is considered to have failed. The process performing the check is abruptly stopped
with a `SIGKILL`.

It takes **retries** consecutive failures of the health check for the container
to be considered `unhealthy`.

**start period** provides initialization time for containers that need time to bootstrap.
Probe failure during that period will not be counted towards the maximum number of retries.
However, if a health check succeeds during the start period, the container is considered
started and all consecutive failures will be counted towards the maximum number of retries.

**start interval** is the time between health checks during the start period.
This option requires Docker Engine version 25.0 or later.
```

--------------------------------

### Define a healthcheck with test, interval, timeout, retries, start_period, and start_interval

Source: https://github.com/docker/docs/blob/main/content/reference/compose-file/workload-spec.md

Declares a healthcheck that overrides the Docker image's HEALTHCHECK instruction. Durations are specified as strings like '1m30s'.

```yaml
healthcheck:
  test: ["CMD", "curl", "-f", "http://localhost"]
  interval: 1m30s
  timeout: 10s
  retries: 3
  start_period: 40s
  start_interval: 5s
```

--------------------------------

### Define container health check with HEALTHCHECK CMD

Source: https://github.com/docker/docs/blob/main/_vendor/github.com/moby/buildkit/frontend/dockerfile/docs/reference.md

Checks every five minutes that a web server serves the main page within three seconds. Exit status 0 indicates healthy, 1 unhealthy, and 2 is reserved. Only the last HEALTHCHECK instruction takes effect.

```dockerfile
HEALTHCHECK --interval=5m --timeout=3s \
  CMD curl -f http://localhost/ || exit 1
```

--------------------------------

### Define Redis service and volume in infra.yaml

Source: https://github.com/docker/docs/blob/main/content/manuals/compose/gettingstarted.md

Isolates the Redis service configuration, healthcheck, and persistent volume into a dedicated infrastructure Compose file.

```yaml
services:
  redis:
    image: redis:alpine
    volumes:
      - redis-data:/data
    healthcheck:
      test: ["CMD", "redis-cli", "ping"]
      interval: 5s
      timeout: 3s
      retries: 5
      start_period: 10s

volumes:
  redis-data:
```

--------------------------------

### Compose file with environment interpolation, named volume, and healthcheck

Source: https://github.com/docker/docs/blob/main/content/manuals/compose/gettingstarted.md

The final compose.yaml from the Compose Quickstart combines all three Compose features in one service definition: ${APP_PORT} and ${REDIS_HOST}/${REDIS_PORT} are interpolated from the .env file into ports/environment, the redis service mounts the named volume redis-data (declared under the top-level volumes key), and a redis-cli ping healthcheck gates the web service startup via depends_on with condition: service_healthy.

```yaml
   services:
     web:
       build: .
       ports:
         - "${APP_PORT}:5000"
       environment:
         - REDIS_HOST=${REDIS_HOST}
         - REDIS_PORT=${REDIS_PORT}
       depends_on:
         redis:
           condition: service_healthy
       develop:
         watch:
           - action: sync+restart
             path: .
             target: /code
           - action: rebuild
             path: requirements.txt

     redis:
       image: redis:alpine
       volumes:
         - redis-data:/data
       healthcheck:
         test: ["CMD", "redis-cli", "ping"]
         interval: 5s
         timeout: 3s
         retries: 5
         start_period: 10s

   volumes:
     redis-data:
```
