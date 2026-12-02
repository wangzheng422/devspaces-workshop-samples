# Lab 2 · 最终配置

## 本轮补采

00:52 Pipeline；01:10 PipelineRun；01:51 构建结果；01:57 Devfile；02:45 yq 和 uv；03:16 扩展。

[配置与实机回读清单](live-replay/README.md)

关键配置和原生输出按场景列在补采清单中。以下是早先保存的配置及证据。

<!-- replay-index-end -->

依据 Demo 01 的 Workshop 实测留档整理。各文件的来源和类别见 [来源索引](SOURCE-INDEX.json)。

保留 PipelineRun 实机 JSON、安装的 Buildah Task、镜像 SHA-256 等证据。历史记录未保存全部工具与进阶工作区的完整 Pod、Route 或扩展状态快照。流水线教学轮和进阶工作区各用自己的镜像，按各自证据核对。

公开版用示例地址替换实验环境地址，配置信息按对应场景阅读。

配置源码用于复现。保留的失败场景输入用于故障演示。实机回读用于检查生效结果。

## 配置源码

- [.vscode/extensions.json](source/.vscode/extensions.json) · committed configuration source
- [.vscode/settings.json](source/.vscode/settings.json) · committed configuration source
- [Containerfile](source/Containerfile) · committed configuration source
- [devfile-tools.yaml](source/devfile-tools.yaml) · committed configuration source
- [devfile.yaml](source/devfile.yaml) · committed configuration source
- [extension-example/.vscodeignore](source/extension-example/.vscodeignore) · committed configuration source
- [extension-example/package.json](source/extension-example/package.json) · committed configuration source
- [extension-example/snippets/yaml.json](source/extension-example/snippets/yaml.json) · committed configuration source
- [extension-example/validation/profile.schema.json](source/extension-example/validation/profile.schema.json) · committed configuration source
- [extension-example/validation/profile.yaml](source/extension-example/validation/profile.yaml) · committed configuration source
- [pipeline/pipeline.yaml](source/pipeline/pipeline.yaml) · committed configuration source
- [pipeline/pipelinerun.yaml](source/pipeline/pipelinerun.yaml) · committed configuration source
- [scripts/poststart-check.sh](source/scripts/poststart-check.sh) · committed configuration source
- [scripts/preflight-init.sh](source/scripts/preflight-init.sh) · committed configuration source
- [samples.lock.json](source/samples.lock.json) · pinned public fixture inputs

## 实测使用的输入与 API 回读

- [devspaces-pipeline/tested-pipelinerun.yaml](replay/devspaces-pipeline/tested-pipelinerun.yaml) · retained replay input
- [devspaces-pipeline/commands/final-pipeline-readback.json](replay/devspaces-pipeline/commands/final-pipeline-readback.json) · captured API readback
- [devspaces-pipeline/commands/live-buildah-task.json](replay/devspaces-pipeline/commands/live-buildah-task.json) · captured API readback
- [devspaces-pipeline/openshift-pipelines-subscription.yaml](replay/devspaces-pipeline/openshift-pipelines-subscription.yaml) · retained replay input
- [devspaces-pipeline/lab2-rendered/devfile-tools.yaml](replay/devspaces-pipeline/lab2-rendered/devfile-tools.yaml) · retained replay input
- [devspaces-ide/lab2-final/devfile.yaml](replay/devspaces-ide/lab2-final/devfile.yaml) · retained replay input
- [devspaces-ide/lab2-final/source-service.yaml](replay/devspaces-ide/lab2-final/source-service.yaml) · retained replay input
- [devspaces-ide/workshop-udi-build.yaml](replay/devspaces-ide/workshop-udi-build.yaml) · retained replay input

## 实机取证

