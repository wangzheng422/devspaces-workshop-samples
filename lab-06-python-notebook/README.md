# Lab 06 · Reconcile in Python

[OpenShift Dev Spaces Workshop](../README.md) · [中文](README.zh-CN.md) · [← Resume your work](../lab-05-storage-lifecycle/README.md) · [Control team access →](../lab-07-team-security/README.md)

Developer · [Lab 01](../lab-01-first-workspace/README.md)

Use the lab directory in your workshop checkout. Run the script first. Then open orders.ipynb with an approved Python 3 kernel and run its cell.

This lab uses S3-compatible object storage provided by RustFS.

![Where this lab runs](overview-en.svg)

## Follow the steps

- [6.1 · Recompute both amounts](steps/01-recompute-both-amounts/README.md) — Execute with nbclient in the tools container. Open the saved result in the editor. Compare both values with the Java preview.

- [6.2 · Compare the two calculations](steps/02-compare-results/README.md) — Check the sign and cents of each saved notebook result against the application.

## Files to inspect

- [orders.csv](orders.csv)
- [orders.ipynb](orders.ipynb)
- [reconcile.py](reconcile.py)

[Compare the final state](final-state/README.md)
