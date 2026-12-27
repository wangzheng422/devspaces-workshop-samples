# 0.3 · Verify the service route

[Lab 00 · Prepare an isolated classroom](../../README.md) · [中文](README.zh-CN.md) · [OpenShift Dev Spaces Workshop](../../../README.md)

Platform administrator

![Administrator → OpenShift → Dev Spaces](../../diagram-en.svg)

As administrator verify each synthetic repository from the machine that will run the class.

### 1. Find the browser entry and Git revisions

```bash
make verify
```

**Example output · V9 with example hostnames**

```text
Succeeded devspacesoperator.v3.32.1
Succeeded devworkspace-operator.v1.1.1
Runtime 3.32.1 Active
https://devspaces.apps.ws.example.invalid
Verified Git https://order-git.apps.ws.example.invalid/a.git 1f37b4e2e95980030258f0efece203661875155f
Verified Git https://order-git.apps.ws.example.invalid/b.git 73bcaef057f99df3489f026e60c16c61ba7d5b44
Verified Git https://order-git.apps.ws.example.invalid/stacks.git 86b7268d46acbeaaa072acfab0fb0a2cbec82400
```

Open the first URL in a browser. Each remaining line gives a repository and commit. Use your own hosts and compare the commits with .workshop/resources.json from this install.

### 2. Read the platform phase and version

```bash
oc -n openshift-devspaces get checluster devspaces \
  -o custom-columns='PHASE:.status.chePhase,VERSION:.status.cheVersion,URL:.status.cheURL'
```

**Example output**

```text
PHASE    VERSION   URL
Active   3.32.1    https://devspaces.apps.ws.example.invalid
```

Check that PHASE is Active and URL matches the Dev Spaces URL above. If the fields are empty, wait for readiness.

### 3. Check the service behind the Git route

```bash
oc -n ds-workshop-lab5 get route lab5-sources \
  -o custom-columns='NAME:.metadata.name,HOST:.spec.host,SERVICE:.spec.to.name,TLS:.spec.tls.termination'
```

**Example output**

```text
NAME           HOST                                SERVICE        TLS
lab5-sources   order-git.apps.ws.example.invalid   lab5-sources   edge
```

HOST matches the Git host in all three repository URLs. Paste the full a.git URL into Create Workspace.

## Expected result

The service is Active. Git reports matching revisions. Record the approved browser and Git addresses separately.

## If it fails

Check DNS, route TLS and Git CA trust. Never disable verification for the class.

[Install the platform](../02-install-the-platform/README.md) · [Final state](../../final-state/README.md)
