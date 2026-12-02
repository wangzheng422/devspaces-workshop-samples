# Lab 4 · 最终配置

## 本轮补采

00:07 Dashboard；00:50 README；01:17 PR；01:31 CI；02:58 模型配置；03:08 鉴权调用。

[配置与实机回读清单](live-replay/README.md)

关键配置和原生输出按场景列在补采清单中。以下是早先保存的配置及证据。

<!-- replay-index-end -->

依据 Demo 01 的 Workshop 实测留档整理。各文件的来源和类别见 [来源索引](SOURCE-INDEX.json)。

保留实际提交、CI、模型和故障恢复结果。SCC 工作区 JSON 来自单独的排查场景；其他场景没有完整的控制台对象快照。Secret 值使用占位。

公开版用示例地址替换实验环境地址，配置信息按对应场景阅读。

配置源码用于复现。保留的失败场景输入用于故障演示。实机回读用于检查生效结果。

## 配置源码

- [ai-assistant-automount-secret.yaml](source/ai-assistant-automount-secret.yaml) · committed configuration source
- [dashboard-samples-cm.yaml](source/dashboard-samples-cm.yaml) · committed configuration source
- [fixtures/byom-check.py](source/fixtures/byom-check.py) · committed configuration source
- [fixtures/byom-cpu-model.yaml](source/fixtures/byom-cpu-model.yaml) · committed configuration source
- [fixtures/ci-debug-devfile.yaml](source/fixtures/ci-debug-devfile.yaml) · committed configuration source
- [fixtures/git-ci-job.yaml](source/fixtures/git-ci-job.yaml) · committed configuration source
- [fixtures/git-fixture-server.yaml](source/fixtures/git-fixture-server.yaml) · committed configuration source
- [fixtures/prepare-lab4-git.py](source/fixtures/prepare-lab4-git.py) · committed configuration source
- [fixtures/t1-ephemeral-storage.yaml](source/fixtures/t1-ephemeral-storage.yaml) · committed configuration source
- [fixtures/t1-unbound-storage.yaml](source/fixtures/t1-unbound-storage.yaml) · reproduction fixture
- [fixtures/t2-memory-fixed.yaml](source/fixtures/t2-memory-fixed.yaml) · committed configuration source
- [fixtures/t2-oom-killed.yaml](source/fixtures/t2-oom-killed.yaml) · reproduction fixture
- [fixtures/t4-tls-service.yaml](source/fixtures/t4-tls-service.yaml) · reproduction fixture
- [fixtures/t6-automount-conflict.yaml](source/fixtures/t6-automount-conflict.yaml) · reproduction fixture
- [samples.lock.json](source/samples.lock.json) · pinned public fixture inputs

## 实测使用的输入与 API 回读

- [devspaces-all-labs/live-4/git-ci-job.yaml](replay/devspaces-all-labs/live-4/git-ci-job.yaml) · retained replay input
- [devspaces-all-labs/live-4/namespace.yaml](replay/devspaces-all-labs/live-4/namespace.yaml) · retained replay input
- [devspaces-all-labs/live-4/dashboard-samples.yaml](replay/devspaces-all-labs/live-4/dashboard-samples.yaml) · retained replay input

## 实机取证

