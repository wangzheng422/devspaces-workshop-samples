# Lab 00 · Prepare an isolated classroom

[OpenShift Dev Spaces Workshop](../README.md) · [中文](README.zh-CN.md) · [Open your first workspace →](../lab-01-first-workspace/README.md)

Platform administrator · Dedicated OpenShift and an authenticated administrator

Run these on an authenticated administration workstation. Match the API URL and check the storage provisioner before creating anything.

![Where this lab runs](overview-en.svg)

[Keycloak](../integrations/keycloak/README.md)

## Follow the steps

1. [Check the platform](steps/01-check-the-platform/README.md) — The version has completed, no operator is degraded and the chosen class is present.

2. [Install the platform](steps/02-install-the-platform/README.md) — Review the current Red Hat stable Dev Spaces, its resolved DWO dependency and Pipelines 1.25.0. Repeat make install after each approval. The final command prints Git A and B URLs.

3. [Verify the service route](steps/03-verify-the-service-route/README.md) — The service is Active. Git reports matching revisions. Record the approved browser and Git addresses separately.

## Files to inspect

- [checluster.yaml](checluster.yaml)

[Compare the final state](final-state/README.md)
