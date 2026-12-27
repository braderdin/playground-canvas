# kubernetes — kubectl deployment service ingress configmap secret

- Category: IDE_Testing_Packaging_Infra
- Library ID: /websites/kubernetes_io
- Source: Context7 MCP

### Create a ConfigMap from a literal value with kubectl create configmap

Source: https://kubernetes.io/docs/tutorials/configuration/updating-configuration-via-a-configmap/

Creates a ConfigMap named `color` with the key `color` set to `red`. This ConfigMap is later consumed by the Deployment's helper container.

```shell
kubectl create configmap color --from-literal=color=red
```

--------------------------------

### kubectl reference

Source: https://kubernetes.io/docs/reference/kubectl/generated/

- `kubectl create clusterrole` — Create a cluster role
- `kubectl create clusterrolebinding` — Create a cluster role binding for a particular cluster role
- `kubectl create configmap` — Create a config map from a local file, directory or literal value
- `kubectl create cronjob` — Create a cron job with the specified name
- `kubectl create deployment` — Create a deployment with the specified name
- `kubectl create ingress` — Create an ingress with the specified name
- `kubectl create job` — Create a job with the specified name
- `kubectl create namespace` — Create a namespace with the specified name
- `kubectl create poddisruptionbudget` — Create a pod disruption budget with the specified name
- `kubectl create priorityclass` — Create a priority class with the specified name
- `kubectl create quota` — Create a quota with the specified name
- `kubectl create role` — Create a role with single rule
- `kubectl create rolebinding` — Create a role binding for a particular role or cluster role
- `kubectl create secret` — Create a secret using a specified subcommand
- `kubectl create secret docker-registry` — Create a secret for use with a Docker registry
- `kubectl create secret generic` — Create a secret from a local file, directory, or literal value
- `kubectl create secret tls` — Create a TLS secret
- `kubectl create service` — Create a service using a specified subcommand
- `kubectl create service clusterip` — Create a ClusterIP service
- `kubectl create service externalname` — Create an ExternalName service
- `kubectl create service loadbalancer` — Create a LoadBalancer service
- `kubectl create service nodeport` — Create a NodePort service
- `kubectl create serviceaccount` — Create a service account with the specified name
- `kubectl create token` — Request a service account token

--------------------------------

### Expose the Deployment as a Service with kubectl expose

Source: https://kubernetes.io/docs/tutorials/configuration/updating-configuration-via-a-configmap/

Creates a Service named `configmap-service` on port 8080 targeting container port 80.

```shell
kubectl expose deployment configmap-two-containers --name=configmap-service --port=8080 --target-port=80
```

--------------------------------

### kubectl create ingress

Source: https://kubernetes.io/docs/reference/kubectl/generated/kubectl_create/kubectl_create_ingress/

Creates an ingress with the specified name. The command accepts rules mapping hosts and paths to services, optional TLS configuration, ingress class, annotations, and a default backend.

```APIDOC
## kubectl create ingress

### Description
Create an ingress with the specified name.

### Synopsis
```
kubectl create ingress NAME --rule=host/path=service:port[,tls[=secret]]
```

### Parameters
- **NAME** (string) - Required - Name of the ingress to create.
- **--rule** (string) - Required - Rule in the form `host/path=service:port[,tls[=secret]]`. May be specified multiple times.
- **--class** (string) - Optional - Ingress class name.
- **--annotation** (string) - Optional - Annotation to apply to the ingress in `key=value` form. May be specified multiple times.
- **--default-backend** (string) - Optional - Default backend in the form `service:port`.

### Examples
```
# Create a single ingress called 'simple' that directs requests to foo.com/bar to svc
# svc1:8080 with a TLS secret "my-cert"
kubectl create ingress simple --rule="foo.com/bar=svc1:8080,tls=my-cert"

# Create a catch all ingress of "/path" pointing to service svc:port and Ingress Class as "otheringress"
kubectl create ingress catch-all --class=otheringress --rule="/path=svc:port"

# Create an ingress with two annotations: ingress.annotation1 and ingress.annotations2
kubectl create ingress annotated --class=default --rule="foo.com/bar=svc:port" \
--annotation ingress.annotation1=foo \
--annotation ingress.annotation2=bla

# Create an ingress with the same host and multiple paths
kubectl create ingress multipath --class=default \
--rule="foo.com/=svc:port" \
--rule="foo.com/admin/=svcadmin:portadmin"

# Create an ingress with multiple hosts and the pathType as Prefix
kubectl create ingress ingress1 --class=default \
--rule="foo.com/path*=svc:8080" \
--rule="bar.com/admin*=svc2:http"

# Create an ingress with TLS enabled using the default ingress certificate and different path types
kubectl create ingress ingtls --class=default \
--rule="foo.com/=svc:https,tls" \
--rule="foo.com/path/subpath*=othersvc:8080"

# Create an ingress with TLS enabled using a specific secret and pathType as Prefix
kubectl create ingress ingsecret --class=default \
--rule="foo.com/*=svc:8080,tls=secret1"

# Create an ingress with a default backend
kubectl create ingress ingdefault --class=default \
--default-backend=defaultsvc:http \
--rule="foo.com/*=svc:8080,tls=secret1"
```
```

--------------------------------

### Create an ingress with TLS using a specific secret and Prefix pathType

Source: https://kubernetes.io/docs/reference/generated/kubectl/kubectl-commands

Enables TLS with secret1 and uses a trailing '*' to set pathType=Prefix.

```shell
kubectl create ingress ingsecret --class=default \
--rule="foo.com/*=svc:8080,tls=secret1"
```
