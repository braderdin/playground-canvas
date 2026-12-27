# grafana — dashboard json panels prometheus datasource alerts

- Category: IDE_Testing_Packaging_Infra
- Library ID: /grafana/grafana
- Source: Context7 MCP

### Dashboard resource definition

Source: https://github.com/grafana/grafana/blob/main/docs/sources/developer-resources/api-reference/http-api/examples/curl-examples.md

Save this dashboard resource definition to dashboard.json. Set metadata.annotations["grafana.app/folder"] to the folder's metadata.name (service-health) and place the dashboard model inside spec. Replace <PROMETHEUS_DATASOURCE_UID> with the UID of a Prometheus data source in your instance (or remove datasource and targets to create an empty panel first).

```json
{
  "metadata": {
    "name": "api-latency-overview",
    "annotations": {
      "grafana.app/folder": "service-health"
    }
  },
  "spec": {
    "title": "API Latency Overview",
    "tags": ["api", "production"],
    "timezone": "browser",
    "schemaVersion": 41,
    "time": {
      "from": "now-6h",
      "to": "now"
    },
    "panels": [
      {
        "id": 1,
        "type": "timeseries",
        "title": "Request duration (p95)",
        "gridPos": {
          "h": 8,
          "w": 12,
          "x": 0,
          "y": 0
        },
        "datasource": {
          "type": "prometheus",
          "uid": "<PROMETHEUS_DATASOURCE_UID>"
        },
        "targets": [
          {
            "refId": "A",
            "expr": "histogram_quantile(0.95, sum by (le) (rate(http_request_duration_seconds_bucket[5m])))"
          }
        ]
      }
    ]
  }
}
```

--------------------------------

### Classic dashboard JSON example (v1): panel with gridPos, datasource ref and target expr

Source: https://github.com/grafana/grafana/blob/main/pkg/tests/compat/dashboards/dashboards_test.go

The v1 conversion fixture used by the dashboard compat tests shows the classic dashboard model: title, schemaVersion, and panels carrying id/title/gridPos/type plus targets with refId, expr, and a datasource reference as an object with type and uid (e.g. prometheus or loki).

```go
func v1Spec(_ *testing.T, c content) map[string]any {
	return map[string]any{
		"title":         c.Title,
		"schemaVersion": int64(41),
		"panels": []any{map[string]any{
			"id":      int64(1),
			"title":   c.Panel,
			"gridPos": classicGridPosition(gridPosition{}),
			"type":    c.Viz,
			"targets": []any{map[string]any{
				"refId":      "A",
				"expr":       c.Query,
				"datasource": map[string]any{"type": c.DatasourceType, "uid": c.DatasourceUID},
			}},
		}},
	}
}
```

--------------------------------

### DataSourceRef: how panels and variables reference a datasource by UID

Source: https://github.com/grafana/grafana/blob/main/kinds/dashboard/dashboard_kind.cue

Defines the `#DataSourceRef` type used by panels, rows, annotations, and template variables in the classic JSON model. It shows exactly how a datasource is referenced by `type` and, crucially, by its `uid` (the specific datasource instance), which is the 'datasource UID' part of the question.

```cue
		// Ref to a DataSource instance
		#DataSourceRef: {
			// The plugin type-id
			type?: string

			// Specific datasource instance
			uid?: string
		} @cuetsy(kind="interface") @grafana(TSVeneer="type")
```

--------------------------------

### Provisioned dashboard JSON: stat panel with seconds unit and Prometheus query

Source: https://github.com/grafana/grafana/blob/main/devenv/frontend-service/provisioning/dashboards/dashboards/instance.json

A stat panel from a real file-provisioned dashboard JSON (dashboards provider under conf/provisioning). fieldConfig.defaults.unit 's' renders the Prometheus result (time() - process_start_time_seconds) as a duration in seconds, combined with absolute color thresholds and a lastNotNull stat calculation — covering 'stat panel seconds duration unit', Prometheus queries, and provisioned dashboard JSON structure.

```json
{
  "datasource": {
    "type": "prometheus",
    "uid": "fs-prometheus"
  },
  "fieldConfig": {
    "defaults": {
      "color": {
        "mode": "thresholds"
      },
      "mappings": [],
      "thresholds": {
        "mode": "absolute",
        "steps": [
          {
            "color": "green",
            "value": 0
          }
        ]
      },
      "unit": "s"
    },
    "overrides": []
  },
  "gridPos": {
    "h": 3,
    "w": 3,
    "x": 9,
    "y": 0
  },
  "id": 10,
  "options": {
    "colorMode": "value",
    "graphMode": "area",
    "justifyMode": "auto",
    "orientation": "auto",
    "percentChangeColorMode": "standard",
    "reduceOptions": {
      "calcs": ["lastNotNull"],
      "fields": "",
      "values": false
    },
    "showPercentChange": false,
    "textMode": "auto",
    "wideLayout": true
  },
  "pluginVersion": "12.2.0-pre",
  "targets": [
    {
      "datasource": {
        "type": "prometheus",
        "uid": "fs-prometheus"
      },
      "editorMode": "code",
      "exemplar": false,
      "expr": "time() - process_start_time_seconds{service_name=\"grafana-api\"}",
      "instant": false,
      "legendFormat": "__auto",
      "range": true,
      "refId": "A"
    }
  ],
  "title": "grafana-api process age",
  "type": "stat"
}
```

--------------------------------

### Panel query targets in dashboard JSON schema

Source: https://github.com/grafana/grafana/blob/main/packages/grafana-schema/src/raw/dashboard/x/types.gen.ts

Every panel in a dashboard JSON stores its query targets in a `targets` array. The schema deliberately leaves each target as a plugin-defined record ('Depends on the panel plugin'), which is why datasource-specific fields such as the Prometheus query's `exemplar` option (with its default false) live in the Prometheus datasource plugin's query model rather than in the dashboard schema itself. New panels default to an empty `targets` array.

```typescript
  /**
   * Depends on the panel plugin. See the plugin documentation for details.
   */
  targets?: Array<Record<string, unknown>>;
  // ...
export const defaultPanel: Partial<Panel> = {
  links: [],
  repeatDirection: 'h',
  targets: [],
  transformations: [],
  transparent: false,
};
```
