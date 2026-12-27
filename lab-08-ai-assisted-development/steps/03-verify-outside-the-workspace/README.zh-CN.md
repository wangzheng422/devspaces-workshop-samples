# 8.3 · 在工作区外独立验证

[Lab 08 · 审核 AI 修改](../../README.zh-CN.md) · [English](README.md) · [OpenShift Dev Spaces 实操课](../../../README.zh-CN.md)

开发者和独立审核人

![模型 → 审核人 → 独立测试](../../diagram-zh.svg)

在审核机使用另一份受信任的教材仓库，CANDIDATE 指向审核后的独立项目。先审查差异。

若已在 8.1a 完成受控提交与 CI，请直接核对那里返回的提交号和本节验收标准，不重复创建 Task。下列操作适用于在独立检出目录复核候选的路径。

![核对单行修改 → 运行原测试 → 提交](../../../visuals/screens/commit.png)

实机局部 · 核对单行修改 → 运行原测试 → 提交

**课件第 64 页 · 审核人决定是否提交**

![审核人决定是否提交](../../../visuals/slides/zh/64.jpg)

```bash
python3 lab-08-ai-assisted-development/review.py "$CANDIDATE"
```

**示例输出 · 实测节选**

```text
-        return gross.setScale(2, RoundingMode.DOWN);
+        return gross.setScale(2, RoundingMode.HALF_UP);
PASS exercise diff; human and CI decisions remain separate
```

意外差异必须停下。

专用集群的审核人确认候选修改已经提交且工作树干净。对照管理机的镜像记录和集群身份。首次创建独立 Task，之后只执行最后一行。对比输出的提交、五条 PASS 和 TaskRun 结果。

```bash
git -C "$CANDIDATE" status --short
```

**示例输出**

```text
（正常静默）
```

有输出先停止。

```bash
git -C "$CANDIDATE" rev-parse HEAD
```

**示例输出**

```text
d376952b6bd9032bc54967fd493c80fbc9d988d0
```

保存待审提交号。

工作树干净时只显示提交号。

```bash
oc whoami --show-server
```

**示例输出**

```text
https://api.ws.example.invalid:6443
```

```bash
IMAGE=$(jq -er .image .workshop/resources.json)
printf '%s\n' "$IMAGE"
```

**示例输出**

```text
image-registry.openshift-image-registry.svc:5000/ds-workshop-lab5/enterprise-udi@sha256:4e5a36057ffb9f0ae553a3cbc81fc043c74b8c6839dd892d933c6612d482dfe9
```

```bash
oc create -f lab-08-ai-assisted-development/ci.yaml
```

**示例输出 · 实测节选**

```text
task.tekton.dev/settlement-check created
```

只创建一次。

```bash
bash lab-08-ai-assisted-development/ci-run.sh "$CANDIDATE" "$IMAGE"
```

**示例输出 · 实测节选**

```text
PASS  129.99 + 0.015   expected 130.01   actual 130.01
PASS  89.99 + 0.014   expected 90.00   actual 90.00
PASS  -130 + -0.005   expected -130.01   actual -130.01
PASS  0.005 + 0.005   expected 0.01   actual 0.01
PASS  11.000 + 0   expected 11.00   actual 11.00
Verified d376952b6bd9032bc54967fd493c80fbc9d988d0 via verify-d376952b6b-1798358613
```

核对提交与五个结果。

**课件第 65 页 · 独立流水线使用可信测试**

![独立流水线使用可信测试](../../../visuals/slides/zh/65.jpg)

## 成功标志

只接受教学用单行修复，篡改测试必须拒绝。审核通过才运行独立 TaskRun。

## 异常处理

可选沙箱仅接收选定文件，不监管整个工作区。

[← 8.2 · 拒绝并核对](../02-reject-and-compare/README.zh-CN.md) · [→ 8.4 · 独立沙箱验证（选修）](../../../integrations/openshell/README.zh-CN.md)
