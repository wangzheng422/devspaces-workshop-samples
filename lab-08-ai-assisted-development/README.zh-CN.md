# Lab 08 · 审核 AI 修改

[OpenShift Dev Spaces 实操课](../README.zh-CN.md) · [English](README.md) · [← 控制团队访问](../lab-07-team-security/README.zh-CN.md) · [测算试点容量 →](../lab-09-capacity-planning/README.zh-CN.md)

开发者和独立审核人 · [Lab 04](../lab-04-java-development/README.zh-CN.md)

在一次性副本中检查 OpenCode 策略。只用获批提供方和合成输入，要求只修改舍入方式。

![本章在系统中的位置](overview-zh.svg)

## 按顺序操作

- [8.1 · 限定候选修改](steps/01-limit-a-proposed-change/README.zh-CN.md) — 仅允许读取实现和测试。把 Order.java 的修改设为询问，保留原始文件。

- [8.1a · 用 OpenCode 提交候选](../integrations/opencode/README.zh-CN.md) — 在独立副本生成修改。关联实际模型调用、工具返回和差异。不要把密钥放进工作区。

- [8.2 · 拒绝并核对](steps/02-reject-and-compare/README.zh-CN.md) — 在另一份原始副本选择 Reject。逐文件比较内容，确认没有写入。

- [8.3 · 在工作区外独立验证](steps/03-verify-outside-the-workspace/README.zh-CN.md) — 审核仅涉及舍入方式的一行差异。比对测试文件，运行测试并记录审核后的提交号。

- [8.4 · 独立沙箱验证（选修）](../integrations/openshell/README.zh-CN.md) — 助手仍在工作区。脚本只交接指定文件，外部监督器记录访问。整个工作区托管仅为未来选项。

## 配套文件

- [ci-run.sh](ci-run.sh)
- [ci.yaml](ci.yaml)
- [managed-settings.json](managed-settings.json)
- [optional-sandbox.md](optional-sandbox.md)
- [permissions.json](permissions.json)
- [review.py](review.py)
- [sandbox-policy.yaml.in](sandbox-policy.yaml.in)

[核对最终状态](final-state/README.zh-CN.md)
