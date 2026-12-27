# Scope the task and review the proposal

[中文](README.zh-CN.md) · [Workshop](../../README.md) · [Lab 08](../../lab-08-ai-assisted-development/README.md)

Path one · Standard provider in an isolated copy of the synthetic exercise. Use your own authorization for an approved endpoint and account for model charges.

```bash
bash integrations/opencode/fetch.sh
```

**Example output · illustrative, check your own result**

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

**Example output · illustrative, check your own result**

```text
read
read
```

Path two · Keep provider authorization on a separate controller. From the repository root target lab08 with a fresh a.git workspace after Lab 03. Only the client and local adapter enter the workspace.

```bash
export AI_NAMESPACE=lab08-devspaces
bash integrations/opencode/setup.sh client < .workshop/bin/opencode
```

**Example output · illustrative, check your own result**

```text
e92f7128630d206bd32ae5a8e9adfed106b1c97082ffdc591e742ae6a396d34f  /tmp/ds07-bin/opencode
opencode v2.6.7
```

The controller needs the same source revision. WORKSHOP_MODEL_KEY refers to a mode 0600 assignment file with AIHUBMIX_API_KEY. The relay pins its HTTPS host and refuses redirects. Replace the SSH alias and checkout path below. Preconfigure an authorized oc session on the helper. Leave this channel running.

```bash
python3 integrations/opencode/relay.py .workshop/trace ssh -T workshop-helper 'cd /opt/workshop && bash integrations/opencode/setup.sh relay'
```

**Example output · illustrative, check your own result**

```text
{'ready': True}
```

In the web IDE tools terminal generate a proposal in a disposable copy. Then request the same edit in another copy and select Reject. Do not enable blanket approval.

```bash
cd /projects/a
python3 /tmp/workspace_client.py guided
```

**Example output · illustrative, check your own result**

```text
OpenCode / AIHubMix / gpt-6-luna / guided
read example-call-1 completed
read example-call-2 completed
patch example-call-3 completed
```

After starting the client below, enter `/models`, select AIHubMix → gpt-6-luna → Default and submit this prompt. Choose Reject at the edit request. Noninteractive `run` may reject automatically.

> Read Order.java and OrderTest.java by name only. Fix only the rounding rule in Order.java using patch. If rejected stop.

```bash
python3 /tmp/approval.py
```

**Example output · illustrative, check your own result**

```text
Permission required
Edit Order.java
Allow once    Always allow    Reject
```

Back on the helper verify both copies and trace the tool result. Client permissions do not replace platform egress controls and independent review.

```bash
bash integrations/opencode/review.sh rejected
bash integrations/opencode/review.sh proposed
```

**Example output · illustrative, check your own result**

```text
Unchanged
-        return gross.setScale(2, RoundingMode.DOWN);
+        return gross.setScale(2, RoundingMode.HALF_UP);
PASS exercise diff; human and CI decisions remain separate
```

Only after review, accept the checked proposal in the tools terminal. Stop and retain the original for any unexpected change.

```bash
cd /projects/a
cmp OrderTest.java /tmp/ds07-guided/order/OrderTest.java && cp /tmp/ds07-guided/order/Order.java .
bash test.sh && git switch -c reviewed-order && git add Order.java && git commit -m "Review rounding change"
```

**Example output · illustrative, check your own result**

```text
PASS  129.99 + 0.015   expected 130.01   actual 130.01
Switched to a new branch 'reviewed-order'
```

Run trusted tests on the helper. Create the Task only once. Compare the returned revision. Stop the relay and revoke the credential. After setting the confirmed cluster UID, cleanup.sh stops the designated training workspace.

```bash
oc create -f lab-08-ai-assisted-development/ci.yaml
bash integrations/opencode/verify-ci.sh
```

**Example output · illustrative, check your own result**

```text
task.tekton.dev/settlement-check created
REJECT changed protected exercise file: OrderTest.java
PASS  -130 + -0.005   expected -130.01   actual -130.01
```

## Source files

[approval.py](approval.py) · [cleanup.sh](cleanup.sh) · [direct.json](direct.json) · [direct.sh](direct.sh) · [fetch.sh](fetch.sh) · [pod_http.py](pod_http.py) · [provider.py](provider.py) · [relay.py](relay.py) · [review.sh](review.sh) · [setup.sh](setup.sh) · [verify-ci.sh](verify-ci.sh) · [workspace_client.py](workspace_client.py)
