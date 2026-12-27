# Lab 02 · Build a launch link

[OpenShift Dev Spaces Workshop](../README.md) · [中文](README.zh-CN.md) · [← Open your first workspace](../lab-01-first-workspace/README.md) · [Share enterprise tools →](../lab-03-enterprise-environment/README.md)

Developer and instructor · [Lab 01](../lab-01-first-workspace/README.md)

Open the URL builder. Replace the service host. Choose python, then compare python-new. Stop the current entry before requesting another if the account allows one active workspace.

![Where this lab runs](overview-en.svg)

## Follow the steps

- [2.1 · Compare launch links](steps/01-compare-launch-links/README.md) — The service origin is followed by /# and the Git source. A question mark starts options. An ampersand separates them. Use the instructor’s approved hosts.

- [2.2 · Change the stack](steps/02-change-the-stack/README.md) — Both programs print 42. Check the stack variable and command to prove which Devfile was selected.

- [2.3 · Inspect overrides](steps/03-inspect-overrides/README.md) — Read storage-type and the tools container’s requests and limits. Push work before stopping ephemeral storage.

## Files to inspect

- [examples/devfile.yaml](examples/devfile.yaml)
- [examples/factory-urls.tsv](examples/factory-urls.tsv)
- [examples/hello.js](examples/hello.js)
- [examples/hello.py](examples/hello.py)
- [examples/nodejs.yaml](examples/nodejs.yaml)
- [examples/python.yaml](examples/python.yaml)

[Compare the final state](final-state/README.md)
