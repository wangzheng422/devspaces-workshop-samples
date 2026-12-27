# Lab 08 · 审核 AI 修改

[OpenShift Dev Spaces 实操课](../README.zh-CN.md) · [English](README.md) · [← 控制团队访问](../lab-07-team-security/README.zh-CN.md) · [测算试点容量 →](../lab-09-capacity-planning/README.zh-CN.md)

开发者和独立审核人 · [Lab 04](../lab-04-java-development/README.zh-CN.md)

在一次性副本中检查 OpenCode 策略。只用获批提供方和合成输入，要求只修改舍入方式。

![本章在系统中的位置](overview-zh.svg)

[OpenCode](../integrations/opencode/README.zh-CN.md) · [OpenShell](../integrations/openshell/README.zh-CN.md)

## 按顺序操作

1. [限定候选修改](steps/01-limit-a-proposed-change/README.zh-CN.md) — 查看实际差异与写入确认。模型输出可能变化。

2. [拒绝并核对](steps/02-reject-and-compare/README.zh-CN.md) — 两个检查均无变化。拒绝一次请求不会撤销之前已接受的修改。

3. [在工作区外独立验证](steps/03-verify-outside-the-workspace/README.zh-CN.md) — 只接受教学用单行修复，篡改测试必须拒绝。审核通过才运行独立 TaskRun。

## 配套文件

- [ci-run.sh](ci-run.sh)
- [ci.yaml](ci.yaml)
- [managed-settings.json](managed-settings.json)
- [optional-sandbox.md](optional-sandbox.md)
- [permissions.json](permissions.json)
- [review.py](review.py)
- [sandbox-policy.yaml.in](sandbox-policy.yaml.in)

[核对最终状态](final-state/README.zh-CN.md)
