# Lab 0 · 最终配置

## 本轮补采

00:07–00:41 CheCluster 默认值；00:48–01:05 Automount；01:05–01:22 清理设置。

[配置与实机回读清单](live-replay/README.md)

关键配置和原生输出按场景列在补采清单中。以下是早先保存的配置及证据。

<!-- replay-index-end -->

依据 Demo 01 的 Workshop 实测留档整理。各文件的来源和类别见 [来源索引](SOURCE-INDEX.json)。

CheCluster 和 DWO 历史记录主要是实际字段投影、配置写入结果与工作区验证。未保存这轮的完整对象快照。 两个自动挂载对照的 DevWorkspace 有保留的 API 快照。

公开版用示例地址替换实验环境地址，配置信息按对应场景阅读。

配置源码用于复现。保留的失败场景输入用于故障演示。实机回读用于检查生效结果。

## 配置源码

- [automount-fuse-storage.yaml](source/automount-fuse-storage.yaml) · committed configuration source
- [automount-team-env.yaml](source/automount-team-env.yaml) · committed configuration source
- [automount-workspaces.yaml](source/automount-workspaces.yaml) · committed configuration source
- [checluster-patch.yaml](source/checluster-patch.yaml) · committed configuration source
- [dwoc-pruner.yaml](source/dwoc-pruner.yaml) · committed configuration source
- [samples.lock.json](source/samples.lock.json) · pinned public fixture inputs

## 实机取证

- [api/all-labs-student-generated-ns.json](observed/api/all-labs-student-generated-ns.json) · scoped API object snapshot
- [config-to-result/lab0/lab0-allow-env-before.stdout.txt](observed/config-to-result/lab0/lab0-allow-env-before.stdout.txt) · native runtime readback
- [config-to-result/lab0/lab0-allow-env-before.command.txt](observed/config-to-result/lab0/lab0-allow-env-before.command.txt) · command for the adjacent readback
- [config-to-result/lab0/lab0-allow-env-new-pod.stdout.txt](observed/config-to-result/lab0/lab0-allow-env-new-pod.stdout.txt) · native runtime readback
- [config-to-result/lab0/lab0-allow-env-new-pod.command.txt](observed/config-to-result/lab0/lab0-allow-env-new-pod.command.txt) · command for the adjacent readback
- [config-to-result/lab0/lab0-allow-env-old-pod.stdout.txt](observed/config-to-result/lab0/lab0-allow-env-old-pod.stdout.txt) · native runtime readback
- [config-to-result/lab0/lab0-allow-env-old-pod.command.txt](observed/config-to-result/lab0/lab0-allow-env-old-pod.command.txt) · command for the adjacent readback
- [config-to-result/lab0/lab0-allow-gitconfig.stdout.txt](observed/config-to-result/lab0/lab0-allow-gitconfig.stdout.txt) · native runtime readback
- [config-to-result/lab0/lab0-allow-gitconfig.command.txt](observed/config-to-result/lab0/lab0-allow-gitconfig.command.txt) · command for the adjacent readback
- [config-to-result/lab0/lab0-allow-storage-conf.stdout.txt](observed/config-to-result/lab0/lab0-allow-storage-conf.stdout.txt) · native runtime readback
- [config-to-result/lab0/lab0-allow-storage-conf.command.txt](observed/config-to-result/lab0/lab0-allow-storage-conf.command.txt) · command for the adjacent readback
- [config-to-result/lab0/lab0-checluster-defaults.stdout.txt](observed/config-to-result/lab0/lab0-checluster-defaults.stdout.txt) · native runtime readback
- [config-to-result/lab0/lab0-checluster-defaults.command.txt](observed/config-to-result/lab0/lab0-checluster-defaults.command.txt) · command for the adjacent readback
- [config-to-result/lab0/lab0-control-gitconfig.stdout.txt](observed/config-to-result/lab0/lab0-control-gitconfig.stdout.txt) · native runtime readback
- [config-to-result/lab0/lab0-control-gitconfig.command.txt](observed/config-to-result/lab0/lab0-control-gitconfig.command.txt) · command for the adjacent readback
- [config-to-result/lab0/lab0-control-storage-conf.stdout.txt](observed/config-to-result/lab0/lab0-control-storage-conf.stdout.txt) · native runtime readback
- [config-to-result/lab0/lab0-control-storage-conf.command.txt](observed/config-to-result/lab0/lab0-control-storage-conf.command.txt) · command for the adjacent readback
- [config-to-result/lab0/lab0-new-allow-pod.stdout.txt](observed/config-to-result/lab0/lab0-new-allow-pod.stdout.txt) · native runtime readback
- [config-to-result/lab0/lab0-new-allow-pod.command.txt](observed/config-to-result/lab0/lab0-new-allow-pod.command.txt) · command for the adjacent readback
- [config-to-result/lab0/lab0-original-allow-pod.stdout.txt](observed/config-to-result/lab0/lab0-original-allow-pod.stdout.txt) · native runtime readback
- [config-to-result/lab0/lab0-original-allow-pod.command.txt](observed/config-to-result/lab0/lab0-original-allow-pod.command.txt) · command for the adjacent readback
- [config-to-result/lab0/lab0-pruner-log-03.stdout.txt](observed/config-to-result/lab0/lab0-pruner-log-03.stdout.txt) · native runtime readback
- [config-to-result/lab0/lab0-pruner-log-03.command.txt](observed/config-to-result/lab0/lab0-pruner-log-03.command.txt) · command for the adjacent readback
- [config-to-result/lab0/lab0-pruner-restored.stdout.txt](observed/config-to-result/lab0/lab0-pruner-restored.stdout.txt) · native runtime readback
- [config-to-result/lab0/lab0-pruner-restored.command.txt](observed/config-to-result/lab0/lab0-pruner-restored.command.txt) · command for the adjacent readback
- [config-to-result/lab0/lab0-pruner-short-config.stdout.txt](observed/config-to-result/lab0/lab0-pruner-short-config.stdout.txt) · native runtime readback
- [config-to-result/lab0/lab0-pruner-short-config.command.txt](observed/config-to-result/lab0/lab0-pruner-short-config.command.txt) · command for the adjacent readback
- [config-to-result/lab0/lab0-pruner-uid-after.stdout.txt](observed/config-to-result/lab0/lab0-pruner-uid-after.stdout.txt) · native runtime readback
- [config-to-result/lab0/lab0-pruner-uid-after.command.txt](observed/config-to-result/lab0/lab0-pruner-uid-after.command.txt) · command for the adjacent readback
- [config-to-result/lab0/lab0-pruner-uid-before.stdout.txt](observed/config-to-result/lab0/lab0-pruner-uid-before.stdout.txt) · native runtime readback
- [config-to-result/lab0/lab0-pruner-uid-before.command.txt](observed/config-to-result/lab0/lab0-pruner-uid-before.command.txt) · command for the adjacent readback
- [replay-2026-11-30/lab0/commands/10-checluster-existing-config.stdout.txt](observed/replay-2026-11-30/lab0/commands/10-checluster-existing-config.stdout.txt) · native runtime readback
- [replay-2026-11-30/lab0/commands/10-checluster-existing-config.command.txt](observed/replay-2026-11-30/lab0/commands/10-checluster-existing-config.command.txt) · command for the adjacent readback
- [replay-2026-12-01/prune-after.stdout.txt](observed/replay-2026-12-01/prune-after.stdout.txt) · native runtime readback
