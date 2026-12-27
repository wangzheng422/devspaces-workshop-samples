# 8.1a · 用 OpenCode 提交候选

[英文](README.md) · [Workshop](../../README.zh-CN.md) · [Lab 08](../../lab-08-ai-assisted-development/README.zh-CN.md)

沿用 8.1 的未修改订单。工作区演示走路径二。路径一仅验证直接连接。无获批服务时跳过在线请求，用人工候选继续 8.3，不能宣称已验证 AI。

路径一 · 在隔离的合成仓库副本里使用标准 Provider。只允许访问获批服务。使用有权调用的模型，自备授权并承担实际用量。

```bash
bash integrations/opencode/fetch.sh
```

**示例输出**

```text
code.tgz: OK
opencode v2.6.7
```

在仓库根目录先准备单独副本。WORKSHOP_KEY_FILE 指向 Git 外自己的 0600 文件，只含一行密钥。不要把凭据写在命令、源码或截图中。direct.json 指定兼容端点与模型，默认使用 AIHubMix。

```bash
root=$PWD
export OPENCODE_BIN="$root/.workshop/bin/opencode"
cp -r shared/applications/orders .workshop/direct-order
(cd .workshop/direct-order && bash "$root/integrations/opencode/direct.sh" | jq -r 'select(.type=="tool_use") | .part.tool')
```

**示例输出**

```text
read
read
```

路径二 · 工作区仅运行本地适配器和客户端，模型授权留在独立控制端。以下操作由专用课堂管理员在仓库根目录执行，lab08 在 Lab 03 后打开普通 a.git，必须是干净副本。

```bash
export AI_NAMESPACE=lab08-devspaces
bash integrations/opencode/setup.sh client < .workshop/bin/opencode
```

**示例输出**

```text
e92f7128630d206bd32ae5a8e9adfed106b1c97082ffdc591e742ae6a396d34f  /tmp/ds07-bin/opencode
opencode v2.6.7
```

控制端需要同版本的源码。WORKSHOP_MODEL_KEY 指向 0600 文件，内含单项 AIHUBMIX_API_KEY 赋值。转发器仅访问固定 HTTPS 域名，不允许重定向。按现场替换 SSH 别名及远端 checkout 路径并预置受保护的 oc 会话。保持通道打开。

```bash
python3 integrations/opencode/relay.py .workshop/trace ssh -T workshop-helper 'cd /opt/workshop && bash integrations/opencode/setup.sh relay'
```

**示例输出**

```text
{'ready': True}
```

在 Web IDE 的工具终端运行。先让助手仅在一次性副本写候选，再在另一个副本选择 Reject。不得使用自动批准所有写入的选项。

```bash
cd /projects/a
python3 /tmp/workspace_client.py guided
```

**示例输出**

```text
OpenCode / AIHubMix / gpt-6-luna / guided
read example-call-1 completed
read example-call-2 completed
patch example-call-3 completed
```

![OpenCode → /v1/chat/completions → read / patch](../../visuals/screens/generate.png)

实机局部 · OpenCode → /v1/chat/completions → read / patch

**课件第 62 页 · 让模型只处理合成副本**

![让模型只处理合成副本](../../visuals/slides/zh/62.jpg)

运行下面的命令后，在交互终端输入 `/models`，选择 AIHubMix → gpt-6-luna → Default，再发送下面的提示词。修改请求出现时选择 Reject。非交互 `run` 可能自动拒绝，不能当成人工审核。

> Read Order.java and OrderTest.java by name only. Fix only the rounding rule in Order.java using patch. If rejected stop.

```bash
python3 /tmp/approval.py
```

**示例输出**

```text
Permission required
Edit Order.java
Allow once    Always allow    Reject
```

回到管理机，分别核对拒绝副本和提案，检查工具回传。命令行权限是客户端配置，独立的网络策略和审核仍然必要。

```bash
bash integrations/opencode/review.sh rejected
```

**示例输出**

```text
Unchanged
```

核对拒绝的副本。

```bash
bash integrations/opencode/review.sh proposed
```

**示例输出**

```text
-        return gross.setScale(2, RoundingMode.DOWN);
+        return gross.setScale(2, RoundingMode.HALF_UP);
PASS exercise diff; human and CI decisions remain separate
```

仅保留单行修改。

审核通过后，开发者在工具终端接受已核过的修改。若方案有别于预期，保留原件并停止。

```bash
cd /projects/a && cmp OrderTest.java /tmp/ds07-guided/order/OrderTest.java && cp /tmp/ds07-guided/order/Order.java .
```

**示例输出**

```text
（正常静默）
```

先比较测试文件，再复制审过的实现。

```bash
git diff --stat
```

**示例输出**

```text
Order.java | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
```

仅允许一行修改。

```bash
bash test.sh
```

**示例输出 · 实测节选**

```text
PASS  129.99 + 0.015   expected 130.01   actual 130.01
PASS  89.99 + 0.014   expected 90.00   actual 90.00
PASS  -130 + -0.005   expected -130.01   actual -130.01
PASS  0.005 + 0.005   expected 0.01   actual 0.01
PASS  11.000 + 0   expected 11.00   actual 11.00
```

全部通过后才能提交。

```bash
git switch -c reviewed-order
```

**示例输出**

```text
Switched to a new branch 'reviewed-order'
```

用未占用的分支名。

```bash
git add Order.java && git -c user.name=Workshop -c user.email=review@example.invalid commit -m "Review rounding change"
```

**示例输出**

```text
[reviewed-order 85abe27] Review rounding change
 1 file changed, 1 insertion(+), 1 deletion(-)
```

提交号以现场为准。

在管理机用原始测试验证，Task 仅首次创建。核对实际提交和返回值一致。停止转发器，撤销提供方密钥。设置已核对的 CONFIRM_CLUSTER_UID 后 cleanup.sh 可停止指定练习账号的工作区。

```bash
oc create -f lab-08-ai-assisted-development/ci.yaml
```

**示例输出**

```text
task.tekton.dev/settlement-check created
```

只创建一次。

```bash
bash integrations/opencode/verify-ci.sh
```

**示例输出**

```text
REJECT changed protected exercise file: OrderTest.java
PASS  -130 + -0.005   expected -130.01   actual -130.01
```

核对任务提交和测试结果。

## 可检查的源文件

[approval.py](approval.py) · [cleanup.sh](cleanup.sh) · [direct.json](direct.json) · [direct.sh](direct.sh) · [fetch.sh](fetch.sh) · [pod_http.py](pod_http.py) · [provider.py](provider.py) · [relay.py](relay.py) · [review.sh](review.sh) · [setup.sh](setup.sh) · [verify-ci.sh](verify-ci.sh) · [workspace_client.py](workspace_client.py)

[← 8.1 · 限定候选修改](../../lab-08-ai-assisted-development/steps/01-limit-a-proposed-change/README.zh-CN.md) · [→ 8.2 · 拒绝并核对](../../lab-08-ai-assisted-development/steps/02-reject-and-compare/README.zh-CN.md)
