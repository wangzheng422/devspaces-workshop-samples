# Optional isolated task

[中文](README.zh-CN.md) · [Workshop](../../README.md) · [Lab 08](../../lab-08-ai-assisted-development/README.md)

Use the helper as lab administrator with upstream connectivity and a separate build project. Regular workspaces do not need this option. The assistant stays in the workspace. Only four reviewed files cross the boundary.

Controller → Gateway → Supervisor → Sandbox. Confirm that this isolated lab has no existing Agent Sandbox controller. The installer checks upstream files and packages the pinned chart from source.

```bash
bash integrations/openshell/fetch.sh
```

**Example output · illustrative, check your own result**

```text
helm.tgz: OK
openshell.tar.gz: OK
sandbox.yaml: OK
os-source.tgz: OK
openshell 0.1.14
```

Complete the enterprise build and Lab 07 negative control. The PostgreSQL instance is disposable. Use namespace-assigned identities with the upstream SCC overlay. Grant read access only to the enterprise image.

```bash
bash integrations/openshell/controls.sh sandbox-install
bash integrations/openshell/controls.sh sandbox-attach
```

**Example output · illustrative, check your own result**

```text
openshell 0.1.14
No sandboxes found.
Policy is valid (offline): ds07-policy.yaml
```

The task uses a disposable emptyDir. Export the reviewed files before removing the Pod. The developer workspace keeps its own storage.

```bash
bash integrations/openshell/create-sandbox.sh ds07-task905
```

**Example output · illustrative, check your own result**

```text
NAME          PHASE
ds07-task905  Ready
```

Review the assistant proposal first. Check both network decisions, two initial failures, five passing checks and byte-for-byte readback. Still run independent CI.

```bash
bash integrations/openshell/verify.sh
```

**Example output · illustrative, check your own result**

```text
FAIL  129.99 + 0.015   expected 130.01   actual 130.00
PASS  129.99 + 0.015   expected 130.01   actual 130.01
ALLOWED GET http://lab5-mirror.ds-workshop-lab5.svc.cluster.local:8080/healthz
DENIED negative-control.ds-workshop-lab5.svc.cluster.local
```

Remove only your sandbox after checking its retained files. Review cleanup.sh before removing the gateway. The owner reviews any remaining controller and CRDs. Automatic delegation and whole-IDE hosting have not been verified.

## Source files

[cleanup.sh](cleanup.sh) · [controls.sh](controls.sh) · [create-sandbox.sh](create-sandbox.sh) · [fetch.sh](fetch.sh) · [os-db.sh](os-db.sh) · [verify.sh](verify.sh)
