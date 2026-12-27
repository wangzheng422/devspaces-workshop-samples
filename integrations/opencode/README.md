# 8.1a · Propose a change with OpenCode

[中文](README.zh-CN.md) · [Workshop](../../README.md) · [Lab 08](../../lab-08-ai-assisted-development/README.md)

Use the original order from 8.1. Choose path two for the workspace exercise. Path one checks direct connectivity only. Without an approved provider skip online generation and take a manual candidate to 8.3.

Path one · Standard provider in an isolated copy of the synthetic exercise. Use your own authorization for an approved endpoint and account for model charges.

```bash
bash integrations/opencode/fetch.sh
```

**Example output**

```text
code.tgz: OK
opencode v2.6.7
```

From the repository root prepare an isolated copy. WORKSHOP_KEY_FILE points to your own mode 0600 raw one-line credential outside Git. Never put credentials in a command, source file or recording. direct.json supplies an approved compatible endpoint and model, defaulting to AIHubMix.

```bash
root=$PWD
export OPENCODE_BIN="$root/.workshop/bin/opencode"
cp -r shared/applications/orders .workshop/direct-order
(cd .workshop/direct-order && bash "$root/integrations/opencode/direct.sh" | jq -r 'select(.type=="tool_use") | .part.tool')
```

**Example output**

```text
read
read
```

Path two · Keep provider authorization on a separate controller. From the repository root target lab08 with a fresh a.git workspace after Lab 03. Only the client and local adapter enter the workspace.

```bash
export AI_NAMESPACE=lab08-devspaces
bash integrations/opencode/setup.sh client < .workshop/bin/opencode
```

**Example output**

```text
e92f7128630d206bd32ae5a8e9adfed106b1c97082ffdc591e742ae6a396d34f  /tmp/ds07-bin/opencode
opencode v2.6.7
```

The controller needs the same source revision. WORKSHOP_MODEL_KEY refers to a mode 0600 assignment file with AIHUBMIX_API_KEY. The relay pins its HTTPS host and refuses redirects. Replace the SSH alias and checkout path below. Preconfigure an authorized oc session on the helper. Leave this channel running.

```bash
python3 integrations/opencode/relay.py .workshop/trace ssh -T workshop-helper 'cd /opt/workshop && bash integrations/opencode/setup.sh relay'
```

**Example output**

```text
{'ready': True}
```

In the web IDE tools terminal generate a proposal in a disposable copy. Then request the same edit in another copy and select Reject. Do not enable blanket approval.

```bash
cd /projects/a
python3 /tmp/workspace_client.py guided
```

**Example output**

```text
OpenCode / AIHubMix / gpt-6-luna / guided
read example-call-1 completed
read example-call-2 completed
patch example-call-3 completed
```

![OpenCode → /v1/chat/completions → read / patch](../../visuals/screens/generate.png)

System detail · OpenCode → /v1/chat/completions → read / patch

**Slide 62 · Scope a real model request**

![Scope a real model request](../../visuals/slides/en/62.jpg)

After starting the client below, enter `/models`, select AIHubMix → gpt-6-luna → Default and submit this prompt. Choose Reject at the edit request. Noninteractive `run` may reject automatically.

> Read Order.java and OrderTest.java by name only. Fix only the rounding rule in Order.java using patch. If rejected stop.

```bash
python3 /tmp/approval.py
```

**Example output**

```text
Permission required
Edit Order.java
Allow once    Always allow    Reject
```

Back on the helper verify both copies and trace the tool result. Client permissions do not replace platform egress controls and independent review.

```bash
bash integrations/opencode/review.sh rejected
```

**Example output**

```text
Unchanged
```

Check the rejected copy.

```bash
bash integrations/opencode/review.sh proposed
```

**Example output**

```text
-        return gross.setScale(2, RoundingMode.DOWN);
+        return gross.setScale(2, RoundingMode.HALF_UP);
PASS exercise diff; human and CI decisions remain separate
```

Keep only the one-line fix.

Only after review, accept the checked proposal in the tools terminal. Stop and retain the original for any unexpected change.

```bash
cd /projects/a && cmp OrderTest.java /tmp/ds07-guided/order/OrderTest.java && cp /tmp/ds07-guided/order/Order.java .
```

**Example output**

```text
(no output on success)
```

Compare the tests before copying the reviewed implementation.

```bash
git diff --stat
```

**Example output**

```text
Order.java | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
```

Allow only a one-line edit.

```bash
bash test.sh
```

**Example output · observed excerpt**

```text
PASS  129.99 + 0.015   expected 130.01   actual 130.01
PASS  89.99 + 0.014   expected 90.00   actual 90.00
PASS  -130 + -0.005   expected -130.01   actual -130.01
PASS  0.005 + 0.005   expected 0.01   actual 0.01
PASS  11.000 + 0   expected 11.00   actual 11.00
```

Commit only if every check passes.

```bash
git switch -c reviewed-order
```

**Example output**

```text
Switched to a new branch 'reviewed-order'
```

Use a new branch name.

```bash
git add Order.java && git -c user.name=Workshop -c user.email=review@example.invalid commit -m "Review rounding change"
```

**Example output**

```text
[reviewed-order 85abe27] Review rounding change
 1 file changed, 1 insertion(+), 1 deletion(-)
```

Use the actual commit.

Run trusted tests on the helper. Create the Task only once. Compare the returned revision. Stop the relay and revoke the credential. After setting the confirmed cluster UID, cleanup.sh stops the designated training workspace.

```bash
oc create -f lab-08-ai-assisted-development/ci.yaml
```

**Example output**

```text
task.tekton.dev/settlement-check created
```

Create once.

```bash
bash integrations/opencode/verify-ci.sh
```

**Example output**

```text
REJECT changed protected exercise file: OrderTest.java
PASS  -130 + -0.005   expected -130.01   actual -130.01
```

Verify revision and tests.

## Source files

[approval.py](approval.py) · [cleanup.sh](cleanup.sh) · [direct.json](direct.json) · [direct.sh](direct.sh) · [fetch.sh](fetch.sh) · [pod_http.py](pod_http.py) · [provider.py](provider.py) · [relay.py](relay.py) · [review.sh](review.sh) · [setup.sh](setup.sh) · [verify-ci.sh](verify-ci.sh) · [workspace_client.py](workspace_client.py)

[← 8.1 · Limit a proposed change](../../lab-08-ai-assisted-development/steps/01-limit-a-proposed-change/README.md) · [→ 8.2 · Reject and compare](../../lab-08-ai-assisted-development/steps/02-reject-and-compare/README.md)
