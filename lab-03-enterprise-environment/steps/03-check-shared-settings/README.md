# 3.3 · Check shared settings

[Lab 03 · Share enterprise tools](../../README.md) · [中文](README.zh-CN.md) · [OpenShift Dev Spaces Workshop](../../../README.md)

Platform administrator and developer

![PipelineRun → Registry → Tools image](../../diagram-en.svg)

In the tools terminal check the files and environment. Maven uses -s settings.xml. npm and pip follow the two injected environment variables.

As administrator inspect the three ConfigMaps in openshift-devspaces. Labels select synchronization and annotations select the mount. Compare the copies in the user project, then verify each client from tools.

| ConfigMap | controller.devfile.io/mount-as | controller.devfile.io/mount-path | data |
|---|---|---|---|
| lab5-client-files | file | /opt/workshop-baseline | settings.xml, .npmrc, pip.conf |
| lab5-client-env | env | — | NPM_CONFIG_USERCONFIG, PIP_CONFIG_FILE, COPILOT_CUSTOM_INSTRUCTIONS_DIRS |
| lab5-agent-release | file | /.agent | REVISION, AGENTS.md |

```yaml
metadata:
  labels:
    app.kubernetes.io/part-of: che.eclipse.org
    app.kubernetes.io/component: workspaces-config
    controller.devfile.io/mount-to-devworkspace: "true"
    controller.devfile.io/watch-configmap: "true"
  annotations:
    controller.devfile.io/mount-as: file
    controller.devfile.io/mount-path: /opt/workshop-baseline
```

![Shared variables in the platform project.](../../../visuals/screens/common.png)

Shared variables in the platform project.

```bash
oc -n openshift-devspaces get cm lab5-client-files lab5-client-env lab5-agent-release -o name
```

**Example output**

```text
configmap/lab5-client-files
configmap/lab5-client-env
configmap/lab5-agent-release
```

Repeat with the actual personal namespace.

```bash
oc -n openshift-devspaces get cm lab5-client-env -o json | jq -r '.data.NPM_CONFIG_USERCONFIG,.data.PIP_CONFIG_FILE,.data.COPILOT_CUSTOM_INSTRUCTIONS_DIRS'
```

**Example output**

```text
/opt/workshop-baseline/.npmrc
/opt/workshop-baseline/pip.conf
/.agent
```

Pass settings.xml explicitly with -s or --settings for Maven. npm and pip read the paths above. The instruction path does not establish that an assistant used it.

```bash
ls -A1 /opt/workshop-baseline
```

**Example output**

```text
.npmrc
pip.conf
settings.xml
```

```bash
printenv NPM_CONFIG_USERCONFIG PIP_CONFIG_FILE
```

**Example output · observed excerpt**

```text
/opt/workshop-baseline/.npmrc
/opt/workshop-baseline/pip.conf
```

Match the mounted paths.

```bash
cat /.agent/REVISION
```

**Example output · observed excerpt**

```text
2d028c612536d94c6c8fce20e658c3229b388c70
```

Record the shared revision.

```bash
sha256sum /.agent/AGENTS.md
```

**Example output · observed excerpt**

```text
9aaaf4f4f136d510461c0eec208e834eb7b69a7c392abcb672c00c27fd673309  /.agent/AGENTS.md
```

A matching hash proves file equality only.

From the repository root on the admin host, switch to the same user project. Enter the running workspace pod name from the first command. The tools container needs Maven, npm and pip.

```bash
oc get pods -l controller.devfile.io/devworkspace_id
```

**Example output**

```text
NAME                                         READY   STATUS    RESTARTS   AGE
workspacee6e357663abc40a5-7978c66d84-7hl7j   2/2     Running   0          4m
```

```bash
read -r POD
printf '%s\n' "$POD"
```

**Example output**

```text
workspacee6e357663abc40a5-7978c66d84-7hl7j
```

```bash
oc exec -i "$POD" -c tools -- sh -ec 'test ! -e /tmp/ds07-probe.xml && cat > /tmp/ds07-probe.xml' < shared/services/probe-pom.xml
```

**Example output**

```text
(no output on success)
```

Stage the probe once.

```bash
oc exec "$POD" -c tools -- sh -c 'test -s /tmp/ds07-probe.xml && echo ready'
```

**Example output**

```text
ready
```

Only fetch packages after the probe exists.

```bash
oc exec -i "$POD" -c tools -- bash -s < environment/packages.sh
```

**Example output · observed excerpt**

```text
Maven  OK  workspace-baseline-1.0.0.jar
npm    OK  lab5-workspace-baseline-1.0.0.tgz
pip    OK  lab5_workspace_baseline-1.0.0-py3-none-any.whl
```

Confirm all three clients succeeded.

Look for OK from all three clients. If the file exists, inspect ownership before retrying. This uses the synthetic package service.

![ConfigMap → /opt/workshop-baseline → Maven / npm / pip](../../../visuals/screens/packages.png)

System detail · ConfigMap → /opt/workshop-baseline → Maven / npm / pip

**Slide 21 · Verify the clients with fresh caches**

![Verify the clients with fresh caches](../../../visuals/slides/en/21.jpg)

## Expected result

Compare lab5-client-files, lab5-client-env and lab5-agent-release in openshift-devspaces and the user project. Then verify actual package downloads.

## If it fails

An instruction mount does not prove the assistant loaded it. Inspect client discovery separately.

[← 3.2 · Authorize the tools image](../02-authorize-the-tools-image/README.md) · [→ 3.4 · Check repository exceptions](../04-check-repository-exceptions/README.md)
