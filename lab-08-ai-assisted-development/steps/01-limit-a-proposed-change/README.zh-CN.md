# 8.1 · 限定候选修改

[Lab 08 · 审核 AI 修改](../../README.zh-CN.md) · [English](README.md) · [OpenShift Dev Spaces 实操课](../../../README.zh-CN.md)

开发者和独立审核人

![模型 → 审核人 → 独立测试](../../diagram-zh.svg)

在一次性副本中检查 OpenCode 策略。只用获批提供方和合成输入，要求只修改舍入方式。

```bash
git status --short && echo 'status checked'
```

**示例输出**

```text
status checked
```

干净副本只打印确认行。若还有文件路径，先检查本地更改。

```bash
sha256sum Order.java OrderTest.java
```

**示例输出 · 实测节选**

```text
a9a372dd4885b8f6aa33c2c3d989313cc4aad9f62d53b229640aeca6eb2f08cd  Order.java
e5e9302969ddf4ffd0a62d6bea34b0de51a80daca6fe9e04671bb57feb55ad8c  OrderTest.java
```

保存原始哈希值供拒绝后比较。

**课件第 61 页 · 给助手一份受限的订单副本**

![给助手一份受限的订单副本](../../../visuals/slides/zh/61.jpg)

## 成功标志

查看实际差异与写入确认。模型输出可能变化。

## 异常处理

若要求更多文件，先停止，明确指定两份允许的文件。

[← Lab 08 · 审核 AI 修改](../../README.zh-CN.md) · [→ 8.1a · 用 OpenCode 提交候选](../../../integrations/opencode/README.zh-CN.md)
