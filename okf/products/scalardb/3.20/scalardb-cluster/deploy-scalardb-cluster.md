---
type: Deployment Guide
title: Deploy ScalarDB Cluster
description: This guide helps you configure and deploy ScalarDB Cluster across different platforms by providing a comprehensive overview of supported deployment options. You can choose from various combinations of platforms and pricing models for the...
resource: https://scalardb.scalar-labs.com/docs/latest/scalardb-cluster/deploy-scalardb-cluster/
tags:
- scalardb
- v3.20
- phase:operate
- edition:enterprise-standard
- edition:enterprise-premium
status: stable
product: scalardb
product_title: ScalarDB
version: '3.20'
patch_version: 3.20.2
doc_id: scalardb-cluster/deploy-scalardb-cluster
lifecycle_phase: operate
editions:
- Enterprise Standard
- Enterprise Premium
generated:
  by: process:okf-build/1.0.0
  at: '2026-11-30T06:35:35Z'
sources:
- id: docs-scalardb
  resource: https://github.com/scalar-labs/docs-scalardb/blob/9788cd6df85133c5c695e77fb9463cb784c64192/docs/scalardb-cluster/deploy-scalardb-cluster.mdx
  title: ScalarDB documentation source (MDX)
  author: process:scalar-labs/docs-scalardb
  last_modified: '2026-11-27T09:15:02Z'
---

# Deploy ScalarDB Cluster

This guide helps you configure and deploy ScalarDB Cluster across different platforms by providing a comprehensive overview of supported deployment options. You can choose from various combinations of platforms and pricing models for the approach that fits your environment and requirements.

## Choose a platform and pricing model

ScalarDB Cluster supports the following platform and pricing model types:

1. Platform
   - Amazon Elastic Kubernetes Service (EKS)
   - Azure Kubernetes Service (AKS)
   - Google Kubernetes Engine (GKE)
   - Red Hat OpenShift (OpenShift)
   - minikube for development purposes only
   - Other platforms
1. Pricing model
   - Pay as you go (PAYG)
   - Bring your own license (BYOL)

Before proceeding, decide your preferred combination of platform and pricing model.

<details>
<summary>Matrix of supported combinations</summary>

