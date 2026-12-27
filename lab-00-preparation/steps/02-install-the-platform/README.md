# 0.2 · Install the platform

[Lab 00 · Prepare an isolated classroom](../../README.md) · [中文](README.zh-CN.md) · [OpenShift Dev Spaces Workshop](../../../README.md)

Platform administrator

![Administrator → OpenShift → Dev Spaces](../../diagram-en.svg)

From the repository root copy the sample once. Set PROFILE=dedicated, the exact API_SERVER and storage class. For private Git set INGRESS_CA to a public CA file. Inspect the Operator plans between runs.

```bash
cp -n environment/workshop.env.example workshop.env
test -s workshop.env && echo 'workshop.env ready'
```

**Example output**

```text
workshop.env ready
```

**Pause here.** Set the actual API, storage class and dedicated profile in workshop.env. Save before continuing.

```bash
make doctor
```

**Example output · V8 excerpt**

```text
Local CLI tools present. No cluster changes.
API, cluster version, storage and namespace permission OK
```

```bash
make plan
```

**Example output · V8 with example hostnames**

```text
Profile: dedicated API: https://api.ws.example.invalid:6443 storage: nfs-csi
Dedicated only: namespaces, pinned manual subscriptions, CheCluster, sample Git and mirror. Additional step: publish-tools. No live changes.
```

```bash
make install
```

**Example output · V8 excerpt**

```text
Created /namespace/ds-workshop-lab5
Created /namespace/openshift-devspaces
Created openshift-operators/subscriptions.operators.coreos.com/ds07-devspaces
Review install-272l4 in Console → Ecosystem → Installed Operators. Approve the pinned versions, then repeat make install.
```

Manual approval pauses here. Check the versions in your own plan, approve and rerun until the repository addresses appear.

```bash
make install
```

**Example output · V8 with example hostnames**

```text
deployment "lab5-sources" successfully rolled out
Input A https://order-git.apps.ws.example.invalid/a.git B https://order-git.apps.ws.example.invalid/b.git Stacks https://order-git.apps.ws.example.invalid/stacks.git
deployment "lab5-mirror" successfully rolled out
Capture the plain Git A baseline before make publish-tools.
```

## Expected result

Review the current Red Hat stable Dev Spaces, its resolved DWO dependency and Pipelines 1.25.0. Repeat make install after each approval. The final command prints Git A and B URLs.

## If it fails

Stop on a version mismatch. Existing platforms use the developer profile with preprovisioned projects.

[Check the platform](../01-check-the-platform/README.md) · [Verify the service route](../03-verify-the-service-route/README.md) · [Final state](../../final-state/README.md)