- [api/workshop-v3-63-scc-current-workspace.json](observed/api/workshop-v3-63-scc-current-workspace.json) · scoped API object snapshot
- [config-to-result/lab4/59-model-no-credential.stdout.txt](observed/config-to-result/lab4/59-model-no-credential.stdout.txt) · native runtime readback
- [config-to-result/lab4/59-model-no-credential.command.txt](observed/config-to-result/lab4/59-model-no-credential.command.txt) · command for the adjacent readback
- [config-to-result/lab4/59-model-real-answer.stdout.txt](observed/config-to-result/lab4/59-model-real-answer.stdout.txt) · native runtime readback
- [config-to-result/lab4/59-model-real-answer.command.txt](observed/config-to-result/lab4/59-model-real-answer.command.txt) · command for the adjacent readback
- [config-to-result/lab4/61-storage-ephemeral-read.stdout.txt](observed/config-to-result/lab4/61-storage-ephemeral-read.stdout.txt) · native runtime readback
- [config-to-result/lab4/61-storage-ephemeral-read.command.txt](observed/config-to-result/lab4/61-storage-ephemeral-read.command.txt) · command for the adjacent readback
- [config-to-result/lab4/61-storage-original-events.stdout.txt](observed/config-to-result/lab4/61-storage-original-events.stdout.txt) · native runtime readback
- [config-to-result/lab4/61-storage-original-events.command.txt](observed/config-to-result/lab4/61-storage-original-events.command.txt) · command for the adjacent readback
- [config-to-result/lab4/61-storage-original-pvc.stdout.txt](observed/config-to-result/lab4/61-storage-original-pvc.stdout.txt) · native runtime readback
- [config-to-result/lab4/61-storage-original-pvc.command.txt](observed/config-to-result/lab4/61-storage-original-pvc.command.txt) · command for the adjacent readback
- [config-to-result/lab4/62-oom-fixed-output.stdout.txt](observed/config-to-result/lab4/62-oom-fixed-output.stdout.txt) · native runtime readback
- [config-to-result/lab4/62-oom-fixed-output.command.txt](observed/config-to-result/lab4/62-oom-fixed-output.command.txt) · command for the adjacent readback
- [config-to-result/lab4/62-oom-termination.stdout.txt](observed/config-to-result/lab4/62-oom-termination.stdout.txt) · native runtime readback
- [config-to-result/lab4/62-oom-termination.command.txt](observed/config-to-result/lab4/62-oom-termination.command.txt) · command for the adjacent readback
- [config-to-result/lab4/63-websocket-browser-statuses.json](observed/config-to-result/lab4/63-websocket-browser-statuses.json) · native runtime readback
- [config-to-result/lab4/64-tls-curl-after.stdout.txt](observed/config-to-result/lab4/64-tls-curl-after.stdout.txt) · native runtime readback
- [config-to-result/lab4/64-tls-curl-after.command.txt](observed/config-to-result/lab4/64-tls-curl-after.command.txt) · command for the adjacent readback
- [config-to-result/lab4/66-conflict-recovered-content.stdout.txt](observed/config-to-result/lab4/66-conflict-recovered-content.stdout.txt) · native runtime readback
- [config-to-result/lab4/66-conflict-recovered-content.command.txt](observed/config-to-result/lab4/66-conflict-recovered-content.command.txt) · command for the adjacent readback
- [config-to-result/lab4/66-conflict-status.stdout.txt](observed/config-to-result/lab4/66-conflict-status.stdout.txt) · native runtime readback
- [config-to-result/lab4/66-conflict-status.command.txt](observed/config-to-result/lab4/66-conflict-status.command.txt) · command for the adjacent readback
- [config-to-result/lab4/lab4-ci-ide-failing-head.stdout.txt](observed/config-to-result/lab4/lab4-ci-ide-failing-head.stdout.txt) · native runtime readback
- [config-to-result/lab4/lab4-ci-ide-failing-head.command.txt](observed/config-to-result/lab4/lab4-ci-ide-failing-head.command.txt) · command for the adjacent readback
- [config-to-result/lab4/lab4-ci-ide-failure.stdout.txt](observed/config-to-result/lab4/lab4-ci-ide-failure.stdout.txt) · native runtime readback
- [config-to-result/lab4/lab4-ci-ide-failure.command.txt](observed/config-to-result/lab4/lab4-ci-ide-failure.command.txt) · command for the adjacent readback
- [config-to-result/lab4/lab4-ci-ide-fixed.stdout.txt](observed/config-to-result/lab4/lab4-ci-ide-fixed.stdout.txt) · native runtime readback
- [config-to-result/lab4/lab4-ci-ide-fixed.command.txt](observed/config-to-result/lab4/lab4-ci-ide-fixed.command.txt) · command for the adjacent readback
- [config-to-result/lab4/lab4-ci-ide-repair-head.stdout.txt](observed/config-to-result/lab4/lab4-ci-ide-repair-head.stdout.txt) · native runtime readback
- [config-to-result/lab4/lab4-ci-ide-repair-head.command.txt](observed/config-to-result/lab4/lab4-ci-ide-repair-head.command.txt) · command for the adjacent readback
- [config-to-result/lab4/lab4-ci-job-raw.stdout.txt](observed/config-to-result/lab4/lab4-ci-job-raw.stdout.txt) · native runtime readback
- [config-to-result/lab4/lab4-ci-job-raw.command.txt](observed/config-to-result/lab4/lab4-ci-job-raw.command.txt) · command for the adjacent readback
- [config-to-result/lab4/lab4-model-answer.stdout.txt](observed/config-to-result/lab4/lab4-model-answer.stdout.txt) · native runtime readback
- [config-to-result/lab4/lab4-model-answer.command.txt](observed/config-to-result/lab4/lab4-model-answer.command.txt) · command for the adjacent readback
- [config-to-result/lab4/lab4-model-automount.stdout.txt](observed/config-to-result/lab4/lab4-model-automount.stdout.txt) · native runtime readback
- [config-to-result/lab4/lab4-model-automount.command.txt](observed/config-to-result/lab4/lab4-model-automount.command.txt) · command for the adjacent readback
- [config-to-result/lab4/lab4-model-denied.stdout.txt](observed/config-to-result/lab4/lab4-model-denied.stdout.txt) · native runtime readback
- [config-to-result/lab4/lab4-model-denied.command.txt](observed/config-to-result/lab4/lab4-model-denied.command.txt) · command for the adjacent readback
- [config-to-result/lab4/lab4-model-deployment.stdout.txt](observed/config-to-result/lab4/lab4-model-deployment.stdout.txt) · native runtime readback
- [config-to-result/lab4/lab4-model-deployment.command.txt](observed/config-to-result/lab4/lab4-model-deployment.command.txt) · command for the adjacent readback
- [config-to-result/lab4/lab4-pr-head.stdout.txt](observed/config-to-result/lab4/lab4-pr-head.stdout.txt) · native runtime readback
- [config-to-result/lab4/lab4-pr-head.command.txt](observed/config-to-result/lab4/lab4-pr-head.command.txt) · command for the adjacent readback
- [config-to-result/lab4/lab4-readme-opened-head.stdout.txt](observed/config-to-result/lab4/lab4-readme-opened-head.stdout.txt) · native runtime readback
- [config-to-result/lab4/lab4-readme-opened-head.command.txt](observed/config-to-result/lab4/lab4-readme-opened-head.command.txt) · command for the adjacent readback
- [replay-2026-11-30/lab4-troubleshooting/63-scc-current-workspace.stdout.txt](observed/replay-2026-11-30/lab4-troubleshooting/63-scc-current-workspace.stdout.txt) · native runtime readback
- [replay-2026-11-30/lab4-troubleshooting/63-scc-current-workspace.command.txt](observed/replay-2026-11-30/lab4-troubleshooting/63-scc-current-workspace.command.txt) · command for the adjacent readback
- [replay-2026-12-01/commands/ci-verified-failing-head.stdout.txt](observed/replay-2026-12-01/commands/ci-verified-failing-head.stdout.txt) · native runtime readback
- [replay-2026-12-01/commands/ci-verified-failing-head.command.txt](observed/replay-2026-12-01/commands/ci-verified-failing-head.command.txt) · command for the adjacent readback
- [replay-2026-12-01/commands/ci-verified-passed.stdout.txt](observed/replay-2026-12-01/commands/ci-verified-passed.stdout.txt) · native runtime readback
- [replay-2026-12-01/commands/ci-verified-passed.command.txt](observed/replay-2026-12-01/commands/ci-verified-passed.command.txt) · command for the adjacent readback
- [replay-2026-12-01/commands/public-pr-head.stdout.txt](observed/replay-2026-12-01/commands/public-pr-head.stdout.txt) · native runtime readback
- [replay-2026-12-01/commands/public-pr-head.command.txt](observed/replay-2026-12-01/commands/public-pr-head.command.txt) · command for the adjacent readback
- [replay-2026-12-01/commands/public-pr-workspace.stdout.txt](observed/replay-2026-12-01/commands/public-pr-workspace.stdout.txt) · native runtime readback
- [replay-2026-12-01/commands/public-pr-workspace.command.txt](observed/replay-2026-12-01/commands/public-pr-workspace.command.txt) · command for the adjacent readback
- [replay-2026-12-01/commands/public-readme-launched-head.stdout.txt](observed/replay-2026-12-01/commands/public-readme-launched-head.stdout.txt) · native runtime readback
- [replay-2026-12-01/commands/public-readme-launched-head.command.txt](observed/replay-2026-12-01/commands/public-readme-launched-head.command.txt) · command for the adjacent readback