| Platform       | Pricing model |
|----------------|---------------|
| EKS            | PAYG + BYOL   |
| AKS            | BYOL          |
| GKE            | PAYG + BYOL   |
| OpenShift      | BYOL          |
| minikube       | BYOL          |
| Other platform | [Contact us](https://www.scalar-labs.com/contact) |

</details>

Select the tabs below based on the matrix of supported combinations for how you want to deploy ScalarDB Cluster:

**EKS**

If you want to deploy ScalarDB Cluster on AWS, please refer to [Deploy ScalarDB Cluster on Amazon Elastic Kubernetes Service (EKS)](https://scalardb.scalar-labs.com/docs/latest/scalardb-cluster/scalar-kubernetes/ManualDeploymentGuideScalarDBClusterOnEKS/).

**AKS**

AKS is supported. A deployment guide is coming soon.

**GKE**

If you want to deploy ScalarDB Cluster on Google Cloud, please refer to [Deploy ScalarDB Cluster Through Google Cloud Marketplace](./deploy-scalardb-cluster-google-cloud-marketplace.md).

**OpenShift**

## Deploy ScalarDB Cluster on OpenShift

This section describes how to deploy ScalarDB Cluster on OpenShift. You can deploy ScalarDB Cluster in an OpenShift environment through the CLI by using the `helm install` command or the GUI via the OpenShift web console.

**CLI (terminal)**

### Prerequisites

Before you deploy ScalarDB Cluster in an OpenShift cluster, you need to install the following tools:

1. Install the `oc` command by following the [official OpenShift documentation](https://docs.redhat.com/en/documentation/openshift_container_platform/4.21/html/cli_tools/openshift-cli-oc). You should use the same version of `oc` as the supported version of OpenShift you will use. For details about compatibility, see **Table 2.1. Compatibility Matrix** in [2.3.1. The oc binary](https://docs.redhat.com/en/documentation/openshift_container_platform/4.21/html/cli_tools/openshift-cli-oc#the-oc-binary). You can also see the OpenShift version that ScalarDB Cluster supports on the [Requirements](https://scalardb.scalar-labs.com/docs/latest/requirements#kubernetes) page.
1. Install the `helm` command by following the [official Helm documentation](https://helm.sh/docs/intro/install/).

### Deploy an OpenShift cluster

1. Deploy OpenShift by following the [official OpenShift documentation](https://docs.redhat.com/en/documentation/openshift_container_platform/4.21/html-single/installation_overview/index). You can also use an OpenShift managed service.

1. Check if the OpenShift cluster is running.

```console
oc get node
```

    The OpenShift cluster is running if `STATUS` is `Ready` as follows:

```console
$ oc get node
NAME   STATUS   ROLES                         AGE   VERSION
crc    Ready    control-plane,master,worker   77d   vX.Y.Z
```

### Create an OpenShift project

1. Create an OpenShift project to deploy ScalarDB Cluster in, replacing the contents in the angle brackets as described.

```console
oc new-project <OPENSHIFT_PROJECT>
```

### Deploy a backend database

Deploy your preferred backend database based on the following requirements and checkpoints:

1. Decide which backend database to use.
   - You can see the backend databases that ScalarDB Cluster supports in [Requirements](https://scalardb.scalar-labs.com/docs/latest/requirements#databases-1).
   - Unless you have a special reason not to, you should use a database that you are familiar with.
1. Check the backend database requirements for ScalarDB Cluster.
   - You can see the requirements of each backend database in the [Requirements](https://scalardb.scalar-labs.com/docs/latest/requirements#databases-1) page.

Deploy the backend database based on the above requirements of ScalarDB Cluster and your system's requirements—for example, security, availability, backup/restore, cost, and scalability, amongst your other requirements.

### Create a custom values file

Create your custom values file `scalardb-cluster.yaml` based on your environment and your decisions in the previous steps.

#### Set the required configurations

1. Set the container image configurations.

Set the container image configuration to `scalardbCluster.image.repository`. For OpenShift, only ScalarDB Cluster Enterprise Premium is available.

```yaml
scalardbCluster:
  image:
    repository: "registry.connect.redhat.com/scalar-labs/scalardb-cluster-node-ubi-byol-premium"
```

1. Set the membership configurations.

You must always set the following three properties if you deploy ScalarDB Cluster in a Kubernetes environment by using Scalar Helm Chart. These properties are fixed values. Since the properties don't depend on individual environments, you can set the same values by copying the following values and pasting them in `scalardbCluster.scalardbClusterNodeProperties`.

```yaml
scalardbCluster:
  scalardbClusterNodeProperties: |
    scalar.db.cluster.membership.type=KUBERNETES
    scalar.db.cluster.membership.kubernetes.endpoint.namespace_name=${env:SCALAR_DB_CLUSTER_MEMBERSHIP_KUBERNETES_ENDPOINT_NAMESPACE_NAME}
    scalar.db.cluster.membership.kubernetes.endpoint.name=${env:SCALAR_DB_CLUSTER_MEMBERSHIP_KUBERNETES_ENDPOINT_NAME}
```

1. Set the license configurations.

You must set the license configurations, replacing the contents in the angle brackets as described, based on the license you have. For details about license configurations, see [How to Configure a License Key](https://scalardb.scalar-labs.com/docs/latest/scalar-licensing).

```yaml
scalardbCluster:
  scalardbClusterNodeProperties: |
    scalar.db.cluster.node.licensing.license_key=<YOUR_LICENSE_KEY>
    scalar.db.cluster.node.licensing.license_check_cert_pem=<CERTIFICATE>
```

1. Set the database configurations.

    Based on the backend databases you chose in **Deploy a backend database**, set the database configurations in `scalardbCluster.scalardbClusterNodeProperties`. Select one of the following databases to see an example of these configurations. Also, please replace the contents in the angle brackets as described.

**JDBC databases**

```yaml
scalardbCluster:
  scalardbClusterNodeProperties: |
    scalar.db.storage=jdbc
    scalar.db.contact_points=<JDBC_URL>
    scalar.db.username=${env:SCALAR_DB_USERNAME}
    scalar.db.password=${env:SCALAR_DB_PASSWORD}
```

**DynamoDB**

```yaml
scalardbCluster:
  scalardbClusterNodeProperties: |
    scalar.db.storage=dynamo
    scalar.db.contact_points=<AWS_REGION>
    # Access key
    scalar.db.username=${env:SCALAR_DB_USERNAME}
    # Secret access key
    scalar.db.password=${env:SCALAR_DB_PASSWORD}
```

**Cosmos DB for NoSQL**

```yaml
scalardbCluster:
  scalardbClusterNodeProperties: |
    scalar.db.storage=cosmos
    # Cosmos DB for NoSQL URI
    scalar.db.contact_points=${env:SCALAR_DB_USERNAME}
    # Cosmos DB for NoSQL key
    scalar.db.password=${env:SCALAR_DB_PASSWORD}
```

**Cassandra**

```yaml
scalardbCluster:
  scalardbClusterNodeProperties: |
    scalar.db.storage=cassandra
    scalar.db.contact_points=<COMMA_SEPARATED_CONTACT_POINTS>
    scalar.db.username=${env:SCALAR_DB_USERNAME}
    scalar.db.password=${env:SCALAR_DB_PASSWORD}
```

:::note

In a later step, you will need to create a Kubernetes secret and set the configuration `scalardbCluster.secretName`.

:::

1. Set the service configurations.

Based on the connectivity of ScalarDB Cluster, you need to set `scalardbCluster.service.type`. Select one of the following types of connections to see an example of this configuration.

**external-k8s**

If your application accesses ScalarDB Cluster from outside the OpenShift cluster, set `scalardbCluster.service.type` to `LoadBalancer`.

```yaml
scalardbCluster:
  service:
    type: "LoadBalancer"
```

**internal-k8s**

If your application accesses ScalarDB Cluster from inside the OpenShift cluster, set `scalardbCluster.service.type` to `ClusterIP`.

```yaml
scalardbCluster:
  service:
    type: "ClusterIP"
```

1. Set the secret name configurations.

```yaml
scalardbCluster:
  secretName: "scalardb-cluster-credentials"
```

:::note

In a later step, you will need to create a Kubernetes secret named `scalardb-cluster-credentials`.

:::

#### Set the optional configurations

- You can see the optional configurations for the Helm Chart of ScalarDB Cluster in [Optional configurations](https://scalardb.scalar-labs.com/docs/latest/helm-charts/configure-custom-values-scalardb-cluster#optional-configurations). Set the optional configurations based on your environment if necessary.
- You can see all the configurations for ScalarDB Cluster in [ScalarDB Cluster Configurations](https://scalardb.scalar-labs.com/docs/latest/scalardb-cluster/scalardb-cluster-configurations).

#### Example

All of the configurations above go into a single `scalardb-cluster.yaml` file. When multiple steps set `scalardbCluster.scalardbClusterNodeProperties`, combine all the property lines under one `scalardbClusterNodeProperties` block. For example:

```yaml
scalardbCluster:
  # Image configurations
  image:
    repository: "registry.connect.redhat.com/scalar-labs/scalardb-cluster-node-ubi-byol-premium"
  # Properties
  scalardbClusterNodeProperties: |
    # Membership configurations
    scalar.db.cluster.membership.type=KUBERNETES
    scalar.db.cluster.membership.kubernetes.endpoint.namespace_name=${env:SCALAR_DB_CLUSTER_MEMBERSHIP_KUBERNETES_ENDPOINT_NAMESPACE_NAME}
    scalar.db.cluster.membership.kubernetes.endpoint.name=${env:SCALAR_DB_CLUSTER_MEMBERSHIP_KUBERNETES_ENDPOINT_NAME}
    # License configurations
    scalar.db.cluster.node.licensing.license_key=<YOUR_LICENSE_KEY>
    scalar.db.cluster.node.licensing.license_check_cert_pem=<CERTIFICATE>
    # Database configurations
    scalar.db.storage=jdbc
    scalar.db.contact_points=<JDBC_URL>
    scalar.db.username=${env:SCALAR_DB_USERNAME}
    scalar.db.password=${env:SCALAR_DB_PASSWORD}
  # Service configurations
  service:
    type: "LoadBalancer"
  # Secret configurations
  secretName: "scalardb-cluster-credentials"
```

### Create a secret

You should set the credentials to access the backend database through the secret resource.

:::warning

Although you can set the credentials directly in the configuration file without using a secret resource, doing so is not secure and therefore not recommended.

:::

```console
oc create secret generic scalardb-cluster-credentials \
  --from-literal=SCALAR_DB_USERNAME=<VALUE_OF_USERNAME> \
  --from-literal=SCALAR_DB_PASSWORD=<VALUE_OF_PASSWORD> \
  -n <OPENSHIFT_PROJECT>
```

### Deploy ScalarDB Cluster by using a Helm Chart

Deploy, upgrade, or uninstall the ScalarDB Cluster deployment by using the `helm` command with your custom values file `scalardb-cluster.yaml` that you created in **Create a custom values file**.

#### Prerequisites

1. Add the Scalar Helm Chart repository and update it to the latest version by using the `helm repo add` command and `helm repo update` command as follows:

```console
helm repo add props.helmRepoName props.helmRepoUrl
```

```console
helm repo update props.helmRepoName
```

1. Decide on the version of props.productName (strictly, the corresponding chart version) that you will deploy or upgrade. You can check the version by running the following command:

```console
helm search repo props.helmRepoName/&lt;CHART_NAME&gt; -l
```

   :::tip

   In this document (when you deploy props.productName), run the following command:

```console
helm search repo props.helmRepoName/props.helmChartName -l
```

   :::

   For example, you should see a similar output as below:

```console
NAME                        CHART VERSION   APP VERSION
   props.helmRepoName/&lt;CHART_NAME&gt;    1.9.0           3.16.1
   props.helmRepoName/&lt;CHART_NAME&gt;    1.8.1           3.16.1
   props.helmRepoName/&lt;CHART_NAME&gt;    1.8.0           3.16.0
   props.helmRepoName/&lt;CHART_NAME&gt;    1.7.6           3.15.5
   props.helmRepoName/&lt;CHART_NAME&gt;    1.7.5           3.15.5
   props.helmRepoName/&lt;CHART_NAME&gt;    1.7.4           3.15.5
   props.helmRepoName/&lt;CHART_NAME&gt;    1.7.3           3.15.4
   props.helmRepoName/&lt;CHART_NAME&gt;    1.7.2           3.15.3
   props.helmRepoName/&lt;CHART_NAME&gt;    1.7.1           3.15.2
   props.helmRepoName/&lt;CHART_NAME&gt;    1.7.0           3.15.1
   props.helmRepoName/&lt;CHART_NAME&gt;    1.6.4           3.14.4
   props.helmRepoName/&lt;CHART_NAME&gt;    1.6.3           3.14.3
   props.helmRepoName/&lt;CHART_NAME&gt;    1.6.2           3.14.2
   props.helmRepoName/&lt;CHART_NAME&gt;    1.6.1           3.14.1
   props.helmRepoName/&lt;CHART_NAME&gt;    1.6.0           3.14.0
```

   :::note

   - `APP VERSION` means the version of props.productName itself. First, check this version to decide which version of props.productName you will deploy or upgrade.
   - After checking the version under `APP VERSION` and deciding which version of props.productName you will deploy or upgrade, use the corresponding version under `CHART VERSION`.
   - If there are several of the same versions under `APP VERSION`, use the latest version under `CHART VERSION`. For example:
- If you want to deploy props.productName 3.16.1, use `1.9.0` as `CHART VERSION`.
- If you want to deploy props.productName 3.15.5, use `1.7.6` as `CHART VERSION`.
- If you want to deploy props.productName 3.14.4, use `1.6.4` as `CHART VERSION`.

   :::

#### Deploy, upgrade, or uninstall

**Deploy**

  Deploy props.productName by using the `helm install` command as follows:

```console
helm install &lt;RELEASE_NAME&gt; props.helmRepoName/props.helmChartName -f props.helmChartName.yaml --namespace &lt;props.namespacePlaceHolder&gt; --version &lt;CHART_VERSION&gt;
```

  :::note

  - Change `<RELEASE_NAME>` to the arbitrary (unique) name of your deployment.
  - For the `--namespace` option, change `\<props.namespacePlaceHolder\>` to the name of the Kubernetes namespace that you want to deploy props.productName to.
  - For the `--version` option, change `<CHART_VERSION>` to the version that you noted in the previous step.

  :::

**Upgrade**

  Upgrade the existing deployment of props.productName by using the `helm upgrade` command as follows:

```console
helm upgrade &lt;RELEASE_NAME&gt; props.helmRepoName/props.helmChartName -f props.helmChartName.yaml --namespace &lt;props.namespacePlaceHolder&gt; --version &lt;CHART_VERSION&gt;
```

  :::note

  - Change `<RELEASE_NAME>` to the arbitrary (unique) name of the deployment that you want to upgrade.
  - For the `--namespace` option, change `\<props.namespacePlaceHolder\>` to the name of the Kubernetes namespace that you want to upgrade props.productName of.
  - For the `--version` option, change `<CHART_VERSION>` to the version that you noted in the previous step.

  :::

  :::important

  Downgrading the version of props.productName is not supported. When specifying a version number, you can do only the following:

  - Specify the same version as the existing deployment. For example, you might do this when updating configurations.
  - Specify a version that is greater than the existing deployment. For example, you might do this when upgrading the version of props.productName.

  :::

**Uninstall**

  Uninstall the existing deployment of props.productName by using the `helm uninstall` command as follows:

```console
helm uninstall &lt;RELEASE_NAME&gt; --namespace &lt;props.namespacePlaceHolder&gt;
```

  :::note

  - Change `<RELEASE_NAME>` to the arbitrary (unique) name of the deployment that you want to uninstall.
  - For the `--namespace` option, change `\<props.namespacePlaceHolder\>` to the name of the Kubernetes namespace that you want to uninstall props.productName of.

  :::

### Check your deployment

After deploying or upgrading ScalarDB Cluster, you should check the following points:

1. Check if the pod status is `Running`, replacing the contents in the angle brackets as described.

```console
oc get pod -n <OPENSHIFT_PROJECT>
```

    For example, you can see `Running` in the `STATUS` column and `1/1` in the `READY` column as follows:

```console
$ oc get pod -n default
    NAME                                     READY   STATUS    RESTARTS   AGE
    scalardb-cluster-node-5cbb9c6f94-7vr6d   1/1     Running   0          30s
    scalardb-cluster-node-5cbb9c6f94-ql86r   1/1     Running   0          30s
    scalardb-cluster-node-5cbb9c6f94-vpklh   1/1     Running   0          30s
```

1. Check if the service is exposed, replacing the contents in the angle brackets as described.

```console
oc get svc -n <OPENSHIFT_PROJECT>
```

**external-k8s**

If you set `scalardbCluster.service.type` to `LoadBalancer` in **Create a custom values file**, you'll see the IP address in the `EXTERNAL-IP` column for the service with the suffix `-endpoint`, for example, as follows:

```console
$ oc get svc -n default
      NAME                        TYPE           CLUSTER-IP       EXTERNAL-IP   PORT(S)           AGE
      kubernetes                  ClusterIP      10.96.0.1        <none>        443/TCP           6m33s
      scalardb-cluster-endpoint   LoadBalancer   10.110.171.160   127.0.0.1     60053:30768/TCP   3m57s
      scalardb-cluster-headless   ClusterIP      None             <none>        60053/TCP         3m57s
      scalardb-cluster-metrics    ClusterIP      10.109.90.225    <none>        9080/TCP          3m57s
```

**internal-k8s**

If you set `scalardbCluster.service.type` to `ClusterIP` in **Create a custom values file**, you'll see the IP address in the `CLUSTER-IP` column for the service with the suffix `-endpoint`, for example, as follows:

```console
$ oc get svc -n default
      NAME                        TYPE        CLUSTER-IP       EXTERNAL-IP   PORT(S)     AGE
      kubernetes                  ClusterIP   10.96.0.1        <none>        443/TCP     9m54s
      scalardb-cluster-endpoint   ClusterIP   10.110.171.160   <none>        60053/TCP   7m18s
      scalardb-cluster-headless   ClusterIP   None             <none>        60053/TCP   7m18s
      scalardb-cluster-metrics    ClusterIP   10.109.90.225    <none>        9080/TCP    7m18s
```

**GUI (web console)**

### Deploy an OpenShift cluster

1. Deploy OpenShift by following the [official OpenShift documentation](https://docs.redhat.com/en/documentation/openshift_container_platform/4.21/html-single/installation_overview/index). You can also use an OpenShift managed service.

1. Check if the OpenShift cluster is running by logging in to the web console.

    ![OpenShift home](https://scalardb.scalar-labs.com/docs/latest/images/openshift/openshift-home.png)

### Create an OpenShift project

1. Click **Developer** in the dropdown at the top left.

    ![Create project 1](https://scalardb.scalar-labs.com/docs/latest/images/openshift/openshift-create-project-1.png)

1. Select the **Project** tab, click the **Project: All Projects** dropdown, then choose the **Create Project** button.

    ![Create project 2](https://scalardb.scalar-labs.com/docs/latest/images/openshift/openshift-create-project-2.png)

1. Enter project information for your environment and click the **Create** button.

    ![Create project 3](https://scalardb.scalar-labs.com/docs/latest/images/openshift/openshift-create-project-3.png)

### Deploy a backend database

Deploy your preferred backend database based on the following requirements and checkpoints:

1. Decide which backend database to use.
   - You can see the backend databases that ScalarDB Cluster supports in [Requirements](https://scalardb.scalar-labs.com/docs/latest/requirements#databases-1).
   - Unless you have a special reason not to, you should use a database that you are familiar with.
1. Check the backend database requirements for ScalarDB Cluster.
   - You can see the requirements of each backend database in the [Requirements](https://scalardb.scalar-labs.com/docs/latest/requirements#databases-1) page.

Deploy the backend database based on the above requirements of ScalarDB Cluster and your system's requirements—for example, security, availability, backup/restore, cost, and scalability, amongst your other requirements.

### Create a custom values file

Create your custom values file `scalardb-cluster.yaml` based on your environment and your decisions in the previous steps.

#### Set the required configurations

1. Set the container image configurations.

Set the container image configuration to `scalardbCluster.image.repository`. For OpenShift, only ScalarDB Cluster Enterprise Premium is available.

```yaml
scalardbCluster:
  image:
    repository: "registry.connect.redhat.com/scalar-labs/scalardb-cluster-node-ubi-byol-premium"
```

1. Set the membership configurations.

You must always set the following three properties if you deploy ScalarDB Cluster in a Kubernetes environment by using Scalar Helm Chart. These properties are fixed values. Since the properties don't depend on individual environments, you can set the same values by copying the following values and pasting them in `scalardbCluster.scalardbClusterNodeProperties`.

```yaml
scalardbCluster:
  scalardbClusterNodeProperties: |
    scalar.db.cluster.membership.type=KUBERNETES
    scalar.db.cluster.membership.kubernetes.endpoint.namespace_name=${env:SCALAR_DB_CLUSTER_MEMBERSHIP_KUBERNETES_ENDPOINT_NAMESPACE_NAME}
    scalar.db.cluster.membership.kubernetes.endpoint.name=${env:SCALAR_DB_CLUSTER_MEMBERSHIP_KUBERNETES_ENDPOINT_NAME}
```

1. Set the license configurations.

You must set the license configurations, replacing the contents in the angle brackets as described, based on the license you have. For details about license configurations, see [How to Configure a License Key](https://scalardb.scalar-labs.com/docs/latest/scalar-licensing).

```yaml
scalardbCluster:
  scalardbClusterNodeProperties: |
    scalar.db.cluster.node.licensing.license_key=<YOUR_LICENSE_KEY>
    scalar.db.cluster.node.licensing.license_check_cert_pem=<CERTIFICATE>
```

1. Set the database configurations.

    Based on the backend databases you chose in **Deploy a backend database**, set the database configurations in `scalardbCluster.scalardbClusterNodeProperties`. Select one of the following databases to see an example of these configurations. Also, please replace the contents in the angle brackets as described.

**JDBC databases**

```yaml
scalardbCluster:
  scalardbClusterNodeProperties: |
    scalar.db.storage=jdbc
    scalar.db.contact_points=<JDBC_URL>
    scalar.db.username=${env:SCALAR_DB_USERNAME}
    scalar.db.password=${env:SCALAR_DB_PASSWORD}
```

**DynamoDB**

```yaml
scalardbCluster:
  scalardbClusterNodeProperties: |
    scalar.db.storage=dynamo
    scalar.db.contact_points=<AWS_REGION>
    # Access key
    scalar.db.username=${env:SCALAR_DB_USERNAME}
    # Secret access key
    scalar.db.password=${env:SCALAR_DB_PASSWORD}
```

**Cosmos DB for NoSQL**

```yaml
scalardbCluster:
  scalardbClusterNodeProperties: |
    scalar.db.storage=cosmos
    # Cosmos DB for NoSQL URI
    scalar.db.contact_points=${env:SCALAR_DB_USERNAME}
    # Cosmos DB for NoSQL key
    scalar.db.password=${env:SCALAR_DB_PASSWORD}
```

**Cassandra**

```yaml
scalardbCluster:
  scalardbClusterNodeProperties: |
    scalar.db.storage=cassandra
    scalar.db.contact_points=<COMMA_SEPARATED_CONTACT_POINTS>
    scalar.db.username=${env:SCALAR_DB_USERNAME}
    scalar.db.password=${env:SCALAR_DB_PASSWORD}
```

:::note

In a later step, you will need to create a Kubernetes secret and set the configuration `scalardbCluster.secretName`.

:::

1. Set the service configurations.

Based on the connectivity of ScalarDB Cluster, you need to set `scalardbCluster.service.type`. Select one of the following types of connections to see an example of this configuration.

**external-k8s**

If your application accesses ScalarDB Cluster from outside the OpenShift cluster, set `scalardbCluster.service.type` to `LoadBalancer`.

```yaml
scalardbCluster:
  service:
    type: "LoadBalancer"
```

**internal-k8s**

If your application accesses ScalarDB Cluster from inside the OpenShift cluster, set `scalardbCluster.service.type` to `ClusterIP`.

```yaml
scalardbCluster:
  service:
    type: "ClusterIP"
```

1. Set the secret name configurations.

```yaml
scalardbCluster:
  secretName: "scalardb-cluster-credentials"
```

:::note

In a later step, you will need to create a Kubernetes secret named `scalardb-cluster-credentials`.

:::

#### Set the optional configurations

- You can see the optional configurations for the Helm Chart of ScalarDB Cluster in [Optional configurations](https://scalardb.scalar-labs.com/docs/latest/helm-charts/configure-custom-values-scalardb-cluster#optional-configurations). Set the optional configurations based on your environment if necessary.
- You can see all the configurations for ScalarDB Cluster in [ScalarDB Cluster Configurations](https://scalardb.scalar-labs.com/docs/latest/scalardb-cluster/scalardb-cluster-configurations).

#### Example

All of the configurations above go into a single `scalardb-cluster.yaml` file. When multiple steps set `scalardbCluster.scalardbClusterNodeProperties`, combine all the property lines under one `scalardbClusterNodeProperties` block. For example:

```yaml
scalardbCluster:
  # Image configurations
  image:
    repository: "registry.connect.redhat.com/scalar-labs/scalardb-cluster-node-ubi-byol-premium"
  # Properties
  scalardbClusterNodeProperties: |
    # Membership configurations
    scalar.db.cluster.membership.type=KUBERNETES
    scalar.db.cluster.membership.kubernetes.endpoint.namespace_name=${env:SCALAR_DB_CLUSTER_MEMBERSHIP_KUBERNETES_ENDPOINT_NAMESPACE_NAME}
    scalar.db.cluster.membership.kubernetes.endpoint.name=${env:SCALAR_DB_CLUSTER_MEMBERSHIP_KUBERNETES_ENDPOINT_NAME}
    # License configurations
    scalar.db.cluster.node.licensing.license_key=<YOUR_LICENSE_KEY>
    scalar.db.cluster.node.licensing.license_check_cert_pem=<CERTIFICATE>
    # Database configurations
    scalar.db.storage=jdbc
    scalar.db.contact_points=<JDBC_URL>
    scalar.db.username=${env:SCALAR_DB_USERNAME}
    scalar.db.password=${env:SCALAR_DB_PASSWORD}
  # Service configurations
  service:
    type: "LoadBalancer"
  # Secret configurations
  secretName: "scalardb-cluster-credentials"
```

### Create a secret

You should set the credentials to access the backend database through the secret resource.

:::warning

Although you can set the credentials directly in the configuration file without using a secret resource, doing so is not secure and therefore not recommended.

:::

1. Select the **Secrets** tab, confirm the current project is one you created in the previous step, click the **Create** dropdown, then choose **Key/value secret**.

    ![Create secret 1](https://scalardb.scalar-labs.com/docs/latest/images/openshift/openshift-create-secret-1.png)

1. Enter `scalardb-cluster-credentials` in the **Secret name** text box, enter `SCALAR_DB_USERNAME` in the **Key** text box, then enter an actual username in the **Value** text box.

    ![Create secret 2](https://scalardb.scalar-labs.com/docs/latest/images/openshift/openshift-create-secret-2.png)

1. Scroll down the page, then click the **Add key/value** button.

    ![Create secret 3](https://scalardb.scalar-labs.com/docs/latest/images/openshift/openshift-create-secret-3.png)

1. In a new added key/value, enter `SCALAR_DB_PASSWORD` in the **Key** text box, then enter an actual password in the **Value** text box.

    ![Create secret 4](https://scalardb.scalar-labs.com/docs/latest/images/openshift/openshift-create-secret-4.png)

1. Scroll down the page, then click the **Create** button.

    ![Create secret 5](https://scalardb.scalar-labs.com/docs/latest/images/openshift/openshift-create-secret-5.png)

### Deploy ScalarDB Cluster by using a Helm Chart

Deploy, upgrade, or uninstall the ScalarDB Cluster deployment by using Helm in the web console with your custom values file `scalardb-cluster.yaml` that you created in **Create a custom values file**.

**Deploy**

1. Select the **Helm** tab, click the **Create** dropdown, then choose **Helm Release**.

    ![Helm deploy 1](https://scalardb.scalar-labs.com/docs/latest/images/openshift/openshift-helm-deploy-1.png)

1. Enter `scalardb` in the search box, then click **ScalarDB Cluster Helm Chart provided by Scalar Labs**.

    ![Helm deploy 2](https://scalardb.scalar-labs.com/docs/latest/images/openshift/openshift-helm-deploy-2.png)

1. Click the **Create** button.

    ![Helm deploy 3](https://scalardb.scalar-labs.com/docs/latest/images/openshift/openshift-helm-deploy-3.png)

1. Enter your Helm release name in the **Release name** text box, select the chart version you want to deploy in the **Chart version** dropdown, then select the **YAML view** radio button in the **Configure via** field.

    ![Helm deploy 4](https://scalardb.scalar-labs.com/docs/latest/images/openshift/openshift-helm-deploy-4.png)

1. Enter the custom values you created in the previous step in the text box.

    ![Helm deploy 5](https://scalardb.scalar-labs.com/docs/latest/images/openshift/openshift-helm-deploy-5.png)

1. Click the **Create** button.

    ![Helm deploy 6](https://scalardb.scalar-labs.com/docs/latest/images/openshift/openshift-helm-deploy-6.png)

**Upgrade**

1. Select the **Helm** tab, click the **vertical ellipsis** button of the release, then choose **Upgrade**.

    ![Helm upgrade 1](https://scalardb.scalar-labs.com/docs/latest/images/openshift/openshift-helm-upgrade-1.png)

1. Change the version of the chart in the **Chart version** dropdown if you want to upgrade the version, and change the configurations in the text box if you want to upgrade the configurations.

    ![Helm upgrade 2](https://scalardb.scalar-labs.com/docs/latest/images/openshift/openshift-helm-upgrade-2.png)

1. Click the `Upgrade` button.

    ![Helm upgrade 3](https://scalardb.scalar-labs.com/docs/latest/images/openshift/openshift-helm-upgrade-3.png)

**Uninstall**

1. Select the **Helm** tab, click the **vertical ellipsis** button of the release, then choose **Delete Helm Release**.

    ![Helm uninstall 1](https://scalardb.scalar-labs.com/docs/latest/images/openshift/openshift-helm-uninstall-1.png)

### Check your deployment

After deploying or upgrading ScalarDB Cluster, you should check the following points:

1. Check if the pod status is `Running` by doing the following:

1. Select the **Topology** tab, then click the **ScalarDB icon** inside the circle of your release.

        ![Check deployment 1](https://scalardb.scalar-labs.com/docs/latest/images/openshift/openshift-check-deployment-1.png)

1. You can see the status of each pod in the right pane.

        ![Check deployment 2](https://scalardb.scalar-labs.com/docs/latest/images/openshift/openshift-check-deployment-2.png)

1. Check if the service is exposed by doing the following:

1. Select the **Topology** tab, then click the **ScalarDB icon** inside the circle of your release.

        ![Check deployment 1](https://scalardb.scalar-labs.com/docs/latest/images/openshift/openshift-check-deployment-1.png)

1. Scroll down the right pane, then click the service with the suffix `-endpoint`.

        ![Check deployment 3](https://scalardb.scalar-labs.com/docs/latest/images/openshift/openshift-check-deployment-3.png)

**Access from outside the OpenShift cluster**

If you set `scalardbCluster.service.type` to `LoadBalancer` in **Create a custom values file**, you'll see **External load balancer** in the **Type** column and an actual IP address or a hostname in the **Location** column. Note that the actual value of the IP address or hostname depends on your environment.

![Check deployment 4](https://scalardb.scalar-labs.com/docs/latest/images/openshift/openshift-check-deployment-4.png)

**Access from inside the OpenShift cluster**

If you set `scalardbCluster.service.type` to `ClusterIP` in **Create a custom values file**, you'll see **Cluster IP** in the **Type** column and an actual IP address in the **Location** column.

![Check deployment 5](https://scalardb.scalar-labs.com/docs/latest/images/openshift/openshift-check-deployment-5.png)

**minikube**

:::note

minikube is intended for development and testing purposes only. Do not use minikube in production environments.

:::

## Deploy ScalarDB Cluster on minikube for development and testing purposes

This section describes how to deploy ScalarDB Cluster on minikube for development and testing purposes.

### Prerequisites

Before you deploy ScalarDB Cluster in a Kubernetes cluster, you need to install the following tools:

1. Install the `kubectl` command by following the [official Kubernetes documentation](https://kubernetes.io/docs/tasks/tools/#kubectl). You should use the same version of `kubectl` as the supported version of Kubernetes you will use. You can see the supported Kubernetes version on the [Requirements](https://scalardb.scalar-labs.com/docs/latest/requirements#kubernetes) page.
1. Install the `helm` command by following the [official Helm documentation](https://helm.sh/docs/intro/install/).

### Deploy a Kubernetes cluster

1. Install minikube by following the [**1 Installation** section of the official minikube documentation](https://minikube.sigs.k8s.io/docs/start/). Installing the latest version of minikube is recommended.

1. Run the [`minikube start`](https://minikube.sigs.k8s.io/docs/commands/start/) command to start a Kubernetes cluster, replacing the contents of the angle brackets as described.

```console
minikube start --kubernetes-version=<KUBERNETES_VERSION>
```

    :::note

    You must specify the supported version of Kubernetes. You can see the supported Kubernetes version on the [Requirements](https://scalardb.scalar-labs.com/docs/latest/requirements#kubernetes) page.

    :::

1. Check if the Kubernetes cluster is running.

```console
kubectl get node
```

    You can see the `STATUS` is `Ready` as follows:

```console
$ kubectl get node
NAME       STATUS   ROLES           AGE   VERSION
minikube   Ready    control-plane   65m   vX.YY.Z
```

### Create a Kubernetes namespace

1. Create a Kubernetes namespace to deploy ScalarDB Cluster in, replacing the contents in the angle brackets as described.

```console
kubectl create ns <KUBERNETES_NAMESPACE>
```

### Deploy a backend database

You can use a PostgreSQL container deployed in the Kubernetes cluster for testing in the minikube environment. You can deploy a PostgreSQL pod as follows:

1. Add the Bitnami Helm Chart repository.

```console
helm repo add bitnami https://charts.bitnami.com/bitnami
```

1. Update the Helm Chart repository to keep it up-to-date.

```console
helm repo update bitnami
```

1. Deploy a PostgreSQL pod by using the `helm install` command, replacing the contents in the angle brackets as described.

```console
helm install postgresql-scalardb-cluster bitnami/postgresql \
  --set auth.postgresPassword=postgres \
  --set primary.persistence.enabled=false \
  -n <KUBERNETES_NAMESPACE>
```

    :::note

    You can use other databases for testing. You can see the supported backend databases for ScalarDB Cluster on the [Requirements](https://scalardb.scalar-labs.com/docs/latest/requirements#databases-1) page.

    :::

### Create a custom values file

Create your custom values file `scalardb-cluster.yaml` based on your environment and your decisions in the previous steps.

#### Set the required configurations

1. Set the container image configurations.

Based on which edition and pricing model you want to use, set the container image configuration to `scalardbCluster.image.repository`. Select one of the following editions to see an example of this configuration.

**Standard**

```yaml
scalardbCluster:
  image:
    repository: "ghcr.io/scalar-labs/scalardb-cluster-node-byol-standard"
```

**Premium**

```yaml
scalardbCluster:
  image:
    repository: "ghcr.io/scalar-labs/scalardb-cluster-node-byol-premium"
```

1. Set the membership configurations.

You must always set the following three properties if you deploy ScalarDB Cluster in a Kubernetes environment by using Scalar Helm Chart. These properties are fixed values. Since the properties don't depend on individual environments, you can set the same values by copying the following values and pasting them in `scalardbCluster.scalardbClusterNodeProperties`.

```yaml
scalardbCluster:
  scalardbClusterNodeProperties: |
    scalar.db.cluster.membership.type=KUBERNETES
    scalar.db.cluster.membership.kubernetes.endpoint.namespace_name=${env:SCALAR_DB_CLUSTER_MEMBERSHIP_KUBERNETES_ENDPOINT_NAMESPACE_NAME}
    scalar.db.cluster.membership.kubernetes.endpoint.name=${env:SCALAR_DB_CLUSTER_MEMBERSHIP_KUBERNETES_ENDPOINT_NAME}
```

1. Set the license configurations.

You must set the license configurations, replacing the contents in the angle brackets as described, based on the license you have. For details about license configurations, see [How to Configure a License Key](https://scalardb.scalar-labs.com/docs/latest/scalar-licensing).

```yaml
scalardbCluster:
  scalardbClusterNodeProperties: |
    scalar.db.cluster.node.licensing.license_key=<YOUR_LICENSE_KEY>
    scalar.db.cluster.node.licensing.license_check_cert_pem=<CERTIFICATE>
```

1. Set the database configurations.

    If you deployed the PostgreSQL pod by following **Deploy a backend database**, set the following configurations, replacing the contents in the angle brackets as described.

```yaml
scalardbCluster:
  scalardbClusterNodeProperties: |
    scalar.db.storage=jdbc
    scalar.db.contact_points=jdbc:postgresql://postgresql-scalardb-cluster:5432/postgres
    scalar.db.username=${env:SCALAR_DB_USERNAME}
    scalar.db.password=${env:SCALAR_DB_PASSWORD}
```

    :::note

- In a later step, you will need to create a Kubernetes secret and set the configuration `scalardbCluster.secretName`.
- If you chose a different database in **Deploy a backend database**, set the database configurations in `scalardbCluster.scalardbClusterNodeProperties`. Select one of the following databases to see an example of these configurations. Also, please replace the contents in the angle brackets as described.

**JDBC databases**

```yaml
scalardbCluster:
  scalardbClusterNodeProperties: |
    scalar.db.storage=jdbc
    scalar.db.contact_points=<JDBC_URL>
    scalar.db.username=${env:SCALAR_DB_USERNAME}
    scalar.db.password=${env:SCALAR_DB_PASSWORD}
```

**DynamoDB**

```yaml
scalardbCluster:
  scalardbClusterNodeProperties: |
    scalar.db.storage=dynamo
    scalar.db.contact_points=<AWS_REGION>
    # Access key
    scalar.db.username=${env:SCALAR_DB_USERNAME}
    # Secret access key
    scalar.db.password=${env:SCALAR_DB_PASSWORD}
```

**Cosmos DB for NoSQL**

```yaml
scalardbCluster:
  scalardbClusterNodeProperties: |
    scalar.db.storage=cosmos
    # Cosmos DB for NoSQL URI
    scalar.db.contact_points=${env:SCALAR_DB_USERNAME}
    # Cosmos DB for NoSQL key
    scalar.db.password=${env:SCALAR_DB_PASSWORD}
```

**Cassandra**

```yaml
scalardbCluster:
  scalardbClusterNodeProperties: |
    scalar.db.storage=cassandra
    scalar.db.contact_points=<COMMA_SEPARATED_CONTACT_POINTS>
    scalar.db.username=${env:SCALAR_DB_USERNAME}
    scalar.db.password=${env:SCALAR_DB_PASSWORD}
```

:::

1. Set the service configurations.

Based on the connectivity of ScalarDB Cluster, you need to set `scalardbCluster.service.type`. Select one of the following types of connections to see an example of this configuration.

**external-k8s**

If your application accesses ScalarDB Cluster from outside the Kubernetes cluster, set `scalardbCluster.service.type` to `LoadBalancer`.

```yaml
scalardbCluster:
  service:
    type: "LoadBalancer"
```

**internal-k8s**

If your application accesses ScalarDB Cluster from inside the Kubernetes cluster, set `scalardbCluster.service.type` to `ClusterIP`.

```yaml
scalardbCluster:
  service:
    type: "ClusterIP"
```

1. Set the secret name configurations.

```yaml
scalardbCluster:
  secretName: "scalardb-cluster-credentials"
```

:::note

In a later step, you will need to create a Kubernetes secret named `scalardb-cluster-credentials`.

:::

#### Set the optional configurations

- You can see the optional configurations for the Helm Chart of ScalarDB Cluster in [Optional configurations](https://scalardb.scalar-labs.com/docs/latest/helm-charts/configure-custom-values-scalardb-cluster#optional-configurations). Set the optional configurations based on your environment if necessary.
- You can see all the configurations for ScalarDB Cluster in [ScalarDB Cluster Configurations](https://scalardb.scalar-labs.com/docs/latest/scalardb-cluster/scalardb-cluster-configurations).

#### Example

All of the configurations above go into a single `scalardb-cluster.yaml` file. When multiple steps set `scalardbCluster.scalardbClusterNodeProperties`, combine all the property lines under one `scalardbClusterNodeProperties` block. For example:

```yaml
scalardbCluster:
  # Image configurations
  image:
    repository: "ghcr.io/scalar-labs/scalardb-cluster-node-byol-premium"
  # Properties
  scalardbClusterNodeProperties: |
    # Membership configurations
    scalar.db.cluster.membership.type=KUBERNETES
    scalar.db.cluster.membership.kubernetes.endpoint.namespace_name=${env:SCALAR_DB_CLUSTER_MEMBERSHIP_KUBERNETES_ENDPOINT_NAMESPACE_NAME}
    scalar.db.cluster.membership.kubernetes.endpoint.name=${env:SCALAR_DB_CLUSTER_MEMBERSHIP_KUBERNETES_ENDPOINT_NAME}
    # License configurations
    scalar.db.cluster.node.licensing.license_key=<YOUR_LICENSE_KEY>
    scalar.db.cluster.node.licensing.license_check_cert_pem=<CERTIFICATE>
    # Database configurations
    scalar.db.storage=jdbc
    scalar.db.contact_points=<JDBC_URL>
    scalar.db.username=${env:SCALAR_DB_USERNAME}
    scalar.db.password=${env:SCALAR_DB_PASSWORD}
  # Service configurations
  service:
    type: "LoadBalancer"
  # Secret configurations
  secretName: "scalardb-cluster-credentials"
```

### Create a secret

You should set the credentials to access the backend database through the secret resource.

:::warning

Although you can set the credentials directly in the configuration file without using a secret resource, doing so is not secure and therefore not recommended.

:::

```console
kubectl create secret generic scalardb-cluster-credentials \
  --from-literal=SCALAR_DB_USERNAME=<VALUE_OF_USERNAME> \
  --from-literal=SCALAR_DB_PASSWORD=<VALUE_OF_PASSWORD> \
  -n <KUBERNETES_NAMESPACE>
```

### Deploy ScalarDB Cluster by using a Helm Chart

Deploy, upgrade, or uninstall the ScalarDB Cluster deployment by using the `helm` command with your custom values file `scalardb-cluster.yaml` that you created in **Create a custom values file**.

#### Prerequisites

1. Add the Scalar Helm Chart repository and update it to the latest version by using the `helm repo add` command and `helm repo update` command as follows:

```console
helm repo add props.helmRepoName props.helmRepoUrl
```

```console
helm repo update props.helmRepoName
```

1. Decide on the version of props.productName (strictly, the corresponding chart version) that you will deploy or upgrade. You can check the version by running the following command:

```console
helm search repo props.helmRepoName/&lt;CHART_NAME&gt; -l
```

   :::tip

   In this document (when you deploy props.productName), run the following command:

```console
helm search repo props.helmRepoName/props.helmChartName -l
```

   :::

   For example, you should see a similar output as below:

```console
NAME                        CHART VERSION   APP VERSION
   props.helmRepoName/&lt;CHART_NAME&gt;    1.9.0           3.16.1
   props.helmRepoName/&lt;CHART_NAME&gt;    1.8.1           3.16.1
   props.helmRepoName/&lt;CHART_NAME&gt;    1.8.0           3.16.0
   props.helmRepoName/&lt;CHART_NAME&gt;    1.7.6           3.15.5
   props.helmRepoName/&lt;CHART_NAME&gt;    1.7.5           3.15.5
   props.helmRepoName/&lt;CHART_NAME&gt;    1.7.4           3.15.5
   props.helmRepoName/&lt;CHART_NAME&gt;    1.7.3           3.15.4
   props.helmRepoName/&lt;CHART_NAME&gt;    1.7.2           3.15.3
   props.helmRepoName/&lt;CHART_NAME&gt;    1.7.1           3.15.2
   props.helmRepoName/&lt;CHART_NAME&gt;    1.7.0           3.15.1
   props.helmRepoName/&lt;CHART_NAME&gt;    1.6.4           3.14.4
   props.helmRepoName/&lt;CHART_NAME&gt;    1.6.3           3.14.3
   props.helmRepoName/&lt;CHART_NAME&gt;    1.6.2           3.14.2
   props.helmRepoName/&lt;CHART_NAME&gt;    1.6.1           3.14.1
   props.helmRepoName/&lt;CHART_NAME&gt;    1.6.0           3.14.0
```

   :::note

   - `APP VERSION` means the version of props.productName itself. First, check this version to decide which version of props.productName you will deploy or upgrade.
   - After checking the version under `APP VERSION` and deciding which version of props.productName you will deploy or upgrade, use the corresponding version under `CHART VERSION`.
   - If there are several of the same versions under `APP VERSION`, use the latest version under `CHART VERSION`. For example:
- If you want to deploy props.productName 3.16.1, use `1.9.0` as `CHART VERSION`.
- If you want to deploy props.productName 3.15.5, use `1.7.6` as `CHART VERSION`.
- If you want to deploy props.productName 3.14.4, use `1.6.4` as `CHART VERSION`.

   :::

#### Deploy, upgrade, or uninstall

**Deploy**

  Deploy props.productName by using the `helm install` command as follows:

```console
helm install &lt;RELEASE_NAME&gt; props.helmRepoName/props.helmChartName -f props.helmChartName.yaml --namespace &lt;props.namespacePlaceHolder&gt; --version &lt;CHART_VERSION&gt;
```

  :::note

  - Change `<RELEASE_NAME>` to the arbitrary (unique) name of your deployment.
  - For the `--namespace` option, change `\<props.namespacePlaceHolder\>` to the name of the Kubernetes namespace that you want to deploy props.productName to.
  - For the `--version` option, change `<CHART_VERSION>` to the version that you noted in the previous step.

  :::

**Upgrade**

  Upgrade the existing deployment of props.productName by using the `helm upgrade` command as follows:

```console
helm upgrade &lt;RELEASE_NAME&gt; props.helmRepoName/props.helmChartName -f props.helmChartName.yaml --namespace &lt;props.namespacePlaceHolder&gt; --version &lt;CHART_VERSION&gt;
```

  :::note

  - Change `<RELEASE_NAME>` to the arbitrary (unique) name of the deployment that you want to upgrade.
  - For the `--namespace` option, change `\<props.namespacePlaceHolder\>` to the name of the Kubernetes namespace that you want to upgrade props.productName of.
  - For the `--version` option, change `<CHART_VERSION>` to the version that you noted in the previous step.

  :::

  :::important

  Downgrading the version of props.productName is not supported. When specifying a version number, you can do only the following:

  - Specify the same version as the existing deployment. For example, you might do this when updating configurations.
  - Specify a version that is greater than the existing deployment. For example, you might do this when upgrading the version of props.productName.

  :::

**Uninstall**

  Uninstall the existing deployment of props.productName by using the `helm uninstall` command as follows:

```console
helm uninstall &lt;RELEASE_NAME&gt; --namespace &lt;props.namespacePlaceHolder&gt;
```

  :::note

  - Change `<RELEASE_NAME>` to the arbitrary (unique) name of the deployment that you want to uninstall.
  - For the `--namespace` option, change `\<props.namespacePlaceHolder\>` to the name of the Kubernetes namespace that you want to uninstall props.productName of.

  :::

### Expose a service

**Access from outside the Kubernetes cluster**

If you set `scalardbCluster.service.type` to `LoadBalancer` in **Create a custom values file**, you need to run the `minikube tunnel` command to expose the service to access the ScalarDB Cluster deployment from outside minikube.

```console
minikube tunnel
```

:::note

You need to run the `minikube tunnel` command in another terminal since you must keep the `minikube tunnel` command running.

:::

**Access from inside the Kubernetes cluster**

If you set `scalardbCluster.service.type` to `ClusterIP` in **Create a custom values file**, you don't need to run any commands since you won't be exposing the service outside of minikube.

### Check your deployment

After deploying or upgrading ScalarDB Cluster, you should check the following points:

1. Check if the pod status is `Running`, replacing the contents in the angle brackets as described.

```console
kubectl get pod -n <KUBERNETES_NAMESPACE>
```

    For example, you can see `Running` in the `STATUS` column and `1/1` in the `READY` column as follows:

```console
$ kubectl get pod -n default
    NAME                                     READY   STATUS    RESTARTS   AGE
    scalardb-cluster-node-5cbb9c6f94-7vr6d   1/1     Running   0          30s
    scalardb-cluster-node-5cbb9c6f94-ql86r   1/1     Running   0          30s
    scalardb-cluster-node-5cbb9c6f94-vpklh   1/1     Running   0          30s
```

1. Check if the service is exposed, replacing the contents in the angle brackets as described.

```console
kubectl get svc -n <KUBERNETES_NAMESPACE>
```

**external-k8s**

If you set `scalardbCluster.service.type` to `LoadBalancer` in **Create a custom values file**, you'll see the IP address in the `EXTERNAL-IP` column for the service with the suffix `-endpoint`, for example, as follows:

```console
$ kubectl get svc -n default
      NAME                        TYPE           CLUSTER-IP       EXTERNAL-IP   PORT(S)           AGE
      kubernetes                  ClusterIP      10.96.0.1        <none>        443/TCP           6m33s
      scalardb-cluster-endpoint   LoadBalancer   10.110.171.160   127.0.0.1     60053:30768/TCP   3m57s
      scalardb-cluster-headless   ClusterIP      None             <none>        60053/TCP         3m57s
      scalardb-cluster-metrics    ClusterIP      10.109.90.225    <none>        9080/TCP          3m57s
```

**internal-k8s**

If you set `scalardbCluster.service.type` to `ClusterIP` in **Create a custom values file**, you'll see the IP address in the `CLUSTER-IP` column for the service with the suffix `-endpoint`, for example, as follows:

```console
$ kubectl get svc -n default
      NAME                        TYPE        CLUSTER-IP       EXTERNAL-IP   PORT(S)     AGE
      kubernetes                  ClusterIP   10.96.0.1        <none>        443/TCP     9m54s
      scalardb-cluster-endpoint   ClusterIP   10.110.171.160   <none>        60053/TCP   7m18s
      scalardb-cluster-headless   ClusterIP   None             <none>        60053/TCP   7m18s
      scalardb-cluster-metrics    ClusterIP   10.109.90.225    <none>        9080/TCP    7m18s
```

**Other platform**

If you want to use other platforms, please [contact us](https://www.scalar-labs.com/contact).
