# 3.3 · Check shared settings

[Lab 03 · Share enterprise tools](../../README.md) · [中文](README.zh-CN.md) · [OpenShift Dev Spaces Workshop](../../../README.md)

Platform administrator and developer

![PipelineRun → Registry → Tools image](../../diagram-en.svg)

In the tools terminal check the files and environment. Maven uses -s settings.xml. npm and pip follow the two injected environment variables.

```bash
ls -A1 /opt/workshop-baseline
```

**Example output · illustrative excerpt**

```text
.npmrc
pip.conf
settings.xml
```

```bash
printenv NPM_CONFIG_USERCONFIG PIP_CONFIG_FILE
```

**Example output · V8 excerpt**

```text
/opt/workshop-baseline/.npmrc
/opt/workshop-baseline/pip.conf
```

```bash
cat /.agent/REVISION
```

**Example output · V8 excerpt**

```text
2d028c612536d94c6c8fce20e658c3229b388c70
```

```bash
sha256sum /.agent/AGENTS.md
```

**Example output · V8 excerpt**

```text
9aaaf4f4f136d510461c0eec208e834eb7b69a7c392abcb672c00c27fd673309  /.agent/AGENTS.md
```

From the repository root on the admin host, switch to the same user project. Enter the running workspace pod name from the first command. The tools container needs Maven, npm and pip.

```bash
oc get pods -l controller.devfile.io/devworkspace_id
```

**Example output**

```text
NAME                                         READY   STATUS    RESTARTS   AGE
workspacef2cf020b8041426c-7978c66d84-7hl7j   2/2     Running   0          4m
```

```bash
read -r POD
printf '%s\n' "$POD"
```

**Example output**

```text
workspacef2cf020b8041426c-7978c66d84-7hl7j
```

```bash
oc exec -i "$POD" -c tools -- sh -ec 'test ! -e /tmp/ds07-probe.xml && cat > /tmp/ds07-probe.xml' < shared/services/probe-pom.xml &&
oc exec -i "$POD" -c tools -- bash -s < environment/packages.sh
```

**Example output · V8 excerpt**

```text
Maven  OK  workspace-baseline-1.0.0.jar
lab5-workspace-baseline-1.0.0.tgz
npm    OK  lab5-workspace-baseline-1.0.0.tgz
pip    OK  lab5_workspace_baseline-1.0.0-py3-none-any.whl
```

Look for OK from all three clients. If the file exists, inspect ownership before retrying. This uses the synthetic package service.

## Expected result

Compare lab5-client-files, lab5-client-env and lab5-agent-release in openshift-devspaces and the user project. Then verify actual package downloads.

## If it fails

An instruction mount does not prove the assistant loaded it. Inspect client discovery separately.

[Authorize the tools image](../02-authorize-the-tools-image/README.md) · [Check repository exceptions](../04-check-repository-exceptions/README.md) · [Final state](../../final-state/README.md)
