# prometheus-client — Counter Gauge Histogram start_http_server metrics

- Category: DevOps_Docker_Caddy_Testing
- Library ID: /prometheus/client_python
- Source: Context7 MCP

### Start HTTP server with start_http_server

Source: https://github.com/prometheus/client_python/blob/master/docs/content/exporting/http/_index.md

Starts an HTTP server in a daemon thread on the given port to expose metrics. Visit http://localhost:8000/ to view the metrics.

```python
from prometheus_client import start_http_server

start_http_server(8000)
```

--------------------------------

### Real-world Example: HTTP Request Latency

Source: https://github.com/prometheus/client_python/blob/master/docs/content/instrumenting/histogram.md

Tracks HTTP request latency with custom buckets and labels. Uses the time() context manager to measure request handling. Starts an HTTP server to expose metrics at /metrics.

```python
from prometheus_client import Histogram, start_http_server

REQUEST_LATENCY = Histogram(
    'request_duration_seconds',
    'HTTP request latency',
    labelnames=['method', 'endpoint'],
    namespace='myapp',
    buckets=[.01, .05, .1, .25, .5, 1, 2.5, 5],
)

def handle_request(method, endpoint):
    with REQUEST_LATENCY.labels(method=method, endpoint=endpoint).time():
        # ... handle the request ...
        pass

if __name__ == '__main__':
    start_http_server(8000)  # exposes metrics at http://localhost:8000/metrics
    # ... start your application ...
```

--------------------------------

### Histogram > Real-world example

Source: https://github.com/prometheus/client_python/blob/master/docs/content/instrumenting/histogram.md

Tracking HTTP request latency with custom buckets tuned to the workload:

```python
from prometheus_client import Histogram, start_http_server

REQUEST_LATENCY = Histogram(
    'request_duration_seconds',
    'HTTP request latency',
    labelnames=['method', 'endpoint'],
    namespace='myapp',
    buckets=[.01, .05, .1, .25, .5, 1, 2.5, 5],
)

def handle_request(method, endpoint):
    with REQUEST_LATENCY.labels(method=method, endpoint=endpoint).time():
        # ... handle the request ...
        pass

if __name__ == '__main__':
    start_http_server(8000)  # exposes metrics at http://localhost:8000/metrics
    # ... start your application ...
```

This produces time series like:
```
myapp_request_duration_seconds_bucket{method="GET",endpoint="/api/users",le="0.1"} 42
myapp_request_duration_seconds_sum{method="GET",endpoint="/api/users"} 3.7
myapp_request_duration_seconds_count{method="GET",endpoint="/api/users"} 50
```

--------------------------------

### Real-world example: tracking connections and queue depth

Source: https://github.com/prometheus/client_python/blob/master/docs/content/instrumenting/gauge.md

Shows how to track active database connections and queue depth using Gauge with set_function and start_http_server.

```python
from prometheus_client import Gauge, start_http_server

ACTIVE_CONNECTIONS = Gauge(
    'connections_active',
    'Number of active database connections',
    namespace='myapp',
)
QUEUE_SIZE = Gauge(
    'job_queue_size',
    'Number of jobs waiting in the queue',
    namespace='myapp',
)

job_queue = []
QUEUE_SIZE.set_function(lambda: len(job_queue))

def acquire_connection():
    ACTIVE_CONNECTIONS.inc()

def release_connection():
    ACTIVE_CONNECTIONS.dec()

if __name__ == '__main__':
    start_http_server(8000)  # exposes metrics at http://localhost:8000/metrics
    # ... start your application ...
```

--------------------------------

### Track HTTP requests with Counter and labels

Source: https://github.com/prometheus/client_python/blob/master/docs/content/instrumenting/counter.md

Real-world example tracking HTTP requests by method and status code. Uses counters with labels and count_exceptions as a context manager. Starts an HTTP server on port 8000 to expose metrics.

```python
from prometheus_client import Counter, start_http_server

REQUESTS = Counter(
    'requests_total',
    'Total HTTP requests received',
    labelnames=['method', 'status'],
    namespace='myapp',
)
EXCEPTIONS = Counter(
    'exceptions_total',
    'Total unhandled exceptions',
    labelnames=['handler'],
    namespace='myapp',
)

def handle_request(method, handler):
    with EXCEPTIONS.labels(handler=handler).count_exceptions():
        # ... process the request ...
        status = '200'
    REQUESTS.labels(method=method, status=status).inc()

if __name__ == '__main__':
    start_http_server(8000)  # exposes metrics at http://localhost:8000/metrics
    # ... start your application ...
```
