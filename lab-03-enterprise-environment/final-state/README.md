# Final state · Lab 03 · Share enterprise tools

[← Lab 03 · Share enterprise tools](../README.md) · [中文](README.zh-CN.md)

## Expected checks

- Compare IMAGE_DIGEST with the tag and CheCluster.spec.devEnvironments.defaultComponents[0].container.image. External image mode skips the build.
- Open the original entry again if it stopped. Compare the tools image SHA-256 with the build output, then check copilot --version.
- Compare lab5-client-files, lab5-client-env and lab5-agent-release in openshift-devspaces and the user project. Then verify actual package downloads.
- B shows team-owned. Raw shows enterprise-template and writes .lab5-template-verified. Default components do not replace a complete Devfile.

- Two new accounts each received 12 pinned extensions. Verify six direct members, breakpoint, diagnostic and fix. Use a separate configuration for the two optional custom extensions.

[JSON](expected.json)

## Restore

Stop the original session. Save any changes in your own branch. Revert only settings you applied, using the recorded original values. Follow the [cleanup scope](../../environment/README.md).
