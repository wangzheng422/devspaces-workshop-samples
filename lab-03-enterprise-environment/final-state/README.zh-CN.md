# 最终状态 · Lab 03 · 统一企业工具

[← Lab 03 · 统一企业工具](../README.zh-CN.md) · [English](README.md)

## 预期检查

- 将 IMAGE_DIGEST 与镜像标签、CheCluster.spec.devEnvironments.defaultComponents[0].container.image 比对。外部镜像模式跳过构建。
- 如果工作区已停止，重新 Open。将 tools 的镜像 SHA-256 与构建输出比对，再检查 copilot --version。
- 比较平台与个人项目的 lab5-client-files、lab5-client-env、lab5-agent-release，再验证实际下载。
- B 为 team-owned。Raw 为 enterprise-template，生成 .lab5-template-verified。默认组件不会替换整份 Devfile。

## 历史观察 · 仅 V7

构建结果与工具容器哈希一致，三种软件下载均为 200。

## V8 实测

企业镜像运行哈希与构建结果相同，三个包管理器空缓存下载成功。团队镜像保留。未验证 Copilot 登录。

[让新工作区自动获得两个扩展](../steps/05-default-editor-extensions/README.zh-CN.md) · 管理员统一提供两个 VSIX。新用户无需点 Install，输入 dsorder 展开订单，改正无效币种。

[JSON](expected.json)

## 恢复

停止原会话，保留自己的分支。只按先前记录撤销本实验的改动。参阅[清理范围](../../environment/README.zh-CN.md)。
