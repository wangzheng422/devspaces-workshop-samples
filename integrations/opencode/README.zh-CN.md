# 先限制任务，再审核助手修改

[英文](README.md) · [Workshop](../../README.zh-CN.md) · [Lab 08](../../lab-08-ai-assisted-development/README.zh-CN.md)

路径一 · 在隔离的合成仓库副本里使用标准 Provider。只允许访问获批服务。使用有权调用的模型，自备授权并承担实际用量。

```bash
bash integrations/opencode/fetch.sh
```

**示例输出 · 格式示例，按实际结果核对**

```text
code.tgz: OK
opencode v2.6.7
```

在仓库根目录先准备单独副本。WORKSHOP_KEY_FILE 指向 Git 外自己的 0600 文件，只含一行密钥。不要把凭据写在命令、源码或录屏中。direct.json 指定兼容端点与模型，默认使用 AIHubMix。

```bash
root=$PWD
export OPENCODE_BIN="$root/.workshop/bin/opencode"
cp -r shared/applications/orders .workshop/direct-order
(cd .workshop/direct-order && bash "$root/integrations/opencode/direct.sh" | jq -r 'select(.type=="tool_use") | .part.tool')
```

**示例输出 · 格式示例，按实际结果核对**

```text
read
read
```

路径二 · 工作区仅运行本地适配器和客户端，模型授权留在独立控制端。以下操作由专用课堂管理员在仓库根目录执行，lab08 在 Lab 03 后打开普通 a.git，必须是干净副本。

```bash
export AI_NAMESPACE=lab08-devspaces
bash integrations/opencode/setup.sh client < .workshop/bin/opencode
```

**示例输出 · 格式示例，按实际结果核对**

```text
e92f7128630d206bd32ae5a8e9adfed106b1c97082ffdc591e742ae6a396d34f  /tmp/ds07-bin/opencode
opencode v2.6.7
```

控制端需要同版本的源码。WORKSHOP_MODEL_KEY 指向 0600 文件，内含单项 AIHUBMIX_API_KEY 赋值。转发器仅访问固定 HTTPS 域名，不允许重定向。按现场替换 SSH 别名及远端 checkout 路径并预置受保护的 oc 会话。保持通道打开。

```bash
python3 integrations/opencode/relay.py .workshop/trace ssh -T workshop-helper 'cd /opt/workshop && bash integrations/opencode/setup.sh relay'
```

**示例输出 · 格式示例，按实际结果核对**

```text
{'ready': True}
```

在 Web IDE 的工具终端运行。先让助手仅在一次性副本写候选，再在另一个副本选择 Reject。不得使用自动批准所有写入的选项。

```bash
cd /projects/a
python3 /tmp/workspace_client.py guided
```

**示例输出 · 格式示例，按实际结果核对**

```text
OpenCode / AIHubMix / gpt-6-luna / guided
read example-call-1 completed
read example-call-2 completed
patch example-call-3 completed
```

运行下面的命令后，在交互终端输入 `/models`，选择 AIHubMix → gpt-6-luna → Default，再发送下面的提示词。修改请求出现时选择 Reject。非交互 `run` 可能自动拒绝，不能当成人工审核。

> Read Order.java and OrderTest.java by name only. Fix only the rounding rule in Order.java using patch. If rejected stop.

```bash
python3 /tmp/approval.py
```

**示例输出 · 格式示例，按实际结果核对**

```text
Permission required
Edit Order.java
Allow once    Always allow    Reject
```

回到管理机，分别核对拒绝副本和提案，检查工具回传。命令行权限是客户端配置，独立的网络策略和审核仍然必要。

```bash
bash integrations/opencode/review.sh rejected
bash integrations/opencode/review.sh proposed
```

**示例输出 · 格式示例，按实际结果核对**

```text
Unchanged
-        return gross.setScale(2, RoundingMode.DOWN);
+        return gross.setScale(2, RoundingMode.HALF_UP);
PASS exercise diff; human and CI decisions remain separate
```

审核通过后，开发者在工具终端接受已核过的修改。若方案有别于预期，保留原件并停止。

```bash
cd /projects/a
cmp OrderTest.java /tmp/ds07-guided/order/OrderTest.java && cp /tmp/ds07-guided/order/Order.java .
bash test.sh && git switch -c reviewed-order && git add Order.java && git commit -m "Review rounding change"
```

**示例输出 · 格式示例，按实际结果核对**

```text
PASS  129.99 + 0.015   expected 130.01   actual 130.01
Switched to a new branch 'reviewed-order'
```

在管理机用原始测试验证，Task 仅首次创建。核对实际提交和返回值一致。停止转发器，撤销提供方密钥。设置已核对的 CONFIRM_CLUSTER_UID 后 cleanup.sh 可停止指定练习账号的工作区。

```bash
oc create -f lab-08-ai-assisted-development/ci.yaml
bash integrations/opencode/verify-ci.sh
```

**示例输出 · 格式示例，按实际结果核对**

```text
task.tekton.dev/settlement-check created
REJECT changed protected exercise file: OrderTest.java
PASS  -130 + -0.005   expected -130.01   actual -130.01
```

## 可检查的源文件

[approval.py](approval.py) · [cleanup.sh](cleanup.sh) · [direct.json](direct.json) · [direct.sh](direct.sh) · [fetch.sh](fetch.sh) · [pod_http.py](pod_http.py) · [provider.py](provider.py) · [relay.py](relay.py) · [review.sh](review.sh) · [setup.sh](setup.sh) · [verify-ci.sh](verify-ci.sh) · [workspace_client.py](workspace_client.py)
