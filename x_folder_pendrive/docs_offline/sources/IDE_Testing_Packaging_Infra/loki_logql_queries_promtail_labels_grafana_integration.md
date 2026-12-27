# loki — logql queries promtail labels grafana integration

- Category: IDE_Testing_Packaging_Infra
- Library ID: /grafana/loki
- Source: Context7 MCP

### Query logs by container label for Grafana

Source: https://github.com/grafana/loki/blob/main/docs/sources/get-started/quick-start/quick-start.md

Use this LogQL query to view all log lines with the container label `evaluate-loki-grafana-1`.

```logql
{container="evaluate-loki-grafana-1"}
```

--------------------------------

### Simplify LogQL query by adding complexity

Source: https://github.com/grafana/loki/blob/main/docs/sources/shared/troubleshoot-query.md

Start with a basic selector and progressively add filters, parsing, and label filters to isolate query issues. Use this sequence to validate each step of a LogQL query.

```logql
# Start simple
{app="foo"}

# Add filters
{app="foo"} |= "error"

# Add parsing
{app="foo"} |= "error" | json

# Add label filters
{app="foo"} |= "error" | json | level="error"
```

--------------------------------

### Grafana Explore

Source: https://github.com/grafana/loki/blob/main/docs/sources/visualize/grafana.md

To query your logs with Explore:

1. Log into your Grafana instance. If this is your first time running Grafana, the username and password are both defaulted to `admin`.
1. In the Grafana main menu, click **Explore**.
1. Select the Loki data source from the data source menu.
1. You can click **Kick start your query** to select from a list of common queries, or use the **Label filters** to start choosing labels that you want to query. For more information about the Loki query language, refer to the [LogQL section](https://grafana.com/docs/loki/<LOKI_VERSION>/query/).

--------------------------------

### Log stream selector example

Source: https://github.com/grafana/loki/blob/main/docs/sources/query/log_queries/_index.md

A basic log stream selector that includes all log streams with both the label app set to mysql and the label name set to mysql-backup. Only the specified label pairs determine which streams are included.

```logql
{app="mysql",name="mysql-backup"}
```

--------------------------------

### Grafana Loki, frequently asked questions > Where should I start if I'm new to Loki?

Source: https://github.com/grafana/loki/blob/main/docs/sources/_index.md

Start with the [Loki Tutorial](https://grafana.com/docs/loki/latest/get-started/quick-start/tutorial/), which walks you through what Loki is, how it works, and how the components fit together, using an interactive environment. 

- **Try it locally.** The fastest way to experiment is to run Loki in [monolithic (single-binary) mode](https://grafana.com/docs/loki/latest/setup/install/) with a local filesystem backend and send logs to it with [Grafana Alloy](https://grafana.com/docs/alloy/latest/).
- **Understand labels.** Loki's indexing model is label-based, which is different from most logging systems. Read [Labels](https://grafana.com/docs/loki/latest/get-started/labels/) and the [label best practices](https://grafana.com/docs/loki/latest/get-started/labels/bp-labels/) early — how you label your logs directly affects query performance and storage costs.
- **Learn LogQL.** [LogQL](https://grafana.com/docs/loki/latest/query/) is Loki's query language. Start with simple label matchers and line filters, then explore log pipeline stages and metric queries as you need them.
- **Explore with Grafana.** Connect Loki as a [data source in Grafana](https://grafana.com/docs/grafana/latest/datasources/loki/) and use [Explore](https://grafana.com/docs/grafana/latest/explore/) to run ad-hoc queries against your logs.
