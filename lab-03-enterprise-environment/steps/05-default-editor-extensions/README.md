# 3.5 · Give new workspaces two default extensions

[Lab 03](../../README.md) · [中文](README.zh-CN.md) · [Workshop](../../../README.md)

Distribute two VSIX files centrally. New users expand dsorder and correct an invalid currency without clicking Install.

![Two global ConfigMaps → Code - OSS](distribution-en.svg)

## Establish the baseline

In the dedicated class open a.git without a Devfile as the baseline user. Press Ctrl+Shift+X and search for `@installed Workshop`. Expect No extensions found. In the workspace terminal run the following commands.

```bash
cd /projects/a
git ls-tree -r --name-only HEAD
printenv DEFAULT_EXTENSIONS || echo unset
```

**Example output**

```text
Order.java
OrderTest.java
Preview.java
marker.txt
test.sh
unset
```

There is no .vscode/extensions.json, install script or personal preload. Open VSX supplies a catalog. Repository recommendations, manual installation and administrator distribution are separate paths.

## Package and distribute as an administrator

Use Python 3 and PyYAML at the repository root. Both extensions are declarative JSON contributions with no activation script. Save current work first. Synchronization can recreate workspace Pods.

```bash
python3 lab-03-enterprise-environment/extensions/build.py
```

**Example output**

```text
9ec5094d486bd9a7688d667639e0b60b10b1101956197fd0039ca18dfaba32ff order-snippets.vsix
9ea9655a282f98cc1c6c00b27a5d5ea04e1af76637ab642d4031d0dd2fbf7262 order-schema.vsix
/opt/training-extensions/order-snippets.vsix;/opt/training-extensions/order-schema.vsix
```

In the OpenShift console select openshift-devspaces → + → Import YAML. Paste .workshop/extensions/training-vsix.yaml and click Create. Repeat for training-editor-env.yaml. Stop if the names already exist. Alternatively use this CLI path once.

```bash
oc create -f .workshop/extensions/training-vsix.yaml
oc create -f .workshop/extensions/training-editor-env.yaml
```

**Example output**

```text
configmap/training-vsix created
configmap/training-editor-env created
```

Both ConfigMaps use these labels. Dev Spaces synchronizes them to user projects. DevWorkspace Operator mounts binaryData as files and exposes data from the second object as environment variables.

```yaml
metadata:
  labels:
    app.kubernetes.io/part-of: che.eclipse.org
    app.kubernetes.io/component: workspaces-config
    controller.devfile.io/mount-to-devworkspace: "true"
    controller.devfile.io/watch-configmap: "true"
```

In metadata.annotations of the first object set controller.devfile.io/mount-as to file and controller.devfile.io/mount-path to /opt/training-extensions. The second uses env. Set data.DEFAULT_EXTENSIONS to two absolute paths separated by a semicolon.

## Verify with two fresh users

Choose two users with no prior workspace or personal volume. Each imports a.git through Create Workspace. In Terminal compare hashes with the values above. After background installation search for `@installed Workshop`. Open Workshop Order Snippets and Workshop Order Schema and check version 1.0.0.

```bash
printenv DEFAULT_EXTENSIONS
sha256sum /opt/training-extensions/*.vsix
```

**Example output**

```text
/opt/training-extensions/order-snippets.vsix;/opt/training-extensions/order-schema.vsix
9ea9655a282f98cc1c6c00b27a5d5ea04e1af76637ab642d4031d0dd2fbf7262  /opt/training-extensions/order-schema.vsix
9ec5094d486bd9a7688d667639e0b60b10b1101956197fd0039ca18dfaba32ff  /opt/training-extensions/order-snippets.vsix
```

Installation may continue after Running. As administrator run this read-only check at the repository root. Replace lab02-devspaces with the Namespace shown in Workspaces → Workspace Details. Repeat in a second fresh project.

```bash
ns=lab02-devspaces
pod=$(oc -n "$ns" get pod -l controller.devfile.io/devworkspace_id -o name)
oc -n "$ns" exec -i "$pod" -c tools -- python3 - < lab-03-enterprise-environment/extensions/check.py
```

**Example output**

```text
Git HEAD 1f37b4e2e95980030258f0efece203661875155f
Verified /opt/training-extensions/order-snippets.vsix
Verified /opt/training-extensions/order-schema.vsix
Installed workshop-lab.order-snippets 1.0.0
Installed workshop-lab.order-schema 1.0.0
```

1. Create demo.training-order.json. Type dsorder, press Ctrl+Space, select the snippet and press Enter. Check DS-07, HKD and 130.01.
2. Replace HKD with XYZ and save. Press Ctrl+Shift+M to check the currency diagnostic in Problems.
3. Restore HKD and save. That diagnostic should clear.

## Troubleshooting and rollback

Check both ConfigMaps in the user project, the mount, environment and editor version. Use a .training-order.json filename and JSON language mode. Default installation does not prohibit uninstall. After confirming ownership remove the environment object first, then the file object. Existing installed copies require separate handling.

```bash
oc -n openshift-devspaces delete configmap training-editor-env
oc -n openshift-devspaces delete configmap training-vsix
```

**Example output**

```text
configmap "training-editor-env" deleted
configmap "training-vsix" deleted
```

[3.4](../04-check-repository-exceptions/README.md) · [Final state](../../final-state/README.md)

[Red Hat administration guide 3.32](https://docs.redhat.com/en/documentation/red_hat_openshift_dev_spaces/3.32/extend-proc_configuring_default_extensions) documents DEFAULT_EXTENSIONS. Distribution of two small VSIX packages via ConfigMap is the combination tested here on 3.32.1. Use a different distribution method for large packages.
