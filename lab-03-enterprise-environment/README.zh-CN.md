# Lab 03 · 统一企业工具

[OpenShift Dev Spaces 实操课](../README.zh-CN.md) · [English](README.md) · [← 构造启动链接](../lab-02-factory-url/README.zh-CN.md) · [修复一分钱误差 →](../lab-04-java-development/README.zh-CN.md)

管理员和开发者 · [Lab 01](../lab-01-first-workspace/README.zh-CN.md)

保留普通仓库基线后先核对镜像仓库前提。管理员在仓库根目录执行，打开 Pipelines → PipelineRuns 和构建日志。

![本章在系统中的位置](overview-zh.svg)

## 按顺序操作

1. [构建与发布工具](steps/01-build-and-publish-tools/README.zh-CN.md) — 将 IMAGE_DIGEST 与镜像标签、CheCluster.spec.devEnvironments.defaultComponents[0].container.image 比对。外部镜像模式跳过构建。

2. [授权工具镜像](steps/02-authorize-the-tools-image/README.zh-CN.md) — 如果工作区已停止，重新 Open。将 tools 的镜像 SHA-256 与构建输出比对，再检查 copilot --version。

3. [检查共享配置](steps/03-check-shared-settings/README.zh-CN.md) — 比较平台与个人项目的 lab5-client-files、lab5-client-env、lab5-agent-release，再验证实际下载。

4. [比较项目例外](steps/04-check-repository-exceptions/README.zh-CN.md) — B 为 team-owned。Raw 为 enterprise-template，生成 .lab5-template-verified。默认组件不会替换整份 Devfile。

5. [让新工作区自动获得两个扩展](steps/05-default-editor-extensions/README.zh-CN.md) — 管理员统一提供两个 VSIX。新用户无需点 Install，输入 dsorder 展开订单，改正无效币种。

## 配套文件

- [config/agent-release-patch.yaml](config/agent-release-patch.yaml)
- [config/client-files.yaml](config/client-files.yaml)
- [config/default-components.yaml.in](config/default-components.yaml.in)
- [git-fixtures/enterprise.devfile.yaml.in](git-fixtures/enterprise.devfile.yaml.in)
- [git-fixtures/render.py](git-fixtures/render.py)
- [git-fixtures/server.yaml.in](git-fixtures/server.yaml.in)
- [git-fixtures/team.devfile.yaml](git-fixtures/team.devfile.yaml)
- [image/Containerfile](image/Containerfile)
- [image/managed-settings.json](image/managed-settings.json)
- [image/pipeline.yaml](image/pipeline.yaml)
- [image/pipelinerun.yaml](image/pipelinerun.yaml)
- [image/reader.yaml](image/reader.yaml)

[核对最终状态](final-state/README.zh-CN.md)
