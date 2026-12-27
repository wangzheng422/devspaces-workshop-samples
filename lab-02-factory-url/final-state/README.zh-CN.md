# 最终状态 · Lab 02 · 构造启动链接

[← Lab 02 · 构造启动链接](../README.zh-CN.md) · [English](README.md)

## 预期检查

- Python 样例输出 Workshop Python: 42。比较 metadata.uid。继续原工作请点 Open。
- 同一 HEAD 选中 nodejs，输出 Workshop Node.js: 42。比较容器 env 与命令 commandLine。
- 核对 storage-type、实际 limits 和 imageID。此前 2000m、4Gi 声明在工具容器变成 2500m、5Gi。

## 历史观察 · 仅 V7

无 new 的重复链接曾生成新 UID。remotes 检出失败。

## V8 实测

同一固定提交的 Python 和 Node.js 均输出 42，变量和命令不同。new 生成新 UID。默认挂载个人卷，ephemeral 无持久卷。自建 Git 未观察到相同路径选择行为。高级参数保留为历史资料。

[JSON](expected.json)

## 恢复

停止原会话，保留自己的分支。只按先前记录撤销本实验的改动。参阅[清理范围](../../environment/README.zh-CN.md)。
