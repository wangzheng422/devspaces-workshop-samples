# Lab 1 · 最终配置

## 本轮补采

00:07 存储；00:28 Devfile 路径；01:10 复用；01:20 资源；01:30 remotes；01:43 Raw 编辑器；01:47 OpenCode。

[配置与实机回读清单](live-replay/README.md)

现行入口使用公开 Git 和 Raw Devfile。成片先展示存储；本手册把 Python、Node.js 和复用对照放到前面。

打开 [生成的 Factory URL](live-replay/factory-urls.tsv)。核对工作区 YAML 中的 UID 与 Git HEAD。

关键配置和原生输出按场景列在补采清单中。以下是早先保存的配置及证据。

<!-- replay-index-end -->

依据 Demo 01 的 Workshop 实测留档整理。各文件的来源和类别见 [来源索引](SOURCE-INDEX.json)。

另收录各场景已捕获的 DevWorkspace API 快照，以及实际 PVC 和资源字段。部分场景的 Pod、PVC、Route 没有独立完整对象。

公开版用示例地址替换实验环境地址，配置信息按对应场景阅读。

配置源码用于复现。保留的失败场景输入用于故障演示。实机回读用于检查生效结果。

## 配置源码

- [ai-tool-registry.yaml](source/ai-tool-registry.yaml) · committed configuration source
- [samples.lock.json](source/samples.lock.json) · pinned public fixture inputs

## 实机取证

