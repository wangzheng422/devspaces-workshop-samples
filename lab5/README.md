# Lab 5 · Enterprise Workspace Baseline

This directory contains the full configuration sources for the synthetic workshop. It is designed for a dedicated OpenShift lab with Dev Spaces and OpenShift Pipelines. The Containerfile, Devfiles, package profiles, and fixtures use synthetic project and service names.

| Job | Full configuration |
| --- | --- |
| Build the tools image | [Containerfile](image/Containerfile), [Pipeline](image/pipeline.yaml), [PipelineRun](image/pipelinerun.yaml) |
| Set the platform fallback | [CheCluster merge patch template](config/default-components.yaml.in) |
| Keep a project toolchain | [Team Devfile](git-fixtures/team.devfile.yaml) |
| Publish a complete enterprise template | [Raw Devfile template](git-fixtures/enterprise.devfile.yaml.in), [fixture renderer](git-fixtures/render.py), [fixture hosting manifest](git-fixtures/server.yaml.in) |
| Distribute package profiles | [Workspace ConfigMaps](config/client-files.yaml), [package service](mirror/service.yaml), [service source](mirror/server.py), [Maven probe POM](mirror/probe-pom.xml) |
| Mount reviewed instructions | [Instruction source](git-fixtures/instructions.md), [configuration sync and mount patch](config/agent-release-patch.yaml) |

The [effective configuration archive](final-state/README.md) contains sanitized API readbacks, the actual Devfiles, build SHA-256 and runtime evidence from a replay.

## Build and pin

Run from this directory. Create the build project, configure the integrated registry, and supply the project’s `lab5-registry-dockerconfig` Secret. The config must authorize pulls from the selected Red Hat registry and pushes to the build project. The Pipeline uses the OpenShift Pipelines `buildah` Task and the project’s `pipeline` ServiceAccount.

```sh
oc -n ds-workshop-lab5 create imagestream enterprise-udi
oc -n ds-workshop-lab5 create configmap lab5-udi-source \
  --from-file=Containerfile=image/Containerfile
oc -n ds-workshop-lab5 apply -f image/pipeline.yaml
run="$(oc -n ds-workshop-lab5 create -f image/pipelinerun.yaml -o jsonpath='{.metadata.name}')"
oc -n ds-workshop-lab5 wait "pipelinerun/$run" --for=condition=Succeeded --timeout=10m
digest="$(oc -n ds-workshop-lab5 get "pipelinerun/$run" \
  -o 'jsonpath={.status.results[?(@.name=="IMAGE_DIGEST")].value}')"
image_stream_digest="$(oc -n ds-workshop-lab5 get istag enterprise-udi:1.0.0 \
  -o jsonpath='{.image.metadata.name}')"
test -n "$digest" && test "$digest" = "$image_stream_digest"
export lab5_tools_image="image-registry.openshift-image-registry.svc:5000/ds-workshop-lab5/enterprise-udi@$digest"
```

Grant pull access to the lab developer namespaces that use the enterprise image. For a repeat build, choose a new PipelineRun name. The tools image reference above comes from this build and determines the image pin for the fallback and Raw Devfile.

## Launch and compare

1. Follow [the fixture instructions](git-fixtures/README.md) to create A and B. A uses a plain Git repository with no Devfile. B carries its own Devfile and image.
2. Use [the package fixtures](mirror/README.md) and apply `config/client-files.yaml` to publish the three credential-free profiles to the lab developer projects. The service and package endpoints are synthetic.
3. Render again with the pushed image. The renderer replaces `@GIT_BASE@`, `@A_REVISION@` and `@IMAGE@` in the complete Raw Devfile template. Keep the Git origin reachable from Dev Spaces and the workspace. Open the rendered file through a Factory URL.
4. Save the CheCluster's current default before applying the replacement in the lab. Set the CheCluster name from `oc -n openshift-devspaces get checluster`. In the following commands, `lab5_final_output` is the final fixture renderer’s output directory and `lab5_checluster` is the name you resolved.

```sh
oc apply -f config/client-files.yaml
oc patch --local -f "$lab5_final_output/release-agent.yaml" --type=merge \
  --patch-file=config/agent-release-patch.yaml -o yaml | oc apply -f -
sed "s|@IMAGE@|$lab5_tools_image|g" config/default-components.yaml.in |
  oc -n openshift-devspaces patch checluster "$lab5_checluster" \
    --type=merge --patch-file=/dev/stdin
```

For A, open a new workspace from the same Git URL and inspect its Pod image. For B, compare the image and the team marker to the repository Devfile, then check the shared profile and instruction files. For C, run **Tasks: Run Task → devfile → Verify Lab 5 enterprise template**. Compare the cloned Git revision and look for `LAB5_TEMPLATE_VERIFIED`.

The Copilot version command verifies the executable. A Copilot session and `/instructions` discovery use an approved account. Keep developer and team registry credentials in scoped Secrets and use the shared ConfigMaps for public settings only.
