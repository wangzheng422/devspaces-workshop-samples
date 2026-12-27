# 最终状态 · Lab 04 · 修复一分钱误差

[← Lab 04 · 修复一分钱误差](../README.zh-CN.md) · [English](README.md)

## 预期检查

- 预期两项失败。第一项销售和第三项退款都相差一分钱。
- 五项通过，Posted 为 130.01 和 -130.01。保留原始测试，Ctrl+C 结束服务。
- JUnit 共五项，修复前两项失败，修复后全部通过。

[JSON](expected.json)

## 恢复

停止原会话，保留自己的分支。只按先前记录撤销本实验的改动。参阅[清理范围](../../environment/README.zh-CN.md)。
