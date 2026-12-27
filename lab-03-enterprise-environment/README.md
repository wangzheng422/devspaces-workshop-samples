# Lab 03 · Share enterprise tools

[OpenShift Dev Spaces Workshop](../README.md) · [中文](README.zh-CN.md) · [← Build a launch link](../lab-02-factory-url/README.md) · [Fix the one-cent error →](../lab-04-java-development/README.md)

Platform administrator and developer · [Lab 01](../lab-01-first-workspace/README.md)

After recording the plain Git baseline, review the registry prerequisite. The administrator runs these commands from the root. Inspect Pipelines → PipelineRuns and the build log.

![Where this lab runs](overview-en.svg)

## Follow the steps

1. [Build and publish tools](steps/01-build-and-publish-tools/README.md) — Compare IMAGE_DIGEST with the tag and CheCluster.spec.devEnvironments.defaultComponents[0].container.image. External image mode skips the build.

2. [Authorize the tools image](steps/02-authorize-the-tools-image/README.md) — Open the original entry again if it stopped. Compare the tools image SHA-256 with the build output, then check copilot --version.

3. [Check shared settings](steps/03-check-shared-settings/README.md) — Compare lab5-client-files, lab5-client-env and lab5-agent-release in openshift-devspaces and the user project. Then verify actual package downloads.

4. [Check repository exceptions](steps/04-check-repository-exceptions/README.md) — B shows team-owned. Raw shows enterprise-template and writes .lab5-template-verified. Default components do not replace a complete Devfile.

5. [Give new workspaces two default extensions](steps/05-default-editor-extensions/README.md) — Distribute two VSIX files centrally. New users expand dsorder and correct an invalid currency without clicking Install.

## Files to inspect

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

[Compare the final state](final-state/README.md)
