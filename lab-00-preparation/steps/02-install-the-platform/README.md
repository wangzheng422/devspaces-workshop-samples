# 0.2 · Install the platform

[Lab 00 · Prepare an isolated classroom](../../README.md) · [中文](README.zh-CN.md) · [OpenShift Dev Spaces Workshop](../../../README.md)

Platform administrator

![Administrator → OpenShift → Dev Spaces](../../diagram-en.svg)

Skip the copy when the dedicated preflight has already created workshop.env. Otherwise copy the sample at the repository root. Set PROFILE=dedicated, the exact API_SERVER and storage class. For private Git set INGRESS_CA to a public CA file. Inspect the Operator plans between runs.

```bash
cp -n environment/workshop.env.example workshop.env
```

**Example output**

```text
(no output on success)
```

Check a fresh copy. Inspect an existing file before reuse.

```bash
test -s workshop.env && echo 'workshop.env ready'
```

**Example output**

```text
workshop.env ready
```

This confirms a nonempty file only. Set the target next.

**Pause here.** Set the actual API, storage class and dedicated profile in workshop.env. Save before continuing.

```bash
make doctor
```

**Example output · observed excerpt**

```text
Local CLI tools present. No cluster changes.
API, cluster version, storage and namespace permission OK
```

Proceed after both lines appear.

```bash
make plan
```

**Example output · observed excerpt**

```text
Profile: dedicated API: https://api.ws.example.invalid:6443 storage: nfs-csi
Dedicated only: namespaces, pinned manual subscriptions, CheCluster, sample Git and mirror. Additional step: publish-tools. No live changes.
```

Check the profile, real host and storage class before changing anything.

```bash
make install
```

**Example output · observed excerpt**

```text
Selected Red Hat stable devspacesoperator.v3.32.1
Created /namespace/ds-workshop-lab5
Created /namespace/openshift-devspaces
Created openshift-operators/subscriptions.operators.coreos.com/ds07-devspaces
Resolved devspacesoperator.v3.32.1 devworkspace-operator.v1.1.1 install-p95rj
Review install-p95rj in Console → Ecosystem → Installed Operators. Approve the pinned versions, then repeat make install.
```

The Review pause is expected. Use your own plan ID.

![InstallPlan → Preview → Approve](../../../visuals/screens/plan.png)

System detail · InstallPlan → Preview → Approve

**Slide 5 · Approve the selected versions**

![Approve the selected versions](../../../visuals/slides/en/5.jpg)

Manual approval pauses here. Check the versions in your own plan, approve and rerun until the repository addresses appear.

```bash
make install
```

**Example output · observed excerpt**

```text
deployment "lab5-sources" successfully rolled out
Input A https://order-git.apps.ws.example.invalid/a.git B https://order-git.apps.ws.example.invalid/b.git Stacks https://order-git.apps.ws.example.invalid/stacks.git
deployment "lab5-mirror" successfully rolled out
Capture the plain Git A baseline before make publish-tools.
```

Copy both repository URLs. Publish the tools image after the baseline.

## Expected result

Review the current Red Hat stable Dev Spaces, its resolved DWO dependency and Pipelines 1.25.0. Repeat make install after each approval. The final command prints Git A and B URLs.

## If it fails

Stop on a version mismatch. Existing platforms use the developer profile with preprovisioned projects.

[← 0.1a · Classroom sign-in (optional)](../../../integrations/keycloak/README.md) · [→ 0.3 · Verify the service route](../03-verify-the-service-route/README.md)
