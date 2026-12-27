# Final state · Lab 05 · Resume your work

[← Lab 05 · Resume your work](../README.md) · [中文](README.zh-CN.md)

## Expected checks

- Record workspace name, DevWorkspace UID, PVC UID and pod UID from the project.
- Compare the hash for persistence. On ephemeral storage record actual presence or absence instead of assuming the result.
- Record the timestamps. A retained 10 GiB claim still uses storage after CPU requests disappear.

[JSON](expected.json)

## Restore

Stop the original session. Save any changes in your own branch. Revert only settings you applied, using the recorded original values. Follow the [cleanup scope](../../environment/README.md).
