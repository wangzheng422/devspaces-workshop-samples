# 3.5 · Install developer tools and provision a team

[Lab 03](../../README.md) · [中文](README.zh-CN.md) · [Workshop](../../../README.md)

**Install on demand first, then provision a team.** Inspect the DS-07 subtotal of 130.005 in the Python debugger and diagnose a misspelled property in JavaScript. Reserve a clean a.git workspace for Lab 04. Use separate practice accounts here.

![Individual and administrator paths](catalog-en.svg)

**Scope**　OpenShift 4.22.27, Dev Spaces 3.32.1, Code - OSS 1.143.1 and Node.js 22.23.5. Follow A–E for ecosystem extensions. F is an independent custom exercise. Use the same order revision throughout.

## A · Check the source and baseline

With an existing registry ask its owner to verify the IDs and versions, then start at B. For the dedicated 3.32.1 class use WITH_EDITOR_TOOLS=true in 3.1 to stage the files and project dependencies. Leave DEFAULT_EXTENSIONS unset for now.

At the course root the administrator reviews the [extension lock](../../ecosystem/extensions.lock.json) and [build inputs](../../ecosystem/Containerfile.inc). Fetch each archive from Open VSX and verify the hash, identity, version and license file. The public kit does not redistribute these binaries.

| ID | Version | Code - OSS |
|---|---|---|
| KevinRose.vsc-python-indent | 1.21.0 | ^1.93.0 |
| batisteo.vscode-django | 1.8.0 | ^1.49.0 |
| christian-kohler.npm-intellisense | 1.4.5 | ^1.0.0 |
| dbaeumer.vscode-eslint | 3.0.34 | ^1.90.0 |
| donjayamanne.python-environment-manager | 1.2.7 | ^1.82.0 |
| donjayamanne.python-extension-pack | 1.7.0 | ^1.62.0 |
| esbenp.prettier-vscode | 12.4.0 | ^1.101.0 |
| ms-python.debugpy | 2026.6.0 | ^1.92.0 |
| ms-python.python | 2026.14.0 | ^1.95.0 |
| ms-python.vscode-python-envs | 1.46.0 | ^1.110.0-20260204 |
| njpwerner.autodocstring | 0.6.1 | ^1.53.0 |
| wholroyd.jinja | 0.0.10 | ^1.75.0 |

Python Extension Pack declares six direct members. Check separate sources and licenses for optional members of Python itself. Pylance is excluded and is not used to demonstrate debugging.

```bash
oc -n openshift-devspaces get deploy openvsx-server
```

**Example output**

```text
NAME              READY   UP-TO-DATE   AVAILABLE
openvsx-server    1/1     1            1
```

Readiness confirms the service only. Preserve any existing external source and ask its owner.

In OpenShift Console go to Workloads → ConfigMaps → openshift-devspaces → openvsx-server-extensions. Inspect extensions.list under data. Use these commands only on an empty classroom catalog. For a populated catalog have its owner merge the entries.

```bash
oc -n openshift-devspaces get cm openvsx-server-extensions -o json > .workshop/catalog-before.json && jq -r .metadata.name .workshop/catalog-before.json
```

**Example output**

```text
openvsx-server-extensions
```

Keep the original object for rollback. Do not overwrite the first backup.

```bash
python3 lab-03-enterprise-environment/ecosystem/catalog.py
```

**Example output**

```text
KevinRose.vsc-python-indent@1.21.0
batisteo.vscode-django@1.8.0
christian-kohler.npm-intellisense@1.4.5
dbaeumer.vscode-eslint@3.0.34
donjayamanne.python-environment-manager@1.2.7
donjayamanne.python-extension-pack@1.7.0
esbenp.prettier-vscode@12.4.0
ms-python.debugpy@2026.6.0
ms-python.python@2026.14.0
ms-python.vscode-python-envs@1.46.0
njpwerner.autodocstring@0.6.1
wholroyd.jinja@0.0.10
```

Paste into extensions.list and select Save, or use the equivalent command below. Choose only one path.

```bash
python3 lab-03-enterprise-environment/ecosystem/catalog.py .workshop/catalog-before.json > .workshop/catalog-patch.json && oc -n openshift-devspaces patch cm openvsx-server-extensions --type=json --patch-file=.workshop/catalog-patch.json
```