- [api/pipeline-pipeline-readback.json](observed/api/pipeline-pipeline-readback.json) · scoped API object snapshot
- [api/pipeline-pipeline-task-final.json](observed/api/pipeline-pipeline-task-final.json) · scoped API object snapshot
- [api/pipeline-stock-pod-def.json](observed/api/pipeline-stock-pod-def.json) · scoped API object snapshot
- [api/workshop-v3-custom-ide-workspaces.json](observed/api/workshop-v3-custom-ide-workspaces.json) · scoped API object snapshot
- [ide-tools/advanced-app-image-id.txt](observed/ide-tools/advanced-app-image-id.txt) · native runtime readback
- [ide-tools/advanced-build-app-image.txt](observed/ide-tools/advanced-build-app-image.txt) · native runtime readback
- [ide-tools/advanced-kubedock-setting.txt](observed/ide-tools/advanced-kubedock-setting.txt) · native runtime readback
- [ide-tools/advanced-postgres.txt](observed/ide-tools/advanced-postgres.txt) · native runtime readback
- [ide-tools/advanced-rootless-driver.txt](observed/ide-tools/advanced-rootless-driver.txt) · native runtime readback
- [ide-tools/advanced-storage-config-path.txt](observed/ide-tools/advanced-storage-config-path.txt) · native runtime readback
- [ide-tools/app-result.txt](observed/ide-tools/app-result.txt) · native runtime readback
- [ide-tools/build-tools-image.txt](observed/ide-tools/build-tools-image.txt) · native runtime readback
- [ide-tools/custom-id.txt](observed/ide-tools/custom-id.txt) · native runtime readback
- [ide-tools/custom-pod-images.txt](observed/ide-tools/custom-pod-images.txt) · native runtime readback
- [ide-tools/custom-tools-path.txt](observed/ide-tools/custom-tools-path.txt) · native runtime readback
- [ide-tools/custom-uv.txt](observed/ide-tools/custom-uv.txt) · native runtime readback
- [ide-tools/custom-yq.txt](observed/ide-tools/custom-yq.txt) · native runtime readback
- [ide-tools/installed-extensions.txt](observed/ide-tools/installed-extensions.txt) · native runtime readback
- [ide-tools/package-workshop-vsix.txt](observed/ide-tools/package-workshop-vsix.txt) · native runtime readback
- [ide-tools/snippet-after-insert.txt](observed/ide-tools/snippet-after-insert.txt) · native runtime readback
- [ide-tools/stock-editor-libraries.txt](observed/ide-tools/stock-editor-libraries.txt) · native runtime readback
- [ide-tools/stock-id.txt](observed/ide-tools/stock-id.txt) · native runtime readback
- [ide-tools/stock-pod-images.txt](observed/ide-tools/stock-pod-images.txt) · native runtime readback
- [ide-tools/stock-yq.txt](observed/ide-tools/stock-yq.txt) · native runtime readback
- [ide-tools/yaml-after-edit.txt](observed/ide-tools/yaml-after-edit.txt) · native runtime readback
- [lab2-pipeline/base-image.txt](observed/lab2-pipeline/base-image.txt) · native runtime readback
- [lab2-pipeline/buildah-original-log.txt](observed/lab2-pipeline/buildah-original-log.txt) · native runtime readback
- [lab2-pipeline/built-image.txt](observed/lab2-pipeline/built-image.txt) · native runtime readback
- [lab2-pipeline/imagestream-sha256.txt](observed/lab2-pipeline/imagestream-sha256.txt) · native runtime readback
- [lab2-pipeline/install-own-vsix.txt](observed/lab2-pipeline/install-own-vsix.txt) · native runtime readback
- [lab2-pipeline/pipelinerun-result.txt](observed/lab2-pipeline/pipelinerun-result.txt) · native runtime readback
- [lab2-pipeline/stock-pod-images.txt](observed/lab2-pipeline/stock-pod-images.txt) · native runtime readback
- [lab2-pipeline/stock-yq.txt](observed/lab2-pipeline/stock-yq.txt) · native runtime readback
- [lab2-pipeline/tools-command-readback.txt](observed/lab2-pipeline/tools-command-readback.txt) · native runtime readback
- [lab2-pipeline/workspace-pod-images.txt](observed/lab2-pipeline/workspace-pod-images.txt) · native runtime readback
- [lab2-pipeline/workspace-recommendations.json](observed/lab2-pipeline/workspace-recommendations.json) · native runtime readback
- [lab2-pipeline/yaml-after-fix.txt](observed/lab2-pipeline/yaml-after-fix.txt) · native runtime readback
- [replay-2026-12-01/commands/38-actual-build-id.stdout.txt](observed/replay-2026-12-01/commands/38-actual-build-id.stdout.txt) · native runtime readback
- [replay-2026-12-01/commands/38-actual-build-id.command.txt](observed/replay-2026-12-01/commands/38-actual-build-id.command.txt) · command for the adjacent readback
- [replay-2026-12-01/commands/38-actual-build.stdout.txt](observed/replay-2026-12-01/commands/38-actual-build.stdout.txt) · native runtime readback
- [replay-2026-12-01/commands/38-actual-build.command.txt](observed/replay-2026-12-01/commands/38-actual-build.command.txt) · command for the adjacent readback
- [replay-2026-12-01/commands/custom-ide-app-backend.stdout.txt](observed/replay-2026-12-01/commands/custom-ide-app-backend.stdout.txt) · native runtime readback
- [replay-2026-12-01/commands/custom-ide-app-backend.command.txt](observed/replay-2026-12-01/commands/custom-ide-app-backend.command.txt) · command for the adjacent readback
- [replay-2026-12-01/commands/custom-ide-postgres.stdout.txt](observed/replay-2026-12-01/commands/custom-ide-postgres.stdout.txt) · native runtime readback
- [replay-2026-12-01/commands/custom-ide-postgres.command.txt](observed/replay-2026-12-01/commands/custom-ide-postgres.command.txt) · command for the adjacent readback
- [replay-2026-12-01/commands/custom-ide-result.stdout.txt](observed/replay-2026-12-01/commands/custom-ide-result.stdout.txt) · native runtime readback
- [replay-2026-12-01/commands/custom-ide-result.command.txt](observed/replay-2026-12-01/commands/custom-ide-result.command.txt) · command for the adjacent readback
- [replay-2026-12-01/commands/custom-ide-shared-contracts.stdout.txt](observed/replay-2026-12-01/commands/custom-ide-shared-contracts.stdout.txt) · native runtime readback
- [replay-2026-12-01/commands/custom-ide-shared-contracts.command.txt](observed/replay-2026-12-01/commands/custom-ide-shared-contracts.command.txt) · command for the adjacent readback
- [replay-2026-12-01/commands/custom-ide-workspace.stdout.txt](observed/replay-2026-12-01/commands/custom-ide-workspace.stdout.txt) · native runtime readback
- [replay-2026-12-01/commands/custom-ide-workspace.command.txt](observed/replay-2026-12-01/commands/custom-ide-workspace.command.txt) · command for the adjacent readback
