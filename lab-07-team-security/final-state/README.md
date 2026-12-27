# Final state · Lab 07 · Control team access

[← Lab 07 · Control team access](../README.md) · [中文](README.zh-CN.md)

## Expected checks

- Record no before a temporary binding, yes during and no after removal. Compare an actual read in all three stages.
- Compare new requests A → B → A using the same pod. Orders succeed, time out and recover while packages stay reachable.
- Under the 30 GiB quota a 31 GiB request is rejected. No volume should be created.

[JSON](expected.json)

## Restore

Stop the original session. Save any changes in your own branch. Revert only settings you applied, using the recorded original values. Follow the [cleanup scope](../../environment/README.md).