**Example output**

```text
configmap/openvsx-server-extensions patched
```

In Workloads → Jobs check the publishing job and its per-package results. Saving the configuration does not prove search works.

```bash
oc -n openshift-devspaces logs job/openvsx-server-publisher | grep '^=== Done'
```

**Example output · observed excerpt**

```text
=== Done. Total: 12, Success: 12, Failed: 0 ===
```

If the name changes, copy the actual job name from Workloads → Jobs. The debugger may have published Python as a dependency. Even after success check each user installation.

See [Red Hat managed catalog instructions](https://docs.redhat.com/en/documentation/red_hat_openshift_dev_spaces/3.32/extend-proc_enabling_the_managed_open_vsx_registry).

![Workloads → ConfigMaps → openvsx-server-extensions](../../../visuals/screens/catalog.png)

System detail · Workloads → ConfigMaps → openvsx-server-extensions

**Slide 23 · Publish a managed extension catalog**

![Publish a managed extension catalog](../../../visuals/slides/en/23.jpg)

## B · Install individually and as a pack

Use a fresh account to import plain a.git. Grant access as in 3.2. Open Extensions, search @installed and record the baseline. Confirm there is no .vscode/extensions.json.

```bash
cd /projects/a && git ls-tree -r --name-only HEAD
```

**Example output**

```text
Order.java
OrderTest.java
Preview.java
marker.txt
test.sh
```

No installer is supplied by this project.

![Confirm the fresh user profile.](../../../visuals/screens/no-user-addons.png)

Confirm the fresh user profile.

Individual path. Press Ctrl+Shift+X and search for `@id:ms-python.python`, `@id:ms-python.debugpy`, `@id:dbaeumer.vscode-eslint` and `@id:esbenp.prettier-vscode`. Check the publisher and version before selecting Install. For existing entries verify their source.

![Extensions → Search by ID → Install](../../../visuals/screens/online.png)

System detail · Extensions → Search by ID → Install

**Slide 24 · Find the approved extension in the editor**

![Find the approved extension in the editor](../../../visuals/slides/en/24.jpg)

![Check publisher identity and organizational approval first.](../../../visuals/screens/python-trust.png)

Check publisher identity and organizational approval first.

![Select ESLint by dbaeumer.](../../../visuals/screens/eslint-find.png)

Select ESLint by dbaeumer.

![Verify the Prettier ID.](../../../visuals/screens/prettier-find.png)

Verify the Prettier ID.

Pack path. With another account and a fresh volume search Extensions for `@id:donjayamanne.python-extension-pack`. Select Install once. Compare each direct member below and inspect the source for any missing member. Keep manual fixes separate from this observation.

- `njpwerner.autodocstring`
- `ms-python.python`
- `wholroyd.jinja`
- `batisteo.vscode-django`
- `KevinRose.vsc-python-indent`
- `donjayamanne.python-environment-manager`

![Review the installed list, then check each member.](../../../visuals/screens/members.png)

Review the installed list, then check each member.

### Check pack membership

Run from the admin checkout. Set PROJECT to the assigned Namespace shown in Workspaces → Workspace Details. Use a single running workspace. Verify publisher approvals before accepting any trust prompt.

```bash
oc -n "$PROJECT" get pod -l controller.devfile.io/devworkspace_id -o name
```

**Example output**

```text
pod/workspace3584549e9279444b-7ff86979fb-k89w2
```

Set POD to the returned name including pod/.

```bash
oc -n "$PROJECT" exec -i "$POD" -c tools -- python3 - < lab-03-enterprise-environment/ecosystem/members.py
```

**Example output**

```text
donjayamanne.python-extension-pack 1.7.0
Direct members 6 of 6
```

This reads the installed manifests without adding anything. One click produced six direct members. The pack itself and two extra dependencies brought the total to nine.

![Fresh user → Python Extension Pack → Install](../../../visuals/screens/pack.png)

System detail · Fresh user → Python Extension Pack → Install

**Slide 25 · Check the six direct pack members**

![Check the six direct pack members](../../../visuals/slides/en/25.jpg)

## C · Check the extensions against the order

In Terminal → New Terminal on a fresh practice checkout copy only the exercise, its rules and dependencies. This step never installs an extension. See the [Python fixture](../../ecosystem/order/order.py).

```bash
cd /projects/a && test ! -e order.py && test ! -e order.js && test ! -e node_modules && cp -R /opt/order-practice/. . && ls order.py order.js
```

**Example output**

```text
order.js  order.py
```

If a file already exists, use a fresh classroom copy.

In Explorer open order.py and select the workspace Python 3 interpreter. Click beside the return on line 6. Press F5 and choose Python Debugger → Python File. Inspect gross in Variables. Continue through the refund and finish.

![Select Python Debugger.](../../../visuals/screens/debugger-choice.png)

Select Python Debugger.

![order.py → Line 6 → F9 → F5 → Variables](../../../visuals/screens/pydebug.png)

System detail · order.py → Line 6 → F9 → F5 → Variables

**Slide 26 · Pause the order before rounding**

![Pause the order before rounding](../../../visuals/slides/en/26.jpg)

![Continue to the refund and check its sign.](../../../visuals/screens/refund.png)

Continue to the refund and check its sign.

```bash
python3 order.py
```

**Example output**

```text
DS-07 130.01
DS-07-R -130.01
```

These are the final amounts. Confirm the actual breakpoint and intermediate value separately.

Open order.js and trust only the reviewed fixture. Press Ctrl+Shift+M. Look for ESLint no-restricted-properties in Problems. Verify the [rule](../../ecosystem/order/eslint.config.mjs) and working directory.

![An underline marks the incorrect property.](../../../visuals/screens/lint-file.png)

An underline marks the incorrect property.

![order.js → Problems → ESLint](../../../visuals/screens/lint.png)

System detail · order.js → Problems → ESLint

**Slide 27 · Catch the misspelled amount property**

![Catch the misspelled amount property](../../../visuals/slides/en/27.jpg)

```bash
node order.js
```

**Example output**

```text
DS-07 HKD undefined
```

The order amount is missing.

```bash
npm run lint
```

**Example output**

```text
2:37  error  'order.amunt' is restricted from being used. Read order.amount for DS-07  no-restricted-properties
```

The CLI should reproduce the same rule. Change amunt to amount, save and confirm that the diagnostic clears.

Use Format Document With… → Prettier and save. Check spacing, quotes and semicolons.

```bash
node order.js
```

**Example output**

```text
DS-07 HKD 130.01
```

Now check the formatting.

```bash
./node_modules/.bin/prettier --check order.js
```

**Example output**

```text
Checking formatting...
All matched files use Prettier code style!
```

Check the zero exit and verify that formatting preserves the result.

![Choose Prettier from the formatter list.](../../../visuals/screens/format-choice.png)

Choose Prettier from the formatter list.

With npm Intellisense installed, try entering `require('es` on an empty line and press Ctrl+Space. Check for eslint, then undo the probe. Other language services may also supply suggestions.

![Inspect package suggestions.](../../../visuals/screens/npm-suggest.png)

Inspect package suggestions.

**For the egress comparison**, read E first. After both users sign in to the dashboard but before creating any workspace, apply the policy to only one new project. Continue with D.

![Format Document With… → Prettier → Save](../../../visuals/screens/format.png)

System detail · Format Document With… → Prettier → Save

**Slide 28 · Verify formatting and the order amount**

![Verify formatting and the order amount](../../../visuals/slides/en/28.jpg)

## D · Set defaults and verify with two fresh users

Stop the exercise workspaces. The build places VSIX files under /opt/order-vsix in the tools image. The ConfigMap carries only paths. Do not split large archives into configuration objects. This uses the standard editor image. For team-specific images without those files, prepare a common image or a managed editor image before applying any shared configuration.

```bash
python3 lab-03-enterprise-environment/ecosystem/config.py > .workshop/editor-defaults.yaml && grep -c DEFAULT_EXTENSIONS .workshop/editor-defaults.yaml
```

**Example output**

```text
1
```

Review the YAML. Confirm mount-as is env, the namespace is openshift-devspaces and paths are separated by semicolons.

OpenShift Console → openshift-devspaces → Import YAML. Paste editor-defaults.yaml and select Create. Stop if the name is taken. The following command is an alternative to that single UI action.

```bash
oc create -f .workshop/editor-defaults.yaml
```

**Example output**

```text
configmap/training-editor-env created
```

Read the active setting back.

```bash
oc -n openshift-devspaces get cm training-editor-env -o json | jq '.data.DEFAULT_EXTENSIONS | split(";") | length'
```

**Example output**

```text
12
```

This counts configured paths only. Repeat for each personal namespace and confirm both copies report 12.

![Build tools image → Import YAML → Create → Read back](../../../visuals/screens/defaultpath.png)

System detail · Build tools image → Import YAML → Create → Read back

**Slide 29 · Stage large files in the image**

![Stage large files in the image](../../../visuals/slides/en/29.jpg)

![Reopen the saved configuration and check the paths.](../../../visuals/screens/read-default.png)

Reopen the saved configuration and check the paths.

Create a.git workspaces for two fresh users with new volumes. Do not select Install. Compare @installed with the readback in both sessions. Repeat the breakpoint, lint and format checks in C.

```bash
python3 /opt/order-catalog/check.py
```

**Example output**

```text
Direct members 6 of 6
Optional Pylance present: False
```

Observed for both users. Check installed versions, direct membership and activation separately.

**Verified result**　The workspace UIDs, user volumes and Pods differed. Both startup logs recorded twelve successful default installs. Versions matched the lock. Both users inspected 130.005 and −130.005 at the breakpoint and verified diagnostics and formatting.

```bash
oc -n "$PROJECT" exec "$POD" -c tools -- grep -c 'DefaultExtensionsInstaller: Successfully installed extension' /checode/entrypoint-logs.txt
```

**Example output · observed excerpt**

```text
12
```

Use the fresh PROJECT and POD. Check installed manifests and behavior as well as the startup log.

![Fresh identity → a.git → @installed → exercise](../../../visuals/screens/two.png)

System detail · Fresh identity → a.git → @installed → exercise

**Slide 30 · Check installation in a fresh workspace**

![Check installation in a fresh workspace](../../../visuals/slides/en/30.jpg)

![Installed extensions under the second account.](../../../visuals/screens/second.png)

Installed extensions under the second account.

![The restricted project stops at the same breakpoint.](../../../visuals/screens/lab04-locals.png)

The restricted project stops at the same breakpoint.

![The same ESLint rule fires in the restricted project.](../../../visuals/screens/lab04-lint.png)

The same ESLint rule fires in the restricted project.

![The Problems panel clears after correction and formatting.](../../../visuals/screens/lab04-formatted.png)

The Problems panel clears after correction and formatting.

## E · Restricted egress and recovery

In an isolated project review the [policy](../../ecosystem/restricted.yaml) and existing allows. It targets direct public access from the workspace and keeps private and cluster connectivity. Other allow policies can change the result. Never apply it to shared projects.

```bash
oc -n "$PROJECT" create -f lab-03-enterprise-environment/ecosystem/restricted.yaml
```

**Example output**

```text
networkpolicy.networking.k8s.io/order-internal-only created
```

Apply in the isolated project approved by the administrator.

```bash
curl --max-time 8 -fsS https://open-vsx.org/api/ms-python/python/latest -o /dev/null; echo "curl=$?"
```

**Example output**

```text
curl=28
```

Check the timeout in the workspace against an unrestricted control, DNS and internal services. Verify the staged files and actual functionality.

```bash
oc -n "$PROJECT" delete networkpolicy order-internal-only
```

**Example output**

```text
networkpolicy.networking.k8s.io "order-internal-only" deleted
```

Retry in the same workspace and expect curl=0.

```bash
curl --max-time 8 -fsS https://open-vsx.org/api/ms-python/python/latest -o /dev/null; echo "curl=$?"
```

**Example output · observed excerpt**

```text
curl=0
```

The Pod UID stayed the same after rollback. Internal access worked. The public request returned 0 for the control and 28 for the restricted user. This does not establish a disconnected cluster.

### Detect an incomplete pack that still appears installed

Use a disposable training user only. First confirm 6/6. Find @id:njpwerner.autodocstring in Extensions and remove only autoDocstring. The pack remains installed. From the admin checkout select that user’s PROJECT and POD and inspect its registry again.

```bash
oc -n "$PROJECT" exec -i "$POD" -c tools -- python3 - < lab-03-enterprise-environment/ecosystem/members.py
```

**Example output · observed excerpt**

```text
donjayamanne.python-extension-pack 1.7.0
Direct members 5 of 6
Missing njpwerner.autodocstring
```

![Extensions → autoDocstring → Uninstall → Check again](../../../visuals/screens/missing.png)

System detail · Extensions → autoDocstring → Uninstall → Check again

**Slide 32 · The pack is installed but a member is missing**

![The pack is installed but a member is missing](../../../visuals/slides/en/32.jpg)

Expect exit status 1. Verify the publisher on the same extension page and select Install again.

```bash
oc -n "$PROJECT" exec -i "$POD" -c tools -- python3 - < lab-03-enterprise-environment/ecosystem/members.py
```

**Example output · observed excerpt**

```text
donjayamanne.python-extension-pack 1.7.0
Direct members 6 of 6
```

Confirm 6/6 in the same user profile. Default installation permits removal.

![After reinstalling, the action changes back to Uninstall.](../../../visuals/screens/restored.png)

After reinstalling, the action changes back to Uninstall.

### Administrator cleanup

Save your work and stop the practice workspaces in Dashboard. Configuration changes can recreate active Pods.

```bash
oc -n openshift-devspaces delete cm training-editor-env
```

**Example output**

```text
configmap "training-editor-env" deleted
```

Remove only the default you created. Check existing personal directories separately. This is not an uninstall restriction.

To roll back the catalog use catalog.py baseline.json restore with the original file, inspect the patch and verify identity before applying it. Removing entries may leave published packages. Do not disable the managed registry just to remove an extension.

```bash
python3 lab-03-enterprise-environment/ecosystem/catalog.py .workshop/catalog-before.json restore > .workshop/restore-catalog.json && oc -n openshift-devspaces patch cm openvsx-server-extensions --type=json --patch-file=.workshop/restore-catalog.json
```

**Example output · observed excerpt**

```text
configmap/openvsx-server-extensions patched
```

Use only on your isolated catalog. Confirm the original backup and identity. Stop on unrelated changes.

```bash
oc -n openshift-devspaces get cm openvsx-server-extensions -o json | jq -e --slurpfile original .workshop/catalog-before.json '.data==$original[0].data'
```

**Example output · observed excerpt**

```text
true
```

This confirms the configuration rollback only. Published binaries have a separate lifecycle.

**Slide 31 · Separate private access from offline use**

![Separate private access from offline use](../../../visuals/slides/en/31.jpg)

## F · Optional exercise with two small custom extensions

This is separate. Remove the D configuration first and use fresh accounts, or continue to Lab 04.

Distribute two VSIX files centrally. New users expand dsorder and correct an invalid currency without clicking Install.

![Two global ConfigMaps → Code - OSS](distribution-en.svg)

These small examples use their own defaults. Use one configuration at a time and do not overwrite an existing object.

### Optional baseline

In the dedicated class open a.git without a Devfile as the baseline user. Press Ctrl+Shift+X and search for `@installed Workshop`. Expect No extensions found. In the workspace terminal run the following commands.

```bash
cd /projects/a && git ls-tree -r --name-only HEAD
```

**Example output**

```text
Order.java
OrderTest.java
Preview.java
marker.txt
test.sh
```

No extension recommendations are present.

```bash
printenv DEFAULT_EXTENSIONS || echo unset
```

**Example output**

```text
unset
```

This is the baseline before distribution.

There is no .vscode/extensions.json, install script or personal preload. Open VSX supplies a catalog. Repository recommendations, manual installation and administrator distribution are separate paths.

![Optional exercise · Extensions → @installed Workshop](../../../visuals/screens/extbase.png)

System detail · Optional exercise · Extensions → @installed Workshop

**Slide 33 · Check what is already installed**

![Check what is already installed](../../../visuals/slides/en/33.jpg)

### Optional configuration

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
```

**Example output**

```text
configmap/training-vsix created
```

Inspect the mount path.

![openshift-devspaces → Import YAML → Create](../../../visuals/screens/extfiles.png)

System detail · openshift-devspaces → Import YAML → Create

**Slide 34 · Distribute two read-only extension files**

![Distribute two read-only extension files](../../../visuals/slides/en/34.jpg)

```bash
oc create -f .workshop/extensions/training-editor-env.yaml
```

**Example output**

```text
configmap/training-editor-env created
```

The new workspace receives this variable.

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

![training-editor-env → data.DEFAULT_EXTENSIONS → Create](../../../visuals/screens/extenv.png)

System detail · training-editor-env → data.DEFAULT_EXTENSIONS → Create

**Slide 35 · The editor installs both packages by path**

![The editor installs both packages by path](../../../visuals/slides/en/35.jpg)

### Optional verification

Choose two users with no prior workspace or personal volume. Each imports a.git through Create Workspace. In Terminal compare hashes with the values above. After background installation search for `@installed Workshop`. Open Workshop Order Snippets and Workshop Order Schema and check version 1.0.0.

```bash
printenv DEFAULT_EXTENSIONS
```

**Example output**

```text
/opt/training-extensions/order-snippets.vsix;/opt/training-extensions/order-schema.vsix
```

Check the semicolon between paths.

```bash
sha256sum /opt/training-extensions/*.vsix
```

**Example output**

```text
9ea9655a282f98cc1c6c00b27a5d5ea04e1af76637ab642d4031d0dd2fbf7262  /opt/training-extensions/order-schema.vsix
9ec5094d486bd9a7688d667639e0b60b10b1101956197fd0039ca18dfaba32ff  /opt/training-extensions/order-snippets.vsix
```

Compare both hashes.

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

![Create Workspace → a.git → Extensions](../../../visuals/screens/extlist.png)

System detail · Create Workspace → a.git → Extensions

**Slide 36 · Neither new user needs to click Install**

![Neither new user needs to click Install](../../../visuals/slides/en/36.jpg)

1. Create demo.training-order.json. Type dsorder, press Ctrl+Space, select the snippet and press Enter. Check DS-07, HKD and 130.01.

![Select dsorder from the completion list.](../../../visuals/screens/snippet.png)

Select dsorder from the completion list.

![Create demo.training-order.json → Ctrl+Space → Enter](../../../visuals/screens/extsnippet.png)

System detail · Create demo.training-order.json → Ctrl+Space → Enter

**Slide 37 · Type dsorder to expand an order**

![Type dsorder to expand an order](../../../visuals/slides/en/37.jpg)

2. Replace HKD with XYZ and save. Press Ctrl+Shift+M to check the currency diagnostic in Problems.

![HKD → XYZ → Ctrl+S → Problems](../../../visuals/screens/exterror.png)

System detail · HKD → XYZ → Ctrl+S → Problems

**Slide 38 · XYZ triggers a currency diagnostic**

![XYZ triggers a currency diagnostic](../../../visuals/slides/en/38.jpg)

3. Restore HKD and save. That diagnostic should clear.

![XYZ → HKD → Ctrl+S](../../../visuals/screens/extfixed.png)

System detail · XYZ → HKD → Ctrl+S

**Slide 39 · Restoring HKD clears the diagnostic**

![Restoring HKD clears the diagnostic](../../../visuals/slides/en/39.jpg)

### Optional rollback

Check both ConfigMaps in the user project, the mount, environment and editor version. Use a .training-order.json filename and JSON language mode. Default installation does not prohibit uninstall. After confirming ownership remove the environment object first, then the file object. Existing installed copies require separate handling.

```bash
oc -n openshift-devspaces delete configmap training-editor-env
```

**Example output**

```text
configmap "training-editor-env" deleted
```

Stop default installation first.

```bash
oc -n openshift-devspaces delete configmap training-vsix
```

**Example output**

```text
configmap "training-vsix" deleted
```

Remove only the files you supplied.

[Red Hat administration guide 3.32](https://docs.redhat.com/en/documentation/red_hat_openshift_dev_spaces/3.32/extend-proc_configuring_default_extensions) documents DEFAULT_EXTENSIONS. Distribution of two small VSIX packages via ConfigMap is the combination tested here on 3.32.1. Use a different distribution method for large packages.

[← 3.4 · Check repository exceptions](../04-check-repository-exceptions/README.md) · [→ Final state · Lab 03 · Share enterprise tools](../../final-state/README.md)
