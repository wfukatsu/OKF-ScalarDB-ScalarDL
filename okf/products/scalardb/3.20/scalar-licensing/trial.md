---
type: Reference
title: How to Configure a Trial License Key
description: You can use the following trial license keys for ScalarDB Enterprise Standard/Premium and the ScalarDB Analytics Enterprise Option. If you have a commercial license key, please refer to How to Configure a Commercial License Key to...
resource: https://scalardb.scalar-labs.com/docs/latest/scalar-licensing/trial/
tags:
- scalardb
- v3.20
- phase:operate
- edition:enterprise-standard
- edition:enterprise-premium
- edition:enterprise-option
status: stable
product: scalardb
product_title: ScalarDB
version: '3.20'
patch_version: 3.20.2
doc_id: scalar-licensing/trial
lifecycle_phase: operate
editions:
- Enterprise Standard
- Enterprise Premium
- Enterprise Option
generated:
  by: process:okf-build/1.0.0
  at: '2026-12-14T12:46:13Z'
sources:
- id: docs-scalardb
  resource: https://github.com/scalar-labs/docs-scalardb/blob/85ac53f9b4adee31f2a29782dcb59e17fff7c7a7/docs/scalar-licensing/trial.mdx
  title: ScalarDB documentation source (MDX)
  author: process:scalar-labs/docs-scalardb
  last_modified: '2026-12-11T02:12:53Z'
---

# How to Configure a Trial License Key

You can use the following trial license keys for ScalarDB Enterprise Standard/Premium and the ScalarDB Analytics Enterprise Option. If you have a commercial license key, please refer to [How to Configure a Commercial License Key](./commercial.md) to configure your license key.

To run ScalarDB Enterprise Standard/Premium or the ScalarDB Analytics Enterprise Option, you must create a configuration file and add the trial license key and the certificate to the file. In your configuration file, copy one of the following configurations, based on the product you're using, and paste the contents in the configuration file.

:::warning

