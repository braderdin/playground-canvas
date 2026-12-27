# sentry-sdk — before_send set_tag breadcrumbs traces_sample_rate

- Category: Observability_Logging_Tracing
- Library ID: /websites/sentry_io_platforms_python
- Source: Context7 MCP

### Set uniform trace sample rate with traces_sample_rate

Source: https://docs.sentry.io/platforms/python/sampling/

Configure the Sentry Python SDK to sample 25% of traces by setting traces_sample_rate to 0.25. By default, neither traces_sample_rate nor traces_sampler is set, so no spans are sent to Sentry.

```python
sentry_sdk.init(
    # ...
    traces_sample_rate=0.25,
)
```

--------------------------------

### Set uniform sample rate with traces_sample_rate

Source: https://docs.sentry.io/platforms/python/tracing/configure-sampling/

Use traces_sample_rate to set a uniform sampling probability for all service spans (transactions in SDK 2.x). The value must be between 0.0 and 1.0 inclusive; for example, 0.25 means each span is sampled with 25% probability.

```python
sentry_sdk.init(
    # ...

    # Set traces_sample_rate to 1.0 to capture 100%
    # of service spans for tracing.
    # We recommend adjusting this value in production.
    traces_sample_rate=1.0,
)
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

### before_send

Source: https://docs.sentry.io/platforms/python/configuration/options/

A function called with the event payload before sending. It can return a modified event object or None to skip reporting the event, useful for manual PII stripping.

```APIDOC
## before_send

### Description
A function called with the event payload before sending. It can return a modified event object or None to skip reporting the event, useful for manual PII stripping.

### Parameters
- **event** (object) - The event payload.

### Returns
- **event** (object) - Modified event object, or `None` to skip reporting.

### Notes
- By the time `before_send` is executed, all scope data has already been applied to the event. Further modification of the scope won't have any effect.
```

--------------------------------

### Customize breadcrumbs with before_breadcrumb hook

Source: https://docs.sentry.io/platforms/python/enriching-events/breadcrumbs/

Use to modify or discard breadcrumbs before they are sent. The hook receives an assembled breadcrumb and a hint object; returning None discards the breadcrumb. Configure it via sentry_sdk.init's before_breadcrumb parameter.

```python
import sentry_sdk
from sentry_sdk.types import Breadcrumb, BreadcrumbHint

def before_breadcrumb(crumb: Breadcrumb, hint: BreadcrumbHint) -> Breadcrumb | None:
    if crumb['category'] == 'a.spammy.Logger':
        return None

    return crumb

sentry_sdk.init(
    # ...
    before_breadcrumb=before_breadcrumb,
)

```
