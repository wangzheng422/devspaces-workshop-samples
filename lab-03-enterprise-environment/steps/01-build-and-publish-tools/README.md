# 3.1 · Build and publish tools

[Lab 03 · Share enterprise tools](../../README.md) · [中文](README.zh-CN.md) · [OpenShift Dev Spaces Workshop](../../../README.md)

Platform administrator and developer

For a multi-platform base, locate the linux/amd64 child in dockerImageManifests[].digest and match it to the imported base tag image.metadata.name. Separately compare the build result, enterprise tag and running pod image SHA-256.

![PipelineRun → Registry → Tools image](../../diagram-en.svg)

After recording the plain Git baseline, review the registry prerequisite. The administrator runs these commands from the root. Inspect Pipelines → PipelineRuns and the build log.

Finish Lab 02, save changes and stop baseline workspaces. Shared settings can recreate Pods. The command below publishes automatically. Alternatively run `WORKSHOP_CONSOLE=true make publish-tools` and import .workshop/run.yaml when prompted. After the build add defaultComponents from .workshop/components.yaml to CheCluster → YAML → spec.devEnvironments. If Save reports a version conflict, select Reload, inspect the latest resource and repeat only that change.

```bash
make publish-tools
```

**Example output · illustrative excerpt**

```text
Default for new projects image-registry.openshift-image-registry.svc:5000/ds-workshop-lab5/enterprise-udi@sha256:7c5ee8733810e808657ed6f008ff8697aa9534e65fc467e1ec986077733e0d58
```

Wait for a successful exit and the Default for new projects message. Before assigning workspaces, compare both lines below from the same directory. The hash will vary by build.

```bash
jq -er .image .workshop/resources.json
oc -n openshift-devspaces get checluster devspaces -o json | jq -er '.spec.devEnvironments.defaultComponents[0].container.image'
```

**Example output**

```text
image-registry.openshift-image-registry.svc:5000/ds-workshop-lab5/enterprise-udi@sha256:7c5ee8733810e808657ed6f008ff8697aa9534e65fc467e1ec986077733e0d58
image-registry.openshift-image-registry.svc:5000/ds-workshop-lab5/enterprise-udi@sha256:7c5ee8733810e808657ed6f008ff8697aa9534e65fc467e1ec986077733e0d58
```

```bash
oc -n ds-workshop-lab5 get pr
```

**Example output · V8 excerpt**

```text
NAME                  SUCCEEDED   REASON      STARTTIME   COMPLETIONTIME
lab5-build-udi-3321   True        Succeeded   4m13s       30s
```

```bash
oc -n ds-workshop-lab5 get istag enterprise-udi:3.32.1 -o jsonpath='{.image.metadata.name}{"\n"}'
```

**Example output · V8 excerpt**

```text
sha256:7c5ee8733810e808657ed6f008ff8697aa9534e65fc467e1ec986077733e0d58
```

For the instructor Console path replace the first command with `WORKSHOP_CONSOLE=true make publish-tools`. At the prompt use Import YAML in the build project, paste .workshop/run.yaml and click Create. After the build wait for the next prompt. In openshift-devspaces open CheCluster devspaces → YAML. Insert only the defaultComponents list from .workshop/components.yaml under spec.devEnvironments and Save. Each prompt allows 15 minutes. The installer checks object identity and the saved values. Remove the manually created PipelineRun separately.

## Expected result

Compare IMAGE_DIGEST with the tag and CheCluster.spec.devEnvironments.defaultComponents[0].container.image. External image mode skips the build.

## If it fails

Check the Buildah Task and base-image pull permission before retrying. A failed PipelineRun needs a new name.

[Authorize the tools image](../02-authorize-the-tools-image/README.md) · [Final state](../../final-state/README.md)