- [api/workshop-v3-python-workspaces.json](observed/api/workshop-v3-python-workspaces.json) · scoped API object snapshot
- [api/workshop-v3-python-new-workspaces.json](observed/api/workshop-v3-python-new-workspaces.json) · scoped API object snapshot
- [api/workshop-v3-nodejs-workspaces.json](observed/api/workshop-v3-nodejs-workspaces.json) · scoped API object snapshot
- [api/workshop-v3-temporary-workspaces.json](observed/api/workshop-v3-temporary-workspaces.json) · scoped API object snapshot
- [api/workshop-v3-resources-workspaces.json](observed/api/workshop-v3-resources-workspaces.json) · scoped API object snapshot
- [api/workshop-v3-opencode-workspaces.json](observed/api/workshop-v3-opencode-workspaces.json) · scoped API object snapshot
- [api/workshop-v3-remotes-workspaces.json](observed/api/workshop-v3-remotes-workspaces.json) · scoped API object snapshot
- [api/workshop-v3-raw-editor-workspaces.json](observed/api/workshop-v3-raw-editor-workspaces.json) · scoped API object snapshot
- [config-to-result/lab1/lab1-default-phase.stdout.txt](observed/config-to-result/lab1/lab1-default-phase.stdout.txt) · native runtime readback
- [config-to-result/lab1/lab1-default-phase.command.txt](observed/config-to-result/lab1/lab1-default-phase.command.txt) · command for the adjacent readback
- [config-to-result/lab1/lab1-default-pvc.stdout.txt](observed/config-to-result/lab1/lab1-default-pvc.stdout.txt) · native runtime readback
- [config-to-result/lab1/lab1-default-pvc.command.txt](observed/config-to-result/lab1/lab1-default-pvc.command.txt) · command for the adjacent readback
- [config-to-result/lab1/lab1-default-storage.stdout.txt](observed/config-to-result/lab1/lab1-default-storage.stdout.txt) · native runtime readback
- [config-to-result/lab1/lab1-default-storage.command.txt](observed/config-to-result/lab1/lab1-default-storage.command.txt) · command for the adjacent readback
- [config-to-result/lab1/lab1-nodejs-result.stdout.txt](observed/config-to-result/lab1/lab1-nodejs-result.stdout.txt) · native runtime readback
- [config-to-result/lab1/lab1-nodejs-result.command.txt](observed/config-to-result/lab1/lab1-nodejs-result.command.txt) · command for the adjacent readback
- [config-to-result/lab1/lab1-nodejs-uid.stdout.txt](observed/config-to-result/lab1/lab1-nodejs-uid.stdout.txt) · native runtime readback
- [config-to-result/lab1/lab1-nodejs-uid.command.txt](observed/config-to-result/lab1/lab1-nodejs-uid.command.txt) · command for the adjacent readback
- [config-to-result/lab1/lab1-opencode-version.stdout.txt](observed/config-to-result/lab1/lab1-opencode-version.stdout.txt) · native runtime readback
- [config-to-result/lab1/lab1-opencode-version.command.txt](observed/config-to-result/lab1/lab1-opencode-version.command.txt) · command for the adjacent readback
- [config-to-result/lab1/lab1-python-new-uid.stdout.txt](observed/config-to-result/lab1/lab1-python-new-uid.stdout.txt) · native runtime readback
- [config-to-result/lab1/lab1-python-new-uid.command.txt](observed/config-to-result/lab1/lab1-python-new-uid.command.txt) · command for the adjacent readback
- [config-to-result/lab1/lab1-python-result.stdout.txt](observed/config-to-result/lab1/lab1-python-result.stdout.txt) · native runtime readback
- [config-to-result/lab1/lab1-python-result.command.txt](observed/config-to-result/lab1/lab1-python-result.command.txt) · command for the adjacent readback
- [config-to-result/lab1/lab1-python-reuse-uid.stdout.txt](observed/config-to-result/lab1/lab1-python-reuse-uid.stdout.txt) · native runtime readback
- [config-to-result/lab1/lab1-python-reuse-uid.command.txt](observed/config-to-result/lab1/lab1-python-reuse-uid.command.txt) · command for the adjacent readback
- [config-to-result/lab1/lab1-python-uid.stdout.txt](observed/config-to-result/lab1/lab1-python-uid.stdout.txt) · native runtime readback
- [config-to-result/lab1/lab1-python-uid.command.txt](observed/config-to-result/lab1/lab1-python-uid.command.txt) · command for the adjacent readback
- [config-to-result/lab1/lab1-remotes-three-remotes.stdout.txt](observed/config-to-result/lab1/lab1-remotes-three-remotes.stdout.txt) · native runtime readback
- [config-to-result/lab1/lab1-remotes-three-remotes.command.txt](observed/config-to-result/lab1/lab1-remotes-three-remotes.command.txt) · command for the adjacent readback
- [config-to-result/lab1/lab1-resources-base-pod-images.stdout.txt](observed/config-to-result/lab1/lab1-resources-base-pod-images.stdout.txt) · native runtime readback
- [config-to-result/lab1/lab1-resources-base-pod-images.command.txt](observed/config-to-result/lab1/lab1-resources-base-pod-images.command.txt) · command for the adjacent readback
- [config-to-result/lab1/lab1-resources-base-tools-spec.stdout.txt](observed/config-to-result/lab1/lab1-resources-base-tools-spec.stdout.txt) · native runtime readback
- [config-to-result/lab1/lab1-resources-base-tools-spec.command.txt](observed/config-to-result/lab1/lab1-resources-base-tools-spec.command.txt) · command for the adjacent readback
- [config-to-result/lab1/lab1-resources-pod-images.stdout.txt](observed/config-to-result/lab1/lab1-resources-pod-images.stdout.txt) · native runtime readback
- [config-to-result/lab1/lab1-resources-pod-images.command.txt](observed/config-to-result/lab1/lab1-resources-pod-images.command.txt) · command for the adjacent readback
- [config-to-result/lab1/lab1-resources-tools-spec.stdout.txt](observed/config-to-result/lab1/lab1-resources-tools-spec.stdout.txt) · native runtime readback
- [config-to-result/lab1/lab1-resources-tools-spec.command.txt](observed/config-to-result/lab1/lab1-resources-tools-spec.command.txt) · command for the adjacent readback
- [config-to-result/lab1/lab1-temporary-storage.stdout.txt](observed/config-to-result/lab1/lab1-temporary-storage.stdout.txt) · native runtime readback
- [config-to-result/lab1/lab1-temporary-storage.command.txt](observed/config-to-result/lab1/lab1-temporary-storage.command.txt) · command for the adjacent readback
- [replay-2026-12-01/commands/default-actual-pvc.stdout.txt](observed/replay-2026-12-01/commands/default-actual-pvc.stdout.txt) · native runtime readback
- [replay-2026-12-01/commands/default-actual-pvc.command.txt](observed/replay-2026-12-01/commands/default-actual-pvc.command.txt) · command for the adjacent readback
- [replay-2026-12-01/commands/default-actual-workspaces.stdout.txt](observed/replay-2026-12-01/commands/default-actual-workspaces.stdout.txt) · native runtime readback
- [replay-2026-12-01/commands/default-actual-workspaces.command.txt](observed/replay-2026-12-01/commands/default-actual-workspaces.command.txt) · command for the adjacent readback
- [replay-2026-12-01/commands/default-live-pvc.stdout.txt](observed/replay-2026-12-01/commands/default-live-pvc.stdout.txt) · native runtime readback
- [replay-2026-12-01/commands/default-live-pvc.command.txt](observed/replay-2026-12-01/commands/default-live-pvc.command.txt) · command for the adjacent readback
- [replay-2026-12-01/commands/default-live-workspace.stdout.txt](observed/replay-2026-12-01/commands/default-live-workspace.stdout.txt) · native runtime readback
- [replay-2026-12-01/commands/default-live-workspace.command.txt](observed/replay-2026-12-01/commands/default-live-workspace.command.txt) · command for the adjacent readback
- [replay-2026-12-01/commands/default-policy.stdout.txt](observed/replay-2026-12-01/commands/default-policy.stdout.txt) · native runtime readback
- [replay-2026-12-01/commands/default-policy.command.txt](observed/replay-2026-12-01/commands/default-policy.command.txt) · command for the adjacent readback
- [replay-2026-12-01/commands/nodejs-result.stdout.txt](observed/replay-2026-12-01/commands/nodejs-result.stdout.txt) · native runtime readback
- [replay-2026-12-01/commands/nodejs-result.command.txt](observed/replay-2026-12-01/commands/nodejs-result.command.txt) · command for the adjacent readback
- [replay-2026-12-01/commands/nodejs-revision.stdout.txt](observed/replay-2026-12-01/commands/nodejs-revision.stdout.txt) · native runtime readback
- [replay-2026-12-01/commands/nodejs-revision.command.txt](observed/replay-2026-12-01/commands/nodejs-revision.command.txt) · command for the adjacent readback
- [replay-2026-12-01/commands/nodejs-stack.stdout.txt](observed/replay-2026-12-01/commands/nodejs-stack.stdout.txt) · native runtime readback
- [replay-2026-12-01/commands/nodejs-stack.command.txt](observed/replay-2026-12-01/commands/nodejs-stack.command.txt) · command for the adjacent readback
- [replay-2026-12-01/commands/nodejs-uid.stdout.txt](observed/replay-2026-12-01/commands/nodejs-uid.stdout.txt) · native runtime readback
- [replay-2026-12-01/commands/nodejs-uid.command.txt](observed/replay-2026-12-01/commands/nodejs-uid.command.txt) · command for the adjacent readback
- [replay-2026-12-01/commands/python-existing-ide-uid.stdout.txt](observed/replay-2026-12-01/commands/python-existing-ide-uid.stdout.txt) · native runtime readback
- [replay-2026-12-01/commands/python-existing-ide-uid.command.txt](observed/replay-2026-12-01/commands/python-existing-ide-uid.command.txt) · command for the adjacent readback
- [replay-2026-12-01/commands/python-new-uid.stdout.txt](observed/replay-2026-12-01/commands/python-new-uid.stdout.txt) · native runtime readback
- [replay-2026-12-01/commands/python-new-uid.command.txt](observed/replay-2026-12-01/commands/python-new-uid.command.txt) · command for the adjacent readback
- [replay-2026-12-01/commands/python-result.stdout.txt](observed/replay-2026-12-01/commands/python-result.stdout.txt) · native runtime readback
- [replay-2026-12-01/commands/python-result.command.txt](observed/replay-2026-12-01/commands/python-result.command.txt) · command for the adjacent readback
- [replay-2026-12-01/commands/python-revision.stdout.txt](observed/replay-2026-12-01/commands/python-revision.stdout.txt) · native runtime readback
- [replay-2026-12-01/commands/python-revision.command.txt](observed/replay-2026-12-01/commands/python-revision.command.txt) · command for the adjacent readback
- [replay-2026-12-01/commands/python-stack.stdout.txt](observed/replay-2026-12-01/commands/python-stack.stdout.txt) · native runtime readback
- [replay-2026-12-01/commands/python-stack.command.txt](observed/replay-2026-12-01/commands/python-stack.command.txt) · command for the adjacent readback
- [replay-2026-12-01/commands/python-uid.stdout.txt](observed/replay-2026-12-01/commands/python-uid.stdout.txt) · native runtime readback
- [replay-2026-12-01/commands/python-uid.command.txt](observed/replay-2026-12-01/commands/python-uid.command.txt) · command for the adjacent readback
- [replay-2026-12-01/commands/raw-editor-workspace.stdout.txt](observed/replay-2026-12-01/commands/raw-editor-workspace.stdout.txt) · native runtime readback
- [replay-2026-12-01/commands/raw-editor-workspace.command.txt](observed/replay-2026-12-01/commands/raw-editor-workspace.command.txt) · command for the adjacent readback
- [replay-2026-12-01/commands/resources-limits.stdout.txt](observed/replay-2026-12-01/commands/resources-limits.stdout.txt) · native runtime readback
- [replay-2026-12-01/commands/resources-limits.command.txt](observed/replay-2026-12-01/commands/resources-limits.command.txt) · command for the adjacent readback
- [replay-2026-12-01/commands/temporary-revision.stdout.txt](observed/replay-2026-12-01/commands/temporary-revision.stdout.txt) · native runtime readback
- [replay-2026-12-01/commands/temporary-revision.command.txt](observed/replay-2026-12-01/commands/temporary-revision.command.txt) · command for the adjacent readback
- [replay-2026-12-01/commands/temporary-workspace.stdout.txt](observed/replay-2026-12-01/commands/temporary-workspace.stdout.txt) · native runtime readback
- [replay-2026-12-01/commands/temporary-workspace.command.txt](observed/replay-2026-12-01/commands/temporary-workspace.command.txt) · command for the adjacent readback

## 和成片对照

当前成片为 02:06。成片先讲存储，手册先讲 `devfilePath`。

| 成片时间 | 跟着看 |
| --- | --- |
| 00:07–00:28 | 默认 PVC 与临时存储 |
| 00:28–01:20 | 同一提交切换 Python / Node.js，以及复用 |
| 01:20–01:30 | Raw Devfile 的工具镜像和资源 |
| 01:30–01:43 | 三个 Git remotes |
| 01:43–01:47 | Raw 编辑器作为主入口 |
| 01:47–02:06 | OpenCode 初始化注入 |

[回到 Lab 1 操作步骤](../README.md)
