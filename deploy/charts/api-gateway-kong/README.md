# API Gateway - Kong - ILM

> This repository is part of the commercial open-source project ILM. You can find more information about the project at [ILM](https://github.com/OmniTrustILM/ilm) repository, including the contribution guide.

This is the [Helm](https://helm.sh/) chart of the API gateway Kong. The umbrella chart [`ilm`](https://github.com/OmniTrustILM/helm-charts/tree/main/charts/ilm) installs it as the dependency `apiGateway`: there, set the values of this chart under the key `apiGateway` and the `global` values at the top level. The sections below install the chart alone.

## Prerequisites
- A Kubernetes version that the Kubernetes project still maintains
- Helm 3.8.0+

## Using this Chart

### Installation

**Create namespace**

We’ll need to define a Kubernetes namespace where the resources created by the Chart should be installed:
```bash
kubectl create namespace ilm
```

**Create `values.yaml`**

> **Note**
> You can also use `--set` options to apply configuration for the chart.

Copy the default `values.yaml` from the Helm chart and modify the values accordingly:
```bash
helm show values oci://hub.omnitrustregistry.com/ilm-helm/api-gateway-kong --version <version> > values.yaml
```
Now edit the `values.yaml` according to your desired state. See [Configurable parameters](#configurable-parameters) for more information.

**Install**

For the basic installation, run:
```bash
helm install --namespace ilm -f values.yaml ilm-api-gateway-kong oci://hub.omnitrustregistry.com/ilm-helm/api-gateway-kong --version <version>
```

Replace `<version>` with a released version of the chart. Without `--version`, Helm takes the newest version without a suffix, so it does not find a release of the chart alone, which has a version such as `X.Y.Z-1`.

**Save your configuration**

Always make sure you save the `values.yaml` and all `--set` and `--set-file` options you used. You will need to use the same options when you upgrade to new versions with Helm. In case you are changing the configuration, save the new configuration.

### Upgrade

> **Warning**
> Be sure that you always save your previous configuration!

For upgrading the installation, update your configuration and run:
```bash
helm upgrade --namespace ilm -f values.yaml ilm-api-gateway-kong oci://hub.omnitrustregistry.com/ilm-helm/api-gateway-kong --version <version>
```

This chart no longer has the values `autoscaling.minReplicas`, `autoscaling.maxReplicas`, `autoscaling.targetCPUUtilizationPercentage` and `config.default`. Nothing read them; remove them from your `values.yaml`.

`nodeSelector`, `tolerations` and `affinity` now apply to the pod. If your `values.yaml` already has one of them, it takes effect with the upgrade.

With `global.messaging.remoteAccess`, the public address of the RabbitMQ management interface stays `https://<host>/mq`, but the gateway no longer removes `/mq` from the path, because RabbitMQ now handles the prefix itself. Upgrade the `messaging-rabbitmq` chart together with this one.

### Uninstall

You can use the `helm uninstall` command to uninstall the application:
```bash
helm uninstall --namespace ilm ilm-api-gateway-kong
```

## Configurable parameters

You can find current values in the [values.yaml](values.yaml).
You can also specify each parameter using the `--set` or `--set-file` argument to `helm install`.

### Global parameters

Global values are used to define common parameters for the chart and all its sub-charts by exactly the same name.

| Parameter                                 | Default value | Description                                                        |
|-------------------------------------------|---------------|--------------------------------------------------------------------|
| global.replicaCount                       | `1`           | Number of replicas. The default `1` takes precedence over `replicaCount` |
| global.config.enabled                     | `false`       | Set to `true` by the `ilm` chart: Kong then reads its configuration from `global-configmap` of that chart. Leave `false` when you install the chart alone |
| global.image.registry                     | `""`          | Global docker registry name                                        |
| global.image.repository                   | `""`          | Global docker image repository name                                |
| global.image.pullSecrets                  | `[]`          | Global array of secret names for image pull                        |
| global.volumes.ephemeral.type             | `""`          | Global ephemeral volume type to be used                            |
| global.volumes.ephemeral.sizeLimit        | `""`          | Global ephemeral volume size limit                                 |
| global.volumes.ephemeral.storageClassName | `""`          | Global ephemeral volume storage class name for `storage` type      |
| global.volumes.ephemeral.custom           | `{}`          | Global custom definition of the ephemeral volume for `custom` type |
| global.hostName                           | `""`          | Not read by this chart                                             |
| global.auth.header.certificate            | not set       | Name of the header with the client certificate. Without a value, the chart uses `ssl-client-cert` |
| global.feAdministrator.enabled            | `true`        | `false` removes the route to the Administrator Interface. With `config.custom`, remove the route there |
| global.keycloak.enabled                   | `false`       | Enables internal Keycloak for authentication                       |
| global.mcp.enabled                        | `false`       | Enables external access to the MCP server                          |
| global.messaging.remoteAccess             | `false`       | Enable remote access to the RabbitMQ management interface under `/mq` |
| global.initContainers                     | `[]`          | Global init containers                                             |
| global.sidecarContainers                  | `[]`          | Global sidecar containers                                          |
| global.additionalVolumes                  | `[]`          | Global additional volumes                                          |
| global.additionalVolumeMounts             | `[]`          | Global additional volume mounts                                    |
| global.additionalPorts                    | `[]`          | Global additional ports                                            |
| global.additionalEnv.variables            | `[]`          | Global additional environment variables                            |
| global.additionalEnv.secrets              | `[]`          | Global additional environment secrets                              |
| global.additionalEnv.configMaps           | `[]`          | Global additional environment config maps                          |

### Local parameters

The following values may be configured:

| Parameter                                    | Default value                | Description                                                                                                            |
|----------------------------------------------|------------------------------|------------------------------------------------------------------------------------------------------------------------|
| nameOverride                                 | `api-gateway-kong`                           | Override for the chart name. Used as the `app.kubernetes.io/name` selector label value and as input to the fullname helper. Pinned to keep selectors stable across chart renames; changing this requires manual cleanup of existing Deployments. |
| fullnameOverride                             | `""`                                         | Override for the fully qualified app name.                                                                             |
| image.registry                               | `hub.omnitrustregistry.com`                  | Docker registry name for the image                                                                                     |
| image.repository                             | `ilm`                 | Docker image repository name                                                                                           |
| image.name                                   | `kong`            | Docker image name                                                                                                      |
| image.tag                                    | `3.9.5`                      | Docker image tag                                                                                                       |
| image.digest                                 | `""`                         | Docker image digest, will override tag if specified                                                                    |
| image.pullPolicy                             | `IfNotPresent`               | Image pull policy                                                                                                      |
| image.pullSecrets                            | `[]`                         | Array of secret names for image pull                                                                                   |
| image.command                                | `[]`                         | Override the default command                                                                                           |
| image.args                                   | `[]`                         | Override the default args                                                                                              |
| image.securityContext.runAsNonRoot           | `true`                       | Run the container as non-root user                                                                                     |
| image.securityContext.readOnlyRootFilesystem | `true`                       | Run the container with read-only root filesystem                                                                       |
| image.resources                              | `{}`                         | The resources for the container                                                                                        |
| curl.image.*                                 | see `values.yaml`            | Image of the `helm test` Pod. Only `registry`, `repository`, `name`, `tag` and `digest` are read                       |
| podLabels                                    | `{}`                         | Additional labels for the pod                                                                                          |
| podAnnotations                               | `{}`                         | Additional annotations for the pod                                                                                     |
| podSecurityContext                           | `{}`                         | Pod security context                                                                                                   |
| nodeSelector                                 | `{}`                         | Node selector of the pod                                                                                               |
| tolerations                                  | `[]`                         | Tolerations of the pod                                                                                                 |
| affinity                                     | `{}`                         | Affinity of the pod                                                                                                    |
| autoscaling.enabled                          | `false`                      | Leaves `replicas` out of the Deployment, so that an autoscaler of your own controls it. This chart does not render an autoscaler |
| replicaCount                                 | `1`                          | Number of replicas, used only when `global.replicaCount` is empty (`""`)                                                         |
| volumes.ephemeral.type                       | `memory`                     | Ephemeral volume type to be used                                                                                       |
| volumes.ephemeral.sizeLimit                  | `"10Mi"`                     | Ephemeral volume size limit                                                                                            |
| volumes.ephemeral.storageClassName           | `""`                         | Ephemeral volume storage class name for `storage` type                                                                 |
| volumes.ephemeral.custom                     | `{}`                         | Custom definition of the ephemeral volume for `custom` type                                                            |
| logging.level                                | `"info"`                     | Allowed values are `debug`, `info`, `notice`, `warn`, `error`, `crit`, `alert`, or `emerg`                             |
| logging.request                              | `false`                      | Enable logging of request and response body for debugging                                                              |
| service.type                                 | `"ClusterIP"`                | Type of the service that is exposed                                                                                    |
| service.admin.port                           | `8001`                       | Port number of the exposed admin service                                                                               |
| service.admin.nodePort                       | `""`                         | Node port to be exposed for admin service (only works with `service.type: NodePort`)                                   |
| service.consumer.port                        | `8000`                       | Port number of the exposed consumer service                                                                            |
| service.consumer.nodePort                    | `""`                         | Node port to be exposed for consumer service (only works with `service.type: NodePort`)                                |
| service.status.port                          | `8100`                       | Port number of the exposed status service                                                                              |
| service.status.nodePort                      | `""`                         | Node port to be exposed for status service (only works with `service.type: NodePort`)                                  |
| backend.core.service.name                    | `"core-service"`             | Name of the Core service                                                                                               |
| backend.core.service.port                    | `8080`                       | Port number of the Core service                                                                                        |
| backend.core.service.apiUrl                  | `"/api"`                     | Base URL of the API requests                                                                                           |
| backend.mcp.service.name                     | `"mcp-server-service"`       | Name of the MCP server service                                                                                         |
| backend.mcp.service.port                     | `8080`                       | Port number of the MCP server service                                                                                  |
| backend.fe.service.name                      | `"fe-administrator-service"` | Name of the front end service                                                                                          |
| backend.fe.service.port                      | `8080`                       | Port number of the front end service                                                                                   |
| backend.fe.service.baseUrl                   | `"/administrator"`           | URL of the frontend application                                                                                        |
| backend.fe.service.apiUrl                    | `"/api"`                     | Not read by this chart                                                                                                 |
| backend.fe.service.loginUrl                  | `"/login"`                   | URL of the login page                                                                                                  |
| backend.fe.service.logoutUrl                 | `"/logout"`                  | URL of the logout page                                                                                                 |
| cors.enabled                                 | `false`                      | Whether CORS plugin should be enabled                                                                                  |
| cors.origins                                 | `['*']`                      | List of allowed domains for the Access-Control-Allow-Origin header                                                     |
| cors.exposedHeaders                          | `[X-Auth-Token]`             | List of values for the Access-Control-Expose-Headers header                                                            |
| trustedIps                                   | `""`                         | Defines trusted IP addresses blocks that are known to send correct `X-Forwarded-*` headers                             |
| config.custom                                | `""`                         | Custom declarative configuration for the Kong                                                                          |
| serviceAccount.create                        | `true`                       | Specifies whether a service account should be created                                                                  |
| serviceAccount.annotations                   | `{}`                         | Annotations to add to the service account                                                                              |
| serviceAccount.name                          | `"api-gateway-sa"`           | The name of the service account to use. If not set and create is true, a name is generated using the fullname template |

#### Customization parameters

| Parameter                | Default value | Description                        |
|--------------------------|---------------|------------------------------------|
| initContainers           | `[]`          | Init containers                    |
| sidecarContainers        | `[]`          | Sidecar containers                 |
| additionalVolumes        | `[]`          | Additional volumes                 |
| additionalVolumeMounts   | `[]`          | Additional volume mounts           |
| additionalPorts          | `[]`          | Additional ports                   |
| additionalEnv.variables  | `[]`          | Additional environment variables   |
| additionalEnv.secrets    | `[]`          | Additional environment secrets     |
| additionalEnv.configMaps | `[]`          | Additional environment config maps |

### Parameters for associated containers

**kubectl**

The values under `kubectl.image` are not read by this chart.

#### Probes parameters

For more details about probes, see the [Kubernetes documentation](https://kubernetes.io/docs/tasks/configure-pod-container/configure-liveness-readiness-startup-probes/).

| Parameter                                  | Default value | Description                                                                        |
|--------------------------------------------|---------------|------------------------------------------------------------------------------------|
| image.probes.liveness.enabled              | `false`       | Enable/disable liveness probe                                                      |
| image.probes.liveness.custom               | `{}`          | Custom liveness probe command. When defined, it will override the default command  |
| image.probes.liveness.initialDelaySeconds  | `5`           | Initial delay seconds for liveness probe                                           |
| image.probes.liveness.timeoutSeconds       | `5`           | Timeout seconds for liveness probe                                                 |
| image.probes.liveness.periodSeconds        | `10`          | Period seconds for liveness probe                                                  |
| image.probes.liveness.successThreshold     | `1`           | Success threshold for liveness probe                                               |
| image.probes.liveness.failureThreshold     | `3`           | Failure threshold for liveness probe                                               |
| image.probes.readiness.enabled             | `true`        | Enable/disable readiness probe                                                     |
| image.probes.readiness.custom              | `{}`          | Custom readiness probe command. When defined, it will override the default command |
| image.probes.readiness.initialDelaySeconds | `5`           | Initial delay seconds for readiness probe                                          |
| image.probes.readiness.timeoutSeconds      | `5`           | Timeout seconds for readiness probe                                                |
| image.probes.readiness.periodSeconds       | `10`          | Period seconds for readiness probe                                                 |
| image.probes.readiness.successThreshold    | `1`           | Success threshold for readiness probe                                              |
| image.probes.readiness.failureThreshold    | `3`           | Failure threshold for readiness probe                                              |
| image.probes.startup.enabled               | `true`        | Enable/disable startup probe                                                       |
| image.probes.startup.custom                | `{}`          | Custom startup probe command. When defined, it will override the default command   |
| image.probes.startup.initialDelaySeconds   | `15`          | Initial delay seconds for startup probe                                            |
| image.probes.startup.timeoutSeconds        | `5`           | Timeout seconds for startup probe                                                  |
| image.probes.startup.periodSeconds         | `10`          | Period seconds for startup probe                                                   |
| image.probes.startup.successThreshold      | `1`           | Success threshold for startup probe                                                |
| image.probes.startup.failureThreshold      | `45`          | Failure threshold for startup probe                                                |

### Additional parameters

Additional parameters may be found in the [values.yaml](values.yaml) and dependencies.
See dependent charts for the description of available parameters.
