# 3.1 · Build and publish tools

[Lab 03 · Share enterprise tools](../../README.md) · [中文](README.zh-CN.md) · [OpenShift Dev Spaces Workshop](../../../README.md)

Platform administrator and developer

For a multi-platform base, locate the linux/amd64 child in dockerImageManifests[].digest and match it to the imported base tag image.metadata.name. Separately compare the build result, enterprise tag and running pod image SHA-256.

![PipelineRun → Registry → Tools image](../../diagram-en.svg)

After recording the plain Git baseline, review the registry prerequisite. The administrator runs these commands from the root. Inspect Pipelines → PipelineRuns and the build log.

Finish Lab 02, save changes and stop baseline workspaces. Shared settings can recreate Pods. The command below publishes automatically. Alternatively run `WITH_EDITOR_TOOLS=true WORKSHOP_CONSOLE=true make publish-tools` and import .workshop/run.yaml when prompted. After the build add defaultComponents from .workshop/components.yaml to CheCluster → YAML → spec.devEnvironments. If Save reports a version conflict, select Reload, inspect the latest resource and repeat only that change.

Review the [package lock](../../ecosystem/extensions.lock.json) first. This option stages approved VSIX files and the order fixture inside the tools image for 3.5. The build needs Open VSX and npm. Omit WITH_EDITOR_TOOLS for the base path and skip extension distribution.

The sample hash illustrates the base order exercise. Including the extension payload produces a different image. Compare the full values from your own build.

![Build project → Import YAML → PipelineRun → Create](../../../visuals/screens/fields.png)

System detail · Build project → Import YAML → PipelineRun → Create

**Slide 17 · Trace tools back to a build**

![Trace tools back to a build](../../../visuals/slides/en/17.jpg)

```bash
WITH_EDITOR_TOOLS=true make publish-tools
```

**Example output · observed excerpt**

```text
Default for new projects image-registry.openshift-image-registry.svc:5000/ds-workshop-lab5/enterprise-udi@sha256:4e5a36057ffb9f0ae553a3cbc81fc043c74b8c6839dd892d933c6612d482dfe9
```

Wait for success before checking the record. Each build can produce a different hash.

Wait for a successful exit and the Default for new projects message. Before assigning workspaces, compare both lines below from the same directory. The hash will vary by build.

![PipelineRun → Succeeded → True](../../../visuals/screens/build.png)

System detail · PipelineRun → Succeeded → True

**Slide 18 · Follow the result into the registry**

![Follow the result into the registry](../../../visuals/slides/en/18.jpg)

```bash
jq -er .image .workshop/resources.json
```

**Example output · observed excerpt**

```text
image-registry.openshift-image-registry.svc:5000/ds-workshop-lab5/enterprise-udi@sha256:4e5a36057ffb9f0ae553a3cbc81fc043c74b8c6839dd892d933c6612d482dfe9
```

Record the image selected by the installer.

![CheCluster → YAML → Save → Reload](../../../visuals/screens/saved.png)

System detail · CheCluster → YAML → Save → Reload

**Slide 19 · Set the enterprise default**

![Set the enterprise default](../../../visuals/slides/en/19.jpg)

```bash
oc -n openshift-devspaces get checluster devspaces -o json | jq -er '.spec.devEnvironments.defaultComponents[0].container.image'
```

**Example output · observed excerpt**

```text
image-registry.openshift-image-registry.svc:5000/ds-workshop-lab5/enterprise-udi@sha256:4e5a36057ffb9f0ae553a3cbc81fc043c74b8c6839dd892d933c6612d482dfe9
```

Both lines must match. Reload on a conflict.

```bash
oc -n ds-workshop-lab5 get pr
```

**Example output**

```text
NAME                               SUCCEEDED   REASON    STARTTIME   COMPLETIONTIME
lab5-build-udi-3321-39b7faa0cbb8   True        Succeeded   4m        30s
```

Select the actual run and confirm Succeeded.

```bash
oc -n ds-workshop-lab5 get istag enterprise-udi:3.32.1 -o jsonpath='{.image.metadata.name}{"\n"}'
```

**Example output · observed excerpt**

```text
sha256:4e5a36057ffb9f0ae553a3cbc81fc043c74b8c6839dd892d933c6612d482dfe9
```

Compare with IMAGE_DIGEST on the PipelineRun.

For the instructor Console path replace the first command with `WITH_EDITOR_TOOLS=true WORKSHOP_CONSOLE=true make publish-tools`. At the prompt use Import YAML in the build project, paste .workshop/run.yaml and click Create. After the build wait for the next prompt. In openshift-devspaces open CheCluster devspaces → YAML. Insert only the defaultComponents list from .workshop/components.yaml under spec.devEnvironments and Save. Each prompt allows 15 minutes. The installer checks object identity and the saved values. Remove the manually created PipelineRun separately.

## Expected result

Compare IMAGE_DIGEST with the tag and CheCluster.spec.devEnvironments.defaultComponents[0].container.image. External image mode skips the build.

## If it fails

Check the Buildah Task and base-image pull permission before retrying. A failed PipelineRun needs a new name.

[← Lab 03 · Share enterprise tools](../../README.md) · [→ 3.2 · Authorize the tools image](../02-authorize-the-tools-image/README.md)
