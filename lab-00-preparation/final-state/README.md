# Final state · Lab 00 · Prepare an isolated classroom

[← Lab 00 · Prepare an isolated classroom](../README.md) · [中文](README.zh-CN.md)

## Expected checks

- The version has completed, no operator is degraded and the chosen class is present.
- Review the current Red Hat stable Dev Spaces, its resolved DWO dependency and Pipelines 1.25.0. Repeat make install after each approval. The final command prints Git A and B URLs.
- The service is Active. Git reports matching revisions. Record the approved browser and Git addresses separately.

## Historical observation · V7 only

OpenShift 4.22.22 · Dev Spaces 3.29.1 · DevWorkspace Operator 1.1.1 · Pipelines 1.25.0

## V8 Measured results

Ten clean-state checks passed after restoration. Dev Spaces 3.29.1, DWO 1.1.1 and Pipelines 1.25.0 installed. Wait for controller lease renewal.

[JSON](expected.json)

## Restore

Stop the original session. Save any changes in your own branch. Revert only settings you applied, using the recorded original values. Follow the [cleanup scope](../../environment/README.md).
