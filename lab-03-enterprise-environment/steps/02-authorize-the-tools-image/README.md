# 3.2 · Authorize the tools image

[Lab 03 · Share enterprise tools](../../README.md) · [中文](README.zh-CN.md) · [OpenShift Dev Spaces Workshop](../../../README.md)

Platform administrator and developer

Before the student clicks, the dedicated cluster admin can run `python3 environment/prepare-seats.py lab05` in another terminal. Replace lab05 with the assigned synthetic account. The watcher waits for the workspace service account and grants access only to the enterprise image. Avoid concurrent changes to the install ledger. After ImagePullBackOff, verify access and use Open on the existing entry.

![PipelineRun → Registry → Tools image](../../diagram-en.svg)

If the watcher already granted access skip the manual grant. Import a.git in a fresh account. From Dashboard identify the actual project and workspace. Administrator runs the grant for the integrated image only.

```bash
oc get dw -A
```

**Example output**

```text
NAMESPACE         NAME     DEVWORKSPACE ID             PHASE
lab05-devspaces   a-9qtu   workspacee6e357663abc40a5   Running
```

Set PROJECT and WORKSPACE to the actual NAMESPACE and NAME.

```bash
make grant PROJECT="$PROJECT" WORKSPACE="$WORKSPACE"
```

**Example output**

```text
Created ds-workshop-lab5/rolebinding/read-workspacee6e357663abc40a5
```

Grant only the selected workspace service account.

```bash
oc -n "$PROJECT" get pods -l controller.devfile.io/devworkspace_id -o jsonpath='{range .items[*].status.containerStatuses[?(@.name=="tools")]}{.imageID}{"\n"}{end}'
```

**Example output**

```text
image-registry.openshift-image-registry.svc:5000/ds-workshop-lab5/enterprise-udi@sha256:4e5a36057ffb9f0ae553a3cbc81fc043c74b8c6839dd892d933c6612d482dfe9
```

![New account → import a.git → Terminal → New Terminal](../../../visuals/screens/tools.png)

System detail · New account → import a.git → Terminal → New Terminal

**Slide 20 · Check a fresh workspace on the same commit**

![Check a fresh workspace on the same commit](../../../visuals/slides/en/20.jpg)

## Expected result

Open the original entry again if it stopped. Compare the tools image SHA-256 with the build output, then check copilot --version.

## If it fails

Do not grant all projects pull access. Recheck the account after recreating a workspace.

[← 3.1 · Build and publish tools](../01-build-and-publish-tools/README.md) · [→ 3.3 · Check shared settings](../03-check-shared-settings/README.md)