- These trial license keys are for non-production, evaluation purposes only.
- These trial licenses are provided "as-is" without any warranty, and Scalar shall not be liable for any damages arising from their use.
- When using a trial license, ScalarDB Cluster and/or ScalarDB Analytics must be connected to the Internet to validate the license and check its expiration.
- Redistribution or reverse engineering of these license keys is strictly prohibited.
- These trial license keys are updated periodically. For production use, please [contact us](https://www.scalar-labs.com/contact) to obtain a commercial license.

:::

:::note

The Community editions of ScalarDB Core and ScalarDB Analytics are available on GitHub ([ScalarDB](https://github.com/scalar-labs/scalardb) and [ScalarDB Analytics](https://github.com/scalar-labs/scalardb-analytics)). The Community editions don't require a license key.

:::

## ScalarDB Enterprise Standard/Premium

```properties
scalar.db.cluster.node.licensing.license_key={"organization_name":"Trial","product_name":"ScalarDB Cluster","product_version":3,"license_type":"trial","signature":"MEUCIC6leitLS61hoAPaZ74MqLtA9VKnk5+YbyFrCJZ4YDGvAiEAn2zsRe9gGssw4TLrvN6igAjfMXtHVKfbiUVSge/N3dY=","expiration_date_time":"2027-01-30T10:25:56.629+09:00[Asia/Tokyo]"}
scalar.db.cluster.node.licensing.license_check_cert_pem=-----BEGIN CERTIFICATE-----\nMIICIzCCAcigAwIBAgIIKT9LIGX1TJQwCgYIKoZIzj0EAwIwZzELMAkGA1UEBhMC\nSlAxDjAMBgNVBAgTBVRva3lvMREwDwYDVQQHEwhTaGluanVrdTEVMBMGA1UEChMM\nU2NhbGFyLCBJbmMuMR4wHAYDVQQDExV0cmlhbC5zY2FsYXItbGFicy5jb20wHhcN\nMjMxMTE2MDcxMDM5WhcNMjQwMjE1MTMxNTM5WjBnMQswCQYDVQQGEwJKUDEOMAwG\nA1UECBMFVG9reW8xETAPBgNVBAcTCFNoaW5qdWt1MRUwEwYDVQQKEwxTY2FsYXIs\nIEluYy4xHjAcBgNVBAMTFXRyaWFsLnNjYWxhci1sYWJzLmNvbTBZMBMGByqGSM49\nAgEGCCqGSM49AwEHA0IABBSkIYAk7r5FRDf5qRQ7dbD3ib5g3fb643h4hqCtK+lC\nwM4AUr+PPRoquAy+Ey2sWEvYrWtl2ZjiYyyiZw8slGCjXjBcMA4GA1UdDwEB/wQE\nAwIFoDAdBgNVHSUEFjAUBggrBgEFBQcDAQYIKwYBBQUHAwIwDAYDVR0TAQH/BAIw\nADAdBgNVHQ4EFgQUbFyOWFrsjkkOvjw6vK3gGUADGOcwCgYIKoZIzj0EAwIDSQAw\nRgIhAKwigOb74z9BdX1+dUpeVG8WrzLTIqdIU0w+9jhAueXoAiEA6cniJ3qsP4j7\nsck62kHnFpH1fCUOc/b/B8ZtfeXI2Iw=\n-----END CERTIFICATE-----
```

:::note

If you're deploying by using a Helm Chart, these configurations must be placed inside your custom values file. For details, see [Set Up ScalarDB Cluster on Kubernetes by Using a Helm Chart](../scalardb-cluster/setup-scalardb-cluster-on-kubernetes-by-using-helm-chart.md#step-2-deploy-scalardb-cluster-on-the-kubernetes-cluster-by-using-a-helm-chart).

:::

## ScalarDB Analytics server

```properties
scalar.db.analytics.server.licensing.license_key={"organization_name":"Trial","product_name":"ScalarDB Analytics","product_version":3,"license_type":"trial","signature":"MEUCIQDQEcCduAU/DK+2m7szPhdtOdWL6oN5AhZUedMRl5OugQIgBBiYrnrzQjCvGFaCdeZoY/PtVbZ7K51+M1BHEC1IIAk=","expiration_date_time":"2027-01-30T10:25:57.612+09:00[Asia/Tokyo]"}
scalar.db.analytics.server.licensing.license_check_cert_pem=-----BEGIN CERTIFICATE-----\nMIICIzCCAcigAwIBAgIIKT9LIGX1TJQwCgYIKoZIzj0EAwIwZzELMAkGA1UEBhMC\nSlAxDjAMBgNVBAgTBVRva3lvMREwDwYDVQQHEwhTaGluanVrdTEVMBMGA1UEChMM\nU2NhbGFyLCBJbmMuMR4wHAYDVQQDExV0cmlhbC5zY2FsYXItbGFicy5jb20wHhcN\nMjMxMTE2MDcxMDM5WhcNMjQwMjE1MTMxNTM5WjBnMQswCQYDVQQGEwJKUDEOMAwG\nA1UECBMFVG9reW8xETAPBgNVBAcTCFNoaW5qdWt1MRUwEwYDVQQKEwxTY2FsYXIs\nIEluYy4xHjAcBgNVBAMTFXRyaWFsLnNjYWxhci1sYWJzLmNvbTBZMBMGByqGSM49\nAgEGCCqGSM49AwEHA0IABBSkIYAk7r5FRDf5qRQ7dbD3ib5g3fb643h4hqCtK+lC\nwM4AUr+PPRoquAy+Ey2sWEvYrWtl2ZjiYyyiZw8slGCjXjBcMA4GA1UdDwEB/wQE\nAwIFoDAdBgNVHSUEFjAUBggrBgEFBQcDAQYIKwYBBQUHAwIwDAYDVR0TAQH/BAIw\nADAdBgNVHQ4EFgQUbFyOWFrsjkkOvjw6vK3gGUADGOcwCgYIKoZIzj0EAwIDSQAw\nRgIhAKwigOb74z9BdX1+dUpeVG8WrzLTIqdIU0w+9jhAueXoAiEA6cniJ3qsP4j7\nsck62kHnFpH1fCUOc/b/B8ZtfeXI2Iw=\n-----END CERTIFICATE-----
```

:::note

If you're deploying by using a Helm Chart, these configurations must be placed inside your custom values file. For details, see [Deploy a ScalarDB Analytics Server](https://scalardb.scalar-labs.com/docs/latest/scalardb-analytics/deploy-scalardb-analytics-server.mdx?billing-plan=byol-container-offer#set-the-required-configurations).

:::
