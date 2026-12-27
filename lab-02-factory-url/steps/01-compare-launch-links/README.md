# 2.1 · Compare launch links

[Lab 02 · Build a launch link](../../README.md) · [中文](README.zh-CN.md) · [OpenShift Dev Spaces Workshop](../../../README.md)

Developer and instructor

![Factory URL → Devfile → Tools](../../diagram-en.svg)

Open the URL builder. Replace the service host. Choose python, then compare python-new. Stop the current entry before requesting another if the account allows one active workspace.

```bash
git rev-parse HEAD
```

**Example output**

```text
b8ad12d11b1d49e40c1c3fa04a81ff1fa2615d94
```

```bash
echo "$WORKSHOP_STACK"
```

**Example output**

```text
python
```

```bash
python3 hello.py
```

**Example output**

```text
Workshop Python: 42
```

Use the presets with a pinned GitHub commit for this exercise. Check WORKSHOP_STACK=python and the command list. Seeing 42 alone only confirms the program runs.

## Comparison with self-hosted Git

Use a separate account. The 3.29.1 rehearsal with stacks.git used the root devfile.yaml. Ephemeral storage took effect but the Python variable and command were missing. Generate comparison links from the admin checkout.

```bash
base=$(oc -n openshift-devspaces get checluster devspaces -o jsonpath='{.status.cheURL}')
gitbase=$(jq -er .origin .workshop/resources.json)
url="${base%/}/#${gitbase}/stacks.git?devfilePath=python.yaml&storageType=ephemeral"
printf '%s\n' "$url" "$url&new"
```

**Example output**

```text
https://devspaces.apps.ws.example.invalid/#https://order-git.apps.ws.example.invalid/stacks.git?devfilePath=python.yaml&storageType=ephemeral
https://devspaces.apps.ws.example.invalid/#https://order-git.apps.ws.example.invalid/stacks.git?devfilePath=python.yaml&storageType=ephemeral&new
```

## Expected result

The historical Python example prints Workshop Python: 42. Compare metadata.uid across launches. Select the original Open to resume it.

## If it fails

An unflagged link can create a new entry. Check Stopped entries and the running quota.

[Change the stack](../02-change-the-stack/README.md) · [Final state](../../final-state/README.md)
