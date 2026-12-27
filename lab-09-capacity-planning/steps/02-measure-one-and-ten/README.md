# 9.2 · Measure one and ten

[Lab 09 · Size a pilot](../../README.md) · [中文](README.zh-CN.md) · [OpenShift Dev Spaces Workshop](../../../README.md)

Instructor and platform owner

![Operator → Requests → Pilot plan](../../diagram-en.svg)

Use running personal workspaces. Time from the browser request to visible source. Separately compile the same reviewed revision in one and then ten workspaces.

```bash
oc adm top nodes
```

**Example output · observed excerpt**

```text
NAME           CPU(cores)   CPU(%)   MEMORY(bytes)   MEMORY(%)
master-01-ws   2409m        3%       32634Mi         12%
```

Keep point-in-time usage separate from scheduling requests.

```bash
oc adm top pods -n openshift-devspaces
```

**Example output · observed excerpt**

```text
NAME                                   CPU(cores)   MEMORY(bytes)
che-gateway-66467cdfb-cnqmw            50m          150Mi
devspaces-7cc8ccc7-ngfhg               6m           739Mi
devspaces-dashboard-7c6cc44f74-k5rlx   1m           132Mi
openvsx-database-c86689488-njvzq       2m           55Mi
openvsx-server-557794b6cc-xws8x        2m           542Mi
```

Keep point-in-time usage separate from scheduling requests.

```bash
oc get dw -A -o custom-columns='NAMESPACE:.metadata.namespace,NAME:.metadata.name,PHASE:.status.phase'
```

**Example output**

```text
NAMESPACE         NAME     PHASE
lab03-devspaces   a-8gd0   Running
lab04-devspaces   a-d3fg   Running
lab09-devspaces   a-1nls   Running
```

On the dedicated lab admin host, start A for lab01 first. Before the second command, also open A for lab02 through lab10 using the same revision and published image. Seat numbers map to lab01-devspaces through lab10-devspaces. Use fresh output directories.

```bash
python3 lab-09-capacity-planning/active-seats.py --users 1
```

**Example output · observed excerpt**

```text
{"round": 1, "ready": 1, "requested": 1, "overlap": 1, "passed": 1, "profiles": ["1030m"], "p50": 0.417, "p95": 0.417}
```

Check actual overlap and successful builds.

Wait for all ten workspaces before running the next command. Substitute the assigned account numbers.

```bash
python3 lab-09-capacity-planning/active-seats.py --users 10
```

**Example output · observed excerpt**

```text
{"round": 1, "ready": 10, "requested": 10, "overlap": 10, "passed": 10, "profiles": ["1030m"], "p50": 0.475, "p95": 0.501}
```

Check actual overlap and successful builds.

Read each 01.json. Compare passed with the peak number of concurrent builds in overlap. Ten requests may overlap only partially.

**Slide 68 · Count active tasks separately**

![Count active tasks separately](../../../visuals/slides/en/68.jpg)

**Slide 70 · Assign ownership before migration**

![Assign ownership before migration](../../../visuals/slides/en/70.jpg)

## Expected result

Report successes, time range, median, actual overlap, throttling and missing samples separately.

## If it fails

Keep network and cache conditions comparable. Never substitute missing values with zero.

[Estimate scheduling requests](../01-estimate-scheduling-requests/README.md) · [Final state](../../final-state/README.md)

Single-node synthetic reference. Visible source in a running workspace took 8.14 s for one user and a median 19.20 s for ten. All ten builds passed with peak overlap ten. Do not extrapolate to 300 seats.

[← 9.1 · Estimate scheduling requests](../01-estimate-scheduling-requests/README.md) · [→ Final state · Lab 09 · Size a pilot](../../final-state/README.md)
