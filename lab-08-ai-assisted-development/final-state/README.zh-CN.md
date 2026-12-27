# 最终状态 · Lab 08 · 审核 AI 修改

[← Lab 08 · 审核 AI 修改](../README.zh-CN.md) · [English](README.md)

## 预期检查

- 查看实际差异与写入确认。模型输出可能变化。
- 两个检查均无变化。拒绝一次请求不会撤销之前已接受的修改。
- 只接受教学用单行修复，篡改测试必须拒绝。审核通过才运行独立 TaskRun。

[JSON](expected.json)

## 恢复

停止原会话，保留自己的分支。只按先前记录撤销本实验的改动。参阅[清理范围](../../environment/README.zh-CN.md)。
