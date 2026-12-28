# api-gateway-kong

> This repository is part of the open source project ILM. You can find more information about the project at the [ILM](https://github.com/OmniTrustILM/ilm) repository, including the contribution guide.

This repository holds `api-gateway-kong`, the [Helm](https://helm.sh/) chart of [Kong](https://github.com/Kong/kong), the API gateway of the ILM platform. The chart is part of the umbrella chart [`ilm`](https://github.com/OmniTrustILM/helm-charts/tree/main/charts/ilm) and can also be installed alone.

The [README of the chart](deploy/charts/api-gateway-kong/README.md) describes its installation and its parameters. The chart uses the image `hub.omnitrustregistry.com/ilm/kong`.

## Templates used by the ILM chart

The umbrella chart [`ilm`](https://github.com/OmniTrustILM/helm-charts/tree/main/charts/ilm) calls these named templates. A change of their name, arguments or output needs a change of the umbrella chart with the new version.

| Template | Arguments | Result |
|---|---|---|
| `api-gateway-kong.config.yml` | `global`: global values; `apiGateway`: values of this chart; `clientCertHeader`: name of the client certificate header | declarative configuration of Kong |
| `api-gateway-kong.name` | context of this chart | name of the chart, used as a label |

## Test

The render tests need Helm and Python:

```bash
python3 -m pip install -r tests/requirements.txt
python3 -m unittest discover -s tests -v
```

## Release

A push to `main` that changes the chart publishes its `-develop` version to `oci://hub.omnitrustregistry.com/ilm-helm`. To release:

1. Open a pull request from a branch whose name starts with `release` that sets the release version in `deploy/charts/api-gateway-kong/Chart.yaml`. When the image changed, the version is the plain `appVersion`, for example `3.9.5`. When only the chart changed, remove `-develop` and keep the counter, for example `3.9.5-1`.
2. Tag the merged commit with exactly that version. The tag run publishes the chart and signs it with cosign.
3. Set the next `-develop` version with the next change of the chart.

The charts are released in this order, each only when it changed:

1. `chart-lib` in [helm-common](https://github.com/OmniTrustILM/helm-common)
2. `api-gateway-kong` in this repository
3. the umbrella chart `ilm` in [helm-charts](https://github.com/OmniTrustILM/helm-charts)

## License

[Apache License 2.0](LICENSE.md)
