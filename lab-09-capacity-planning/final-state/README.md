# Final state · Lab 09 · Size a pilot

[← Lab 09 · Size a pilot](../README.md) · [中文](README.zh-CN.md)

## Expected checks

- Ten seats plus platform request 12.1 or 7.1 CPU and 25.48 GiB. Add OCP, storage, builds and headroom separately.
- Report successes, time range, median, actual overlap, throttling and missing samples separately.

## Historical observation · V7 only

One warm open 9.86 s. Ten identities 10/10, median 24.51 s. Scheduling requests fell from 12 to 7 cores with unchanged memory.

## V8 Measured results

Opening running workspaces to visible source took 9.34 s for one and a median 25.68 s for ten. All ten builds passed and overlapped. Single-node synthetic workload only.

[JSON](expected.json)

## Restore

Stop the original session. Save any changes in your own branch. Revert only settings you applied, using the recorded original values. Follow the [cleanup scope](../../environment/README.md).
