# Final state · Lab 02 · Build a launch link

[← Lab 02 · Build a launch link](../README.md) · [中文](README.zh-CN.md)

## Expected checks

- The historical Python example prints Workshop Python: 42. Compare metadata.uid across launches. Select the original Open to resume it.
- The same HEAD now selects nodejs and prints Workshop Node.js: 42. Compare components[].container.env and commands[].exec.commandLine.
- Check storage-type, actual limits and imageID. In earlier tests a 2000m and 4Gi definition became 2500m and 5Gi in tools.

## Historical observation · V7 only

Repeated unflagged launches produced distinct UIDs. remotes failed at checkout.

## V8 Measured results

Python and Node.js printed 42 from one GitHub commit with different commands. New produced a distinct UID. Default storage mounted a claim. Ephemeral did not. Self-hosted Git did not select the alternate path in rehearsal. Advanced presets are historical.

[JSON](expected.json)

## Restore

Stop the original session. Save any changes in your own branch. Revert only settings you applied, using the recorded original values. Follow the [cleanup scope](../../environment/README.md).
