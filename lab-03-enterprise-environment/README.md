# Lab 03 · Share enterprise tools

[OpenShift Dev Spaces Workshop](../README.md) · [中文](README.zh-CN.md) · [← Build a launch link](../lab-02-factory-url/README.md) · [Fix the one-cent error →](../lab-04-java-development/README.md)

Platform administrator and developer · [Lab 01](../lab-01-first-workspace/README.md)

After recording the plain Git baseline, review the registry prerequisite. The administrator runs these commands from the root. Inspect Pipelines → PipelineRuns and the build log.

![Where this lab runs](overview-en.svg)

## Follow the steps

- [3.1 · Build and publish tools](steps/01-build-and-publish-tools/README.md) — Import run.yaml into the build project. Inspect the pipeline, base and output targets. Match the platform-specific manifest to the base index.

- [3.2 · Authorize the tools image](steps/02-authorize-the-tools-image/README.md) — Use the same repository with a new account. Compare commit and image. The CLI version verifies installation only.

- [3.3 · Check shared settings](steps/03-check-shared-settings/README.md) — Inspect mounted files and variables. Use clean caches for all three synthetic package downloads.

- [3.4 · Check repository exceptions](steps/04-check-repository-exceptions/README.md) — A team image can coexist with shared files. Choosing a raw template explicitly does not replace every project’s Devfile.

- [3.5 · Install developer tools and provision a team](steps/05-default-editor-extensions/README.md) — Remove this member only in a disposable account. Reinstall and check that the same profile returns to 6/6.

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

## Editor package inputs

- [Containerfile.inc](ecosystem/Containerfile.inc)
- [catalog.py](ecosystem/catalog.py)
- [check.py](ecosystem/check.py)
- [config.py](ecosystem/config.py)
- [extensions.lock.json](ecosystem/extensions.lock.json)
- [fetch.py](ecosystem/fetch.py)
- [members.py](ecosystem/members.py)
- [restricted.yaml](ecosystem/restricted.yaml)
