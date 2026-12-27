# sentry-sdk — init capture_exception fastapi integrations tracing

- Category: Agent_Frameworks_AI
- Library ID: /websites/sentry_io_platforms_python
- Source: Context7 MCP

### FastApiIntegration Configuration

Source: https://docs.sentry.io/platforms/python/integrations/fastapi/

Configure the FastAPI integration by passing keyword arguments to FastApiIntegration() and StarletteIntegration() in sentry_sdk.init(). Both integrations must be instantiated because FastAPI is based on Starlette.

```APIDOC
## FastApiIntegration Configuration

### Description
Configure the FastAPI integration by passing keyword arguments to FastApiIntegration() and StarletteIntegration() in sentry_sdk.init(). Both integrations must be instantiated because FastAPI is based on Starlette.

### Method
N/A (SDK configuration)

### Parameters
#### Keyword Arguments
- **transaction_style** (string) - Optional - How to name transactions. Default is `"url"`. Only available in SDK versions prior to `3.0`.
- **failed_request_status_codes** (set[int]) - Optional - Set of status codes to report to Sentry. Default is `{*range(500, 600)}`.
- **middleware_spans** (bool) - Optional - Create spans for middleware layers. Default is `False`.
- **http_methods_to_capture** (Tuple[str, ...]) - Optional - HTTP methods that create a service span. Default is `("CONNECT", "DELETE", "GET", "PATCH", "POST", "PUT", "TRACE",)`.

### Example
```python
from sentry_sdk.integrations.starlette import StarletteIntegration
from sentry_sdk.integrations.fastapi import FastApiIntegration

sentry_sdk.init(
    # same as above
    integrations=[
        StarletteIntegration(
            failed_request_status_codes={403, *range(500, 599)},
            http_methods_to_capture=("GET",),
        ),
        FastApiIntegration(
            failed_request_status_codes={403, *range(500, 599)},
            http_methods_to_capture=("GET",),
        ),
    ]
)
```
```

--------------------------------

### Enable tracing with traces_sample_rate in Python SDK

Source: https://docs.sentry.io/platforms/python/tracing/

Configure the Sentry Python SDK to enable tracing by setting traces_sample_rate. A value of 1.0 sends 100% of traces. The highlighted line is added to the existing init call.

```python
import sentry_sdk

sentry_sdk.init(
    dsn="https://<key>@o<orgId>.ingest.sentry.io/<projectId>",
    # Check https://docs.sentry.io/platforms/python/data-management/data-collected/ to configure what data is collected
    data_collection={
        "user_info": True,
    },
    # Set traces_sample_rate to 1.0 to capture 100%
    # of service spans for tracing.
+   traces_sample_rate=1.0,
)
```

--------------------------------

### Configure FastApiIntegration and StarletteIntegration with failed_request_status_codes and http_methods_to_capture

Source: https://docs.sentry.io/platforms/python/integrations/fastapi/

Add both StarletteIntegration and FastApiIntegration to sentry_sdk.init() to set options. In SDK 3.x and stream mode in SDK 2.x, these options apply to service spans instead of transactions. The example sets failed_request_status_codes to {403, *range(500, 599)} and http_methods_to_capture to ("GET",).

```python
from sentry_sdk.integrations.starlette import StarletteIntegration
from sentry_sdk.integrations.fastapi import FastApiIntegration

sentry_sdk.init(
    # same as above
    integrations=[
        StarletteIntegration(
            failed_request_status_codes={403, *range(500, 599)},
            http_methods_to_capture=("GET",),
        ),
        FastApiIntegration(
            failed_request_status_codes={403, *range(500, 599)},
            http_methods_to_capture=("GET",),
        ),
    ]
)
```

--------------------------------

### Set transaction_style to endpoint for Starlette and FastAPI integrations

Source: https://docs.sentry.io/platforms/python/integrations/fastapi/

Only available in SDK versions prior to 3.0. In SDK 3.x, service spans are always named after the route pattern. With transaction_style="endpoint", the transaction name for the example route will be "product_detail".

```python
  import sentry_sdk
  from sentry_sdk.integrations.starlette import StarletteIntegration
  from sentry_sdk.integrations.fastapi import FastApiIntegration

  sentry_sdk.init(
      # ...
      integrations=[
          StarletteIntegration(
              transaction_style="endpoint",
          ),
          FastApiIntegration(
              transaction_style="endpoint",
          ),
      ],
  )

  app = FastAPI()

  @app.get("/catalog/product/{product_id}")
  async def product_detail(product_id):
      return {...}
```

--------------------------------

### Capture Custom Exception: captureException vs push_scope and capture_exception

Source: https://docs.sentry.io/platforms/python/migration/raven-to-sentry-sdk/

Shows how to capture an exception with extra data. The new SDK uses push_scope to set extra data and capture_exception to report the exception.

```python
try:
    throwing_function()
except Exception:
    client.captureException(extra={'debug': False})
```

```python
with sentry_sdk.push_scope() as scope:
    scope.set_extra('debug', False)

    try:
        throwing_function()
    except Exception as e:
        sentry_sdk.capture_exception(e)
```
