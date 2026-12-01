# Lab 5 · Effective configuration

These files came from a dedicated replay of Lab 5 on Red Hat OpenShift Dev Spaces 3.31.5 and OpenShift 4.22.22. Each workspace was read while it was running, before it was stopped or replaced. The English video shows an independent run and its own image SHA-256.

| What to inspect | Effective configuration | Cross-check |
| --- | --- | --- |
| A · Plain Git with no Devfile | [Original DevWorkspace and Pod](cases/a-before-runtime.yaml) · [Fresh DevWorkspace and Pod](cases/a-after-runtime.yaml) | [Original CheCluster](platform/checluster-before.yaml) · [Updated CheCluster](platform/checluster-after.yaml) |
| B · The project selects its tool image | [Git Devfile](git/team.devfile.yaml) · [Running resources](cases/b-runtime.yaml) | [Synced ConfigMaps](cases/b-configmaps.yaml) · [Per-user Secret scope](checks/secret-scope.json) |
| C · A complete Raw Devfile | [Served Raw Devfile](git/enterprise.devfile.yaml) · [Running resources](cases/c-runtime.yaml) | [Git commits](git/pins.json) · [Executed template task](checks/template-task.txt) |
| Shared settings and instructions | [Platform ConfigMaps](platform/shared-configmaps.yaml) · [A copy](cases/a-after-configmaps.yaml) · [B copy](cases/b-configmaps.yaml) · [C copy](cases/c-configmaps.yaml) | [Published instruction file](git/instructions.md) · [Maven/npm/pip checks](checks/package-results.json) |
| Tool image and registry | [Containerfile](build/Containerfile) · [Pipeline](build/pipeline.yaml) · [PipelineRun](build/pipelinerun.yaml) · [Resolved TaskRun](build/taskrun.yaml) | [Buildah task](build/buildah-task.yaml) · [Build output](build/buildah.log) · [Pushed image SHA-256](build/image-result.json) |
| Access and delivery | [Secret keys and scopes](platform/secret-shapes.yaml) · [Service account and role bindings](platform/access.yaml) · [Test sign-in provider](platform/auth-provider.yaml) | [Registry settings](platform/registry.yaml) · [Git/package services and Route](services/services.yaml) · [Fixture archive index](services/fixture-binary-index.json) |

Use the [source index](SOURCE-INDEX.json) to trace each file to a live API readback, a Git checkout, a served HTTP response, or native command output. The [case observations](observations.json) compare the exact Pod images, shared mounts and package requests. Per-case resource counts describe the generated Deployment, Service, Route, PVC and DevWorkspaceRouting objects that were present.

## Read the archived values

- The shared ConfigMaps carry Maven settings.xml, .npmrc, pip.conf, the two client environment variables, and the pinned /.agent instruction files. They contain synthetic lab settings without credentials.
- The build Secret supplies .dockerconfigjson to the dockerconfig workspace as config.json. The Opaque Secret in developer A’s project supplies package-auth.conf under /opt/workshop-lab5-secret. The sign-in Secret only supplies the htpasswd file for the lab identity provider. Use your own approved credentials when recreating these resources.
- Copy the selected fields into the reusable manifests in the [Lab 5 guide](../README.md). Kubernetes objects in this directory contain operator defaults, runtime state or redacted values. Apply the reusable manifests in dependency order to create a new environment.
- The HTTP package checks use a synthetic mirror. Copilot CLI verification covers installation and its version. The run has no customer Artifactory or authenticated Copilot session.

## Substitute your endpoints

The .example.invalid hosts and documentation IP values stand in for the lab’s registry, Git service, package mirror and cluster routes. Substitute the endpoints in your environment. The public fixture ConfigMap lists its key, and the separate index preserves the SHA-256 of the bytes read from the live object. Regenerate the Git bundle from the [fixture renderer](../git-fixtures/render.py) with your own service URL and the SHA-256 of your built tools image.
