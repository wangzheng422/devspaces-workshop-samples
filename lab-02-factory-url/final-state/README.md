# Final state · Lab 02 · Build a launch link

[← Lab 02 · Build a launch link](../README.md) · [中文](README.zh-CN.md)

## Expected checks

- The Python example prints Workshop Python: 42. Compare metadata.uid across launches. Select the original Open to resume it.
- The same HEAD now selects nodejs and prints Workshop Node.js: 42. Compare components[].container.env and commands[].exec.commandLine.
- Check storage-type, actual limits and imageID. Compare the request with the resulting container resources.

[JSON](expected.json)

## Restore

Stop the original session. Save any changes in your own branch. Revert only settings you applied, using the recorded original values. Follow the [cleanup scope](../../environment/README.md).
