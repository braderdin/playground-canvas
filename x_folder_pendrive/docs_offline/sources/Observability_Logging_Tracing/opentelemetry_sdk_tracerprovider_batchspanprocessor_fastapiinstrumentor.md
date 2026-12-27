# opentelemetry-sdk — TracerProvider BatchSpanProcessor FastAPIInstrumentor

- Category: Observability_Logging_Tracing
- Library ID: /websites/rs_opentelemetry_sdk
- Source: Context7 MCP

### with_batch_exporter

Source: https://docs.rs/opentelemetry_sdk/latest/opentelemetry_sdk/trace/struct.TracerProviderBuilder.html

Adds a BatchSpanProcessor with the configured exporter to the pipeline. Processors are invoked in the order they are added.

```APIDOC
## with_batch_exporter

### Description
Adds a BatchSpanProcessor with the configured exporter to the pipeline. Processors are invoked in the order they are added.

### Method
`pub fn with_batch_exporter<T: SpanExporter + 'static>(self, exporter: T) -> Self`

### Parameters
- `exporter` (T) - Required - The exporter to be used by the BatchSpanProcessor.

### Returns
A new `Builder` instance with the BatchSpanProcessor added to the pipeline.
```

--------------------------------

### TracerProviderBuilder::with_span_processor

Source: https://docs.rs/opentelemetry_sdk/latest/src/opentelemetry_sdk/trace/provider.rs.html

Adds a custom SpanProcessor to the pipeline. Processors are invoked in the order they are added.

```APIDOC
## with_span_processor

### Description
Adds a custom SpanProcessor to the pipeline. Processors are invoked in the order they are added.

### Method
`pub fn with_span_processor<T: SpanProcessor + 'static>(self, processor: T) -> Self`

### Parameters
- **processor** (T) - Required - The `SpanProcessor` to be added.

### Returns
- **Self** - A new `Builder` instance with the custom `SpanProcessor` added to the pipeline.

### Example
```rust
let provider = SdkTracerProvider::builder()
    .with_span_processor(processor)
    .build();
```
```

--------------------------------

### TracerProviderBuilder::with_batch_exporter

Source: https://docs.rs/opentelemetry_sdk/latest/src/opentelemetry_sdk/trace/provider.rs.html

Adds a BatchSpanProcessor with the configured exporter to the pipeline. Processors are invoked in the order they are added.

```APIDOC
## with_batch_exporter

### Description
Adds a BatchSpanProcessor with the configured exporter to the pipeline. Processors are invoked in the order they are added.

### Method
`pub fn with_batch_exporter<T: SpanExporter + 'static>(self, exporter: T) -> Self`

### Parameters
- **exporter** (T) - Required - The exporter to be used by the BatchSpanProcessor.

### Returns
- **Self** - A new `Builder` instance with the BatchSpanProcessor added to the pipeline.

### Example
```rust
let provider = SdkTracerProvider::builder()
    .with_batch_exporter(exporter)
    .build();
```
```

--------------------------------

### BatchSpanProcessor

Source: https://docs.rs/opentelemetry_sdk/latest/opentelemetry_sdk/trace/index.html

Collects finished spans in a buffer and exports them in batches to the configured SpanExporter. Ideal for high-throughput environments.

```APIDOC
## BatchSpanProcessor

### Description
Collects finished spans in a buffer and exports them in batches to the configured `SpanExporter`. Ideal for high-throughput environments.

### Usage
- Configure via `BatchSpanProcessorBuilder`.
- Uses a dedicated background thread to manage and export spans asynchronously.
```

--------------------------------

### BatchSpanProcessor

Source: https://docs.rs/opentelemetry_sdk/latest/src/opentelemetry_sdk/trace/span_processor.rs.html

/// The `BatchSpanProcessor` collects finished spans in a buffer and exports them
/// in batches to the configured `SpanExporter`. This processor is ideal for
/// high-throughput environments, as it minimizes the overhead of exporting spans
/// individually. It uses a **dedicated background thread** to manage and export spans
/// asynchronously, ensuring that the application's main execution flow is not blocked.
///
/// This processor supports the following configurations:
/// - **Queue size**: Maximum number of spans that can be buffered.
/// - **Batch size**: Maximum number of spans to include in a single export.
/// - **Scheduled delay**: Frequency at which the batch is exported.
///
/// When using this processor with the OTLP Exporter, the following exporter
/// features are supported:
/// - `grpc-tonic`: Requires `TracerProvider` to be created within a tokio runtime.
/// - `reqwest-blocking-client`: Works with a regular `main` or `tokio::main`.
///
/// In other words, async HTTP clients like `reqwest-client` and `hyper-client`
/// are not supported by this default processor. The OTLP HTTP exporter chooses
/// its default HTTP client from enabled crate features and cannot tell which
/// processor will drive it. If your dependency graph enables async HTTP client
/// features, either pass an explicit blocking client for this processor or use
/// the experimental async-runtime batch span processor.
///
/// `BatchSpanProcessor` buffers spans in memory and exports them in batches. An
/// export is triggered when `max_export_batch_size` is reached or every
/// `scheduled_delay` milliseconds. Users can explicitly trigger an export using
/// the `force_flush` method. Shutdown also triggers an export of all buffered
/// spans and is recommended to be called before the application exits to ensure
/// all buffered spans are exported.
///
/// **Warning**: When using tokio's current-thread runtime, `shutdown()`, which
/// is a blocking call ,should not be called from your main thread. This can
/// cause deadlock. Instead, call `shutdown()` from a separate thread or use
/// tokio's `spawn_blocking`.
