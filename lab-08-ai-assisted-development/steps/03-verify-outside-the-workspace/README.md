# 8.3 · Verify outside the workspace

[Lab 08 · Review AI changes](../../README.md) · [中文](README.zh-CN.md) · [OpenShift Dev Spaces Workshop](../../../README.md)

Developer and independent reviewer

![Model → Reviewer → Independent CI](../../diagram-en.svg)

On the reviewer machine use a separate trusted workshop clone. Set CANDIDATE to the reviewed local checkout. Inspect the patch before submitting any trusted build.

If you already submitted and verified through 8.1a, compare that revision with the checks below and skip Task creation. Use the commands here for a separate reviewed checkout.

![Review one line → run original tests → commit](../../../visuals/screens/commit.png)

System detail · Review one line → run original tests → commit

**Slide 64 · Let the reviewer decide what to commit**

![Let the reviewer decide what to commit](../../../visuals/slides/en/64.jpg)

```bash
python3 lab-08-ai-assisted-development/review.py "$CANDIDATE"
```

**Example output · observed excerpt**

```text
-        return gross.setScale(2, RoundingMode.DOWN);
+        return gross.setScale(2, RoundingMode.HALF_UP);
PASS exercise diff; human and CI decisions remain separate
```

Stop if the diff contains additional edits.

In the dedicated environment the reviewer checks that the accepted change is committed and the checkout clean. Confirm the cluster identity and pinned image. Create the Task once. Repeat the last line for later submissions. Compare the commit, five passes and TaskRun result.

```bash
git -C "$CANDIDATE" status --short
```

**Example output**

```text
(no output on success)
```

Stop on any changes.

```bash
git -C "$CANDIDATE" rev-parse HEAD
```

**Example output**

```text
d376952b6bd9032bc54967fd493c80fbc9d988d0
```

Keep the candidate revision.

Only the commit appears for a clean checkout.

```bash
oc whoami --show-server
```

**Example output**

```text
https://api.ws.example.invalid:6443
```

```bash
IMAGE=$(jq -er .image .workshop/resources.json)
printf '%s\n' "$IMAGE"
```

**Example output**

```text
image-registry.openshift-image-registry.svc:5000/ds-workshop-lab5/enterprise-udi@sha256:4e5a36057ffb9f0ae553a3cbc81fc043c74b8c6839dd892d933c6612d482dfe9
```

```bash
oc create -f lab-08-ai-assisted-development/ci.yaml
```

**Example output · observed excerpt**

```text
task.tekton.dev/settlement-check created
```

Create this Task once.

```bash
bash lab-08-ai-assisted-development/ci-run.sh "$CANDIDATE" "$IMAGE"
```

**Example output · observed excerpt**

```text
PASS  129.99 + 0.015   expected 130.01   actual 130.01
PASS  89.99 + 0.014   expected 90.00   actual 90.00
PASS  -130 + -0.005   expected -130.01   actual -130.01
PASS  0.005 + 0.005   expected 0.01   actual 0.01
PASS  11.000 + 0   expected 11.00   actual 11.00
Verified d376952b6bd9032bc54967fd493c80fbc9d988d0 via verify-d376952b6b-1798358613
```

Match the revision and all five passes.

**Slide 65 · Run trusted tests outside the workspace**

![Run trusted tests outside the workspace](../../../visuals/slides/en/65.jpg)

## Expected result

Only the exact tutorial rounding fix is accepted. Altering the test file must trigger rejection. Run the independent TaskRun only after review.

## If it fails

The optional sandbox receives selected files only. It does not supervise all workspace processes.

[← 8.2 · Reject and compare](../02-reject-and-compare/README.md) · [→ 8.4 · Verify in a separate sandbox (optional)](../../../integrations/openshell/README.md)
