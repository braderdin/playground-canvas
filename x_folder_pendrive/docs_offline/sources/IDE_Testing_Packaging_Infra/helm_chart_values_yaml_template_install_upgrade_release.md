# helm — chart values.yaml template install upgrade release

- Category: IDE_Testing_Packaging_Infra
- Library ID: /helm/helm-www
- Source: Context7 MCP

### Values Files

Source: https://github.com/helm/helm-www/blob/main/docs/chart_template_guide/values_files.mdx

In the previous section we looked at the built-in objects that Helm templates
offer. One of the built-in objects is `Values`. This object provides access to
values passed into the chart. Its contents come from multiple sources:

- The `values.yaml` file in the chart
- If this is a subchart, the `values.yaml` file of a parent chart
- A values file is passed into `helm install` or `helm upgrade` with the `-f`
  flag (`helm install -f myvals.yaml ./mychart`)
- Individual parameters are passed with `--set` (such as `helm install --set foo=bar
  ./mychart`)

The list above is in order of specificity: `values.yaml` is the default, which
can be overridden by a parent chart's `values.yaml`, which can in turn be
overridden by a user-supplied values file, which can in turn be overridden by
`--set` parameters.

--------------------------------

### Upgrade a Helm release with a values file using helm upgrade -f

Source: https://github.com/helm/helm-www/blob/main/docs/intro/using_helm.mdx

Upgrades an existing release using a new YAML values file. The example upgrades the happy-panda release with the bitnami/wordpress chart and panda.yaml.

```console
$ helm upgrade -f panda.yaml happy-panda bitnami/wordpress
```

--------------------------------

### Getting Started > Charts

Source: https://github.com/helm/helm-www/blob/main/docs/chart_template_guide/getting_started.md

As described in the [Charts Guide](/topics/charts.mdx), Helm charts are
structured like this:

The `templates/` directory is for template files. When Helm evaluates a chart,
it will send all of the files in the `templates/` directory through the template
rendering engine. It then collects the results of those templates and sends them
on to Kubernetes.

The `values.yaml` file is also important to templates. This file contains the
_default values_ for a chart. These values may be overridden by users during
`helm install` or `helm upgrade`.

The `Chart.yaml` file contains a description of the chart. You can access it
from within a template.

The `charts/` directory _may_ contain other charts
(which we call _subcharts_). Later in this guide we will see how those work when
it comes to template rendering.

--------------------------------

### Values templating example inside a chart template

Source: https://github.com/helm/helm-www/blob/main/docs/chart_template_guide/values_files.mdx

A worked values-templating example from the Chart Template Guide (charts are created with `helm create`, i.e. Chart.yaml `apiVersion: v2`): values.yaml sets `favoriteDrink: coffee`, and the template accesses it via the `.Values` object as `{{ .Values.favoriteDrink }}`, which is then rendered into the manifest (and overridable with `--set`).

```yaml
apiVersion: v1
kind: ConfigMap
metadata:
  name: {{ .Release.Name }}-configmap
data:
  myvalue: "Hello World"
  drink: {{ .Values.favoriteDrink }}
```

--------------------------------

### Render chart templates with helm install --dry-run

Source: https://github.com/helm/helm-www/blob/main/docs/topics/library_charts.md

Tests and displays the rendered ConfigMap manifest and computed values prior to installing the release.

```console
$ helm install mydemo mychart/ --debug --dry-run
install.go:159: [debug] Original chart version: ""
install.go:176: [debug] CHART PATH: /root/test/helm-charts/mychart

NAME: mydemo
LAST DEPLOYED: Tue Mar  3 17:48:47 2020
NAMESPACE: default
STATUS: pending-install
REVISION: 1
TEST SUITE: None
USER-SUPPLIED VALUES:
{}

COMPUTED VALUES:
affinity: {}
fullnameOverride: ""
image:
  pullPolicy: IfNotPresent
  repository: nginx
imagePullSecrets: []
ingress:
  annotations: {}
  enabled: false
  hosts:
  - host: chart-example.local
    paths: []
  tls: []
mylibchart:
  global: {}
nameOverride: ""
nodeSelector: {}
podSecurityContext: {}
replicaCount: 1
resources: {}
securityContext: {}
service:
  port: 80
  type: ClusterIP
serviceAccount:
  annotations: {}
  create: true
  name: null
tolerations: []

HOOKS:
MANIFEST:
---
# Source: mychart/templates/configmap.yaml
apiVersion: v1
data:
  myvalue: Hello World
kind: ConfigMap
metadata:
  labels:
    app: mychart
    chart: mychart-0.1.0
    release: mydemo
  name: mychart-mydemo
```
