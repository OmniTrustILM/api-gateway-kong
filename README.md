# api-gateway-kong

> This repository is part of the open source project ILM. You can find more information about the project at the [ILM](https://github.com/OmniTrustILM/ilm) repository, including the contribution guide.

This repository holds the container image and the [Helm](https://helm.sh/) chart `api-gateway-kong` of [Kong](https://github.com/Kong/kong), the API gateway of the ILM platform. The chart is part of the umbrella chart [`ilm`](https://github.com/OmniTrustILM/helm-charts/tree/main/charts/ilm) and can also be installed alone.

The [README of the chart](deploy/charts/api-gateway-kong/README.md) describes its installation and its parameters.

## Container image

The [Dockerfile](Dockerfile) takes the image `kong` from Docker Hub and upgrades its operating system packages. The result is published for `linux/amd64` and `linux/arm64` as `hub.omnitrustregistry.com/ilm/kong` and signed with cosign. The chart installs this image.

| Tag | Published by | Content |
|---|---|---|
| `X.Y.Z` | repository tag | the first build of the upstream version `X.Y.Z` |
| `X.Y.Z-N` | repository tag | a later build of the same upstream version, for fixed packages or a change of the chart |
| `X.Y`, `X` | repository tag `X.Y.Z` | the first build of the newest upstream version; a build `X.Y.Z-N` does not move them |
| `latest` | repository tag | the newest release |
| `develop-latest`, `develop-<commit>` | push to `main` | a development build |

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

A push to `main` publishes a development image, and when the chart changed also its `-develop` version to `oci://hub.omnitrustregistry.com/ilm-helm`. A repository tag publishes the image and the chart with the same version, also when only one of them changed. To release:

1. Choose the version. For a new upstream version it is that version, for example `3.9.6`. For a rebuild with fixed packages, or a change of the chart, it is the upstream version with the next counter, for example `3.9.5-1`.
2. Open a pull request from a branch whose name starts with `release`. Set `version` in `deploy/charts/api-gateway-kong/Chart.yaml`, `image.tag` in `values.yaml` and the `image.tag` row in the README of the chart to that version. Set `appVersion` to the upstream version, without the counter.
3. Tag the merged commit with exactly that version. The tag run first checks the versions and stops when the commit is not on `main`, when `image.digest` is set, when the image tag exists or when the chart did not change since the previous tag. Then it publishes and signs the image, and after it the chart.
4. Check that the workflow `Publish Docker image` passed. A critical or high vulnerability that has a fix stops the release of both. When the run fails after the image was published, use `Re-run failed jobs` within one day: a run of all jobs stops because the image tag exists. Later, or when a newer version is already released, release the next version instead, because a re-run moves `latest` back.
5. Set the next `-develop` version with the next change of the chart.

The charts are released in this order, each only when it changed:

1. `chart-lib` in [helm-common](https://github.com/OmniTrustILM/helm-common)
2. `api-gateway-kong` in this repository
3. the umbrella chart `ilm` in [helm-charts](https://github.com/OmniTrustILM/helm-charts)

## License

[Apache License 2.0](LICENSE.md)
