# 8.3 · Verify outside the workspace

[Lab 08 · Review AI changes](../../README.md) · [中文](README.zh-CN.md) · [OpenShift Dev Spaces Workshop](../../../README.md)

Developer and independent reviewer

![Model → Reviewer → Independent CI](../../diagram-en.svg)

On the reviewer machine use a separate trusted workshop clone. Set CANDIDATE to the reviewed local checkout. Inspect the patch before submitting any trusted build.

```bash
python3 lab-08-ai-assisted-development/review.py "$CANDIDATE"
```

**Example output · V8 excerpt**

```text
--- a/Order.java
+++ b/Order.java
@@ -4,6 +4,6 @@
 public final class Order {
     public static BigDecimal settle(String fare, String adjustment) {
         BigDecimal gross = new BigDecimal(fare).add(new BigDecimal(adjustment));
-        return gross.setScale(2, RoundingMode.DOWN);
+        return gross.setScale(2, RoundingMode.HALF_UP);
     }
 }

PASS exercise diff; human and CI decisions remain separate
```

In the dedicated environment the reviewer checks that the accepted change is committed and the checkout clean. Confirm the cluster identity and pinned image. Create the Task once. Repeat the last line for later submissions. Compare the commit, five passes and TaskRun result.

```bash
git -C "$CANDIDATE" status --short
git -C "$CANDIDATE" rev-parse HEAD
```

**Example output**

```text
c4522163b5d25663164c9e194663ca91d420f23e
```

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
image-registry.openshift-image-registry.svc:5000/ds-workshop-lab5/enterprise-udi@sha256:7c5ee8733810e808657ed6f008ff8697aa9534e65fc467e1ec986077733e0d58
```

```bash
oc create -f lab-08-ai-assisted-development/ci.yaml
```

**Example output · V8 excerpt**

```text
task.tekton.dev/settlement-check created
```

```bash
bash lab-08-ai-assisted-development/ci-run.sh "$CANDIDATE" "$IMAGE"
```

**Example output · V8 excerpt**

```text
PASS exercise diff; human and CI decisions remain separate
configmap/verify-c4522163b5-1798308522-tests created
configmap/verify-c4522163b5-1798308522-change created
taskrun.tekton.dev/verify-c4522163b5-1798308522 created
taskrun.tekton.dev/verify-c4522163b5-1798308522 condition met
eba70aac42f3e3f352e48eb807a556317dedd1a459ba29e24160b38be879db54  Order.java
e5e9302969ddf4ffd0a62d6bea34b0de51a80daca6fe9e04671bb57feb55ad8c  OrderTest.java
Picked up JAVA_TOOL_OPTIONS: -Dfile.encoding=UTF-8
Picked up JAVA_TOOL_OPTIONS: -Dfile.encoding=UTF-8
PASS  129.99 + 0.015   expected 130.01   actual 130.01
PASS  89.99 + 0.014   expected 90.00   actual 90.00
PASS  -130 + -0.005   expected -130.01   actual -130.01
PASS  0.005 + 0.005   expected 0.01   actual 0.01
PASS  11.000 + 0   expected 11.00   actual 11.00
Verified c4522163b5d25663164c9e194663ca91d420f23e via verify-c4522163b5-1798308522
```

## Expected result

Only the exact tutorial rounding fix is accepted. Altering the test file must trigger rejection. Run the independent TaskRun only after review.

## If it fails

The optional sandbox receives selected files only. It does not supervise all workspace processes.

[Reject and compare](../02-reject-and-compare/README.md) · [Final state](../../final-state/README.md)
