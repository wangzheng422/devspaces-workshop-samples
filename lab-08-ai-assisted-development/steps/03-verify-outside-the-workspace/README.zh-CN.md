# 8.3 · 在工作区外独立验证

[Lab 08 · 审核 AI 修改](../../README.zh-CN.md) · [English](README.md) · [OpenShift Dev Spaces 实操课](../../../README.zh-CN.md)

开发者和独立审核人

![模型 → 审核人 → 独立测试](../../diagram-zh.svg)

在审核机使用另一份受信任的教材仓库，CANDIDATE 指向审核后的独立项目。先审查差异。

```bash
python3 lab-08-ai-assisted-development/review.py "$CANDIDATE"
```

**示例输出 · V8 实测节选**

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

专用集群的审核人确认候选修改已经提交且工作树干净。对照管理机的镜像记录和集群身份。首次创建独立 Task，之后只执行最后一行。对比输出的提交、五条 PASS 和 TaskRun 结果。

```bash
git -C "$CANDIDATE" status --short
git -C "$CANDIDATE" rev-parse HEAD
```

**示例输出**

```text
c4522163b5d25663164c9e194663ca91d420f23e
```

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
image-registry.openshift-image-registry.svc:5000/ds-workshop-lab5/enterprise-udi@sha256:7c5ee8733810e808657ed6f008ff8697aa9534e65fc467e1ec986077733e0d58
```

```bash
oc create -f lab-08-ai-assisted-development/ci.yaml
```

**示例输出 · V8 实测节选**

```text
task.tekton.dev/settlement-check created
```

```bash
bash lab-08-ai-assisted-development/ci-run.sh "$CANDIDATE" "$IMAGE"
```

**示例输出 · V8 实测节选**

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

## 成功标志

只接受教学用单行修复，篡改测试必须拒绝。审核通过才运行独立 TaskRun。

## 异常处理

可选沙箱仅接收选定文件，不监管整个工作区。

[拒绝并核对](../02-reject-and-compare/README.zh-CN.md) · [最终状态](../../final-state/README.zh-CN.md)
