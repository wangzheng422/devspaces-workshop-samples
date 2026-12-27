# 3.2 · Authorize the tools image

[Lab 03 · Share enterprise tools](../../README.md) · [中文](README.zh-CN.md) · [OpenShift Dev Spaces Workshop](../../../README.md)

Platform administrator and developer

Before the student clicks, the dedicated cluster admin can run `python3 environment/prepare-seats.py lab05` in another terminal. Replace lab05 with the assigned synthetic account. The watcher waits for the workspace service account and grants access only to the enterprise image. Avoid concurrent changes to the install ledger. After ImagePullBackOff, verify access and use Open on the existing entry.

![PipelineRun → Registry → Tools image](../../diagram-en.svg)

Import a.git in a fresh account. From Dashboard identify the actual project and workspace. Administrator runs the grant for the integrated image only.

```bash
oc get dw -A
```

**Example output · illustrative excerpt**

```text
NAMESPACE         NAME     DEVWORKSPACE ID             PHASE
lab05-devspaces   a-iliy   workspacef2cf020b8041426c   Running
```

Set PROJECT and WORKSPACE to the actual NAMESPACE and NAME.

```bash
make grant PROJECT="$PROJECT" WORKSPACE="$WORKSPACE"
```

**Example output · V8 excerpt**

```text
Created ds-workshop-lab5/rolebinding/read-workspacef2cf020b8041426c
Reopen the original entry and inspect its tools imageID.
```

```bash
oc -n "$PROJECT" get pods -l controller.devfile.io/devworkspace_id -o jsonpath='{range .items[*].status.containerStatuses[?(@.name=="tools")]}{.imageID}{"\n"}{end}'
```

**Example output**

```text
image-registry.openshift-image-registry.svc:5000/ds-workshop-lab5/enterprise-udi@sha256:7c5ee8733810e808657ed6f008ff8697aa9534e65fc467e1ec986077733e0d58
```

## Expected result

Open the original entry again if it stopped. Compare the tools image SHA-256 with the build output, then check copilot --version.

## If it fails

Do not grant all projects pull access. Recheck the account after recreating a workspace.

[Build and publish tools](../01-build-and-publish-tools/README.md) · [Check shared settings](../03-check-shared-settings/README.md) · [Final state](../../final-state/README.md)
