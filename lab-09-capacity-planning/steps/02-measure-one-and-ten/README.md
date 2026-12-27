# 9.2 · Measure one and ten

[Lab 09 · Size a pilot](../../README.md) · [中文](README.zh-CN.md) · [OpenShift Dev Spaces Workshop](../../../README.md)

Instructor and platform owner

![Operator → Requests → Pilot plan](../../diagram-en.svg)

Use running personal workspaces. Time from the browser request to visible source. Separately compile the same reviewed revision in one and then ten workspaces.

```bash
oc adm top nodes
```

**Example output · V8 excerpt**

```text
NAME           CPU(cores)   CPU(%)   MEMORY(bytes)   MEMORY(%)
master-01-ws   15516m       24%      27271Mi         10%
```

```bash
oc adm top pods -n openshift-devspaces
```

**Example output · V8 excerpt**

```text
NAME                                   CPU(cores)   MEMORY(bytes)
che-gateway-6c79856974-6t6g6           62m          145Mi
devspaces-5f6f8d747c-tmv2j             115m         862Mi
devspaces-dashboard-84555fbcc6-pb2tp   83m          137Mi
plugin-registry-cddc7b7dd-htb94        4m           1047Mi
```

```bash
oc get dw -A -o custom-columns='NAMESPACE:.metadata.namespace,NAME:.metadata.name,PHASE:.status.phase'
```

**Example output · illustrative excerpt**

```text
NAMESPACE         NAME     PHASE
lab03-devspaces   a-8gd0   Running
lab04-devspaces   a-d3fg   Running
lab09-devspaces   a-1nls   Running
```

On the dedicated lab admin host, start A for lab01 first. Before the second command, also open A for lab02 through lab10 using the same revision and published image. Seat numbers map to lab01-devspaces through lab10-devspaces. Use fresh output directories.

```bash
python3 lab-09-capacity-planning/bench.py .workshop/one 1
```

**Example output · V8 excerpt**

```text
{"round": 1, "ready": 1, "requested": 1, "overlap": 1, "passed": 1, "profiles": ["1030m"], "p50": 0.55, "p95": 0.55}
```

Wait for all ten workspaces before running the next command. Substitute the assigned account numbers.

```bash
python3 lab-09-capacity-planning/bench.py .workshop/ten 1 2 3 4 5 6 7 8 9 10
```

**Example output · V8 excerpt**

```text
{"round": 1, "ready": 10, "requested": 10, "overlap": 10, "passed": 10, "profiles": ["1030m"], "p50": 0.583, "p95": 0.694}
```

Read each 01.json. Compare passed with the peak number of concurrent builds in overlap. Ten requests may overlap only partially.

## Expected result

Report successes, time range, median, actual overlap, throttling and missing samples separately.

## If it fails

Keep network and cache conditions comparable. Never substitute missing values with zero.

[Estimate scheduling requests](../01-estimate-scheduling-requests/README.md) · [Final state](../../final-state/README.md)
