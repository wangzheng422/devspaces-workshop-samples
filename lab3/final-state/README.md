# Lab 3 · 最终配置

## 本轮补采

00:07 JupyterLab 独立主机名；00:22 Notebook；00:35 Ops 同域入口；00:53 匿名对照。

[配置与实机回读清单](live-replay/README.md)

关键配置和原生输出按场景列在补采清单中。以下是早先保存的配置及证据。

<!-- replay-index-end -->

依据 Demo 01 的 Workshop 实测留档整理。各文件的来源和类别见 [来源索引](SOURCE-INDEX.json)。

收录 Ops 编辑器 ConfigMap、JupyterLab 和 Ops 相关 DevWorkspace 的 API 快照。应用 Pod、Service 与 Route 主要有部分字段和 HTTP 回读。

公开版用示例地址替换实验环境地址，配置信息按对应场景阅读。

配置源码用于复现。保留的失败场景输入用于故障演示。实机回读用于检查生效结果。

## 配置源码

- [.che/che-editor.yaml](source/.che/che-editor.yaml) · committed configuration source
- [editor-jupyterlab-cm.yaml](source/editor-jupyterlab-cm.yaml) · committed configuration source
- [editor-ops-portal-cm.yaml](source/editor-ops-portal-cm.yaml) · committed configuration source
- [samples.lock.json](source/samples.lock.json) · pinned public fixture inputs

## 实机取证

- [api/all-labs-lab3-all-workspaces.json](observed/api/all-labs-lab3-all-workspaces.json) · scoped API object snapshot
- [api/all-labs-ops-workspaces.json](observed/api/all-labs-ops-workspaces.json) · scoped API object snapshot
- [api/video-v2-editor-registered.json](observed/api/video-v2-editor-registered.json) · scoped API object snapshot
- [config-to-result/lab3/jupyter-workspace.stdout.txt](observed/config-to-result/lab3/jupyter-workspace.stdout.txt) · native runtime readback
- [config-to-result/lab3/jupyter-workspace.command.txt](observed/config-to-result/lab3/jupyter-workspace.command.txt) · command for the adjacent readback
- [config-to-result/lab3/lab3-ops-main-url.stdout.txt](observed/config-to-result/lab3/lab3-ops-main-url.stdout.txt) · native runtime readback
- [config-to-result/lab3/lab3-ops-main-url.command.txt](observed/config-to-result/lab3/lab3-ops-main-url.command.txt) · command for the adjacent readback
- [config-to-result/lab3/ops-editor-data.yaml](observed/config-to-result/lab3/ops-editor-data.yaml) · native runtime readback
- [config-to-result/lab3/ops-same-route-readback.json](observed/config-to-result/lab3/ops-same-route-readback.json) · native runtime readback
- [config-to-result/lab3/ops-workspace.stdout.txt](observed/config-to-result/lab3/ops-workspace.stdout.txt) · native runtime readback
- [config-to-result/lab3/ops-workspace.command.txt](observed/config-to-result/lab3/ops-workspace.command.txt) · command for the adjacent readback
- [replay-2026-11-30/lab3/commands/30-editor-configmaps.stdout.txt](observed/replay-2026-11-30/lab3/commands/30-editor-configmaps.stdout.txt) · native runtime readback
- [replay-2026-11-30/lab3/commands/30-editor-configmaps.command.txt](observed/replay-2026-11-30/lab3/commands/30-editor-configmaps.command.txt) · command for the adjacent readback
- [replay-2026-11-30/lab3/commands/34-jupyter-workspace-inspect.stdout.txt](observed/replay-2026-11-30/lab3/commands/34-jupyter-workspace-inspect.stdout.txt) · native runtime readback
- [replay-2026-11-30/lab3/commands/34-jupyter-workspace-inspect.command.txt](observed/replay-2026-11-30/lab3/commands/34-jupyter-workspace-inspect.command.txt) · command for the adjacent readback
- [replay-2026-12-01/commands/ops-workspace.stdout.txt](observed/replay-2026-12-01/commands/ops-workspace.stdout.txt) · native runtime readback
- [replay-2026-12-01/commands/ops-workspace.command.txt](observed/replay-2026-12-01/commands/ops-workspace.command.txt) · command for the adjacent readback
