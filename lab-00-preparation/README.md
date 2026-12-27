# Lab 00 · Prepare an isolated classroom

[OpenShift Dev Spaces Workshop](../README.md) · [中文](README.zh-CN.md) · [Open your first workspace →](../lab-01-first-workspace/README.md)

Platform administrator · Dedicated OpenShift and an authenticated administrator

Run these on an authenticated administration workstation. Match the API URL and check the storage provisioner before creating anything.

![Where this lab runs](overview-en.svg)

## Follow the steps

- [0.1 · Check the platform](steps/01-check-the-platform/README.md) — Use a dedicated cluster. Check one Ready node, fresh controller leases and no classroom subscriptions.

- [0.1a · Classroom sign-in (optional)](../integrations/keycloak/README.md) — Use existing sign-in when available. Retain the fallback administrator for dedicated classes.

- [0.2 · Install the platform](steps/02-install-the-platform/README.md) — Preview the plan. Approve only the selected versions. Leave the next upgrade pending while the installed CSV starts.

- [0.3 · Verify the service route](steps/03-verify-the-service-route/README.md) — Use separate administrator and developer accounts. Check the service URL and version before opening the dashboard.

## Files to inspect

- [checluster.yaml](checluster.yaml)

[Compare the final state](final-state/README.md)
