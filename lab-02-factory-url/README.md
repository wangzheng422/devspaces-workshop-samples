# Lab 02 · Build a launch link

[OpenShift Dev Spaces Workshop](../README.md) · [中文](README.zh-CN.md) · [← Open your first workspace](../lab-01-first-workspace/README.md) · [Share enterprise tools →](../lab-03-enterprise-environment/README.md)

Developer and instructor · [Lab 01](../lab-01-first-workspace/README.md)

Open the URL builder. Replace the service host. Choose python, then compare python-new. Stop the current entry before requesting another if the account allows one active workspace.

![Where this lab runs](overview-en.svg)

## Follow the steps

1. [Compare launch links](steps/01-compare-launch-links/README.md) — The historical Python example prints Workshop Python: 42. Compare metadata.uid across launches. Select the original Open to resume it.

2. [Change the stack](steps/02-change-the-stack/README.md) — The same HEAD now selects nodejs and prints Workshop Node.js: 42. Compare components[].container.env and commands[].exec.commandLine.

3. [Inspect overrides](steps/03-inspect-overrides/README.md) — Check storage-type, actual limits and imageID. In earlier tests a 2000m and 4Gi definition became 2500m and 5Gi in tools.

## Files to inspect

- [examples/devfile.yaml](examples/devfile.yaml)
- [examples/factory-urls.tsv](examples/factory-urls.tsv)
- [examples/hello.js](examples/hello.js)
- [examples/hello.py](examples/hello.py)
- [examples/nodejs.yaml](examples/nodejs.yaml)
- [examples/python.yaml](examples/python.yaml)

[Compare the final state](final-state/README.md)
