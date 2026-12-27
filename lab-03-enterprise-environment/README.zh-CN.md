# Lab 03 · 统一企业工具

[OpenShift Dev Spaces 实操课](../README.zh-CN.md) · [English](README.md) · [← 构造启动链接](../lab-02-factory-url/README.zh-CN.md) · [修复一分钱误差 →](../lab-04-java-development/README.zh-CN.md)

管理员和开发者 · [Lab 01](../lab-01-first-workspace/README.zh-CN.md)

保留普通仓库基线后先核对镜像仓库前提。管理员在仓库根目录执行，打开 Pipelines → PipelineRuns 和构建日志。

![本章在系统中的位置](overview-zh.svg)

## 按顺序操作

- [3.1 · 构建与发布工具](steps/01-build-and-publish-tools/README.zh-CN.md) — 从构建项目导入 run.yaml，核对 pipeline、基础镜像和输出目标。基础索引与架构子镜像分别核对。

- [3.2 · 授权工具镜像](steps/02-authorize-the-tools-image/README.zh-CN.md) — 新账号导入相同仓库，对比提交和镜像。这个结果只验证工具安装，不证明 Copilot 登录。

- [3.3 · 检查共享配置](steps/03-check-shared-settings/README.zh-CN.md) — 核对挂载路径和配置变量。三个客户端用独立缓存下载合成依赖。

- [3.4 · 比较项目例外](steps/04-check-repository-exceptions/README.zh-CN.md) — 团队镜像与共享文件可以同时生效。Raw 是主动选择入口，不能据此推断管理员可以覆盖整个 Devfile。

- [3.5 · 个人安装与团队预装](steps/05-default-editor-extensions/README.zh-CN.md) — 仅在一次性账号卸载该成员。重新安装后同一用户应恢复到 6/6。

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

## 团队扩展配套文件

- [Containerfile.inc](ecosystem/Containerfile.inc)
- [catalog.py](ecosystem/catalog.py)
- [check.py](ecosystem/check.py)
- [config.py](ecosystem/config.py)
- [extensions.lock.json](ecosystem/extensions.lock.json)
- [fetch.py](ecosystem/fetch.py)
- [members.py](ecosystem/members.py)
- [restricted.yaml](ecosystem/restricted.yaml)
