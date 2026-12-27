# Lab 09 · Size a pilot

[OpenShift Dev Spaces Workshop](../README.md) · [中文](README.zh-CN.md) · [← Review AI changes](../lab-08-ai-assisted-development/README.md)

Instructor and platform owner · [Lab 03](../lab-03-enterprise-environment/README.md)

Run the estimator at the repository root. It uses earlier lab requests, not a hardware or cost guarantee.

![Where this lab runs](overview-en.svg)

## Follow the steps

1. [Estimate scheduling requests](steps/01-estimate-scheduling-requests/README.md) — Ten seats plus platform request 12.1 or 7.1 CPU and 25.48 GiB. Add OCP, storage, builds and headroom separately.

2. [Measure one and ten](steps/02-measure-one-and-ten/README.md) — Report successes, time range, median, actual overlap, throttling and missing samples separately.

## Files to inspect

- [bench.py](bench.py)
- [capacity.py](capacity.py)
- [estimate.py](estimate.py)
- [ramp-report.py](ramp-report.py)

[Compare the final state](final-state/README.md)
