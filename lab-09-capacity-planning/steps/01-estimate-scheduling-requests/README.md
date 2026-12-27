# 9.1 · Estimate scheduling requests

[Lab 09 · Size a pilot](../../README.md) · [中文](README.zh-CN.md) · [OpenShift Dev Spaces Workshop](../../../README.md)

Instructor and platform owner

![Operator → Requests → Pilot plan](../../diagram-en.svg)

Run the estimator at the repository root. Dev Spaces 3.32.1 and operator Pods requested 1,300m CPU and 2,412 MiB in this lab. A new seat adds 1,030m and 2,304 MiB for tools plus 50m and 64 MiB for the gateway. The 500m option models a smaller base request and keeps the editor overhead. Measure build latency before adopting it.

The [Red Hat 3.32 sizing example](https://docs.redhat.com/en/documentation/red_hat_openshift_dev_spaces/3.32/plan-proc_calculating_resource_requirements) totals 1,080m and 832 MiB per workspace. Our base tools request is 2,048 MiB instead of the example’s 512 MiB. Adding 256 MiB for the editor and 64 MiB for the gateway gives 2,368 MiB per seat.

```bash
python3 lab-09-capacity-planning/estimate.py --users 1
```

**Example output**

```text
Requests only: 2.38 CPU / 4.67 GiB
```

Includes the platform and one seat.

```bash
python3 lab-09-capacity-planning/estimate.py --users 10
```

**Example output**

```text
Requests only: 12.10 CPU / 25.48 GiB
```

The ten seats share one platform.

```bash
python3 lab-09-capacity-planning/estimate.py --users 10 --tools-m 500
```

**Example output**

```text
Requests only: 7.10 CPU / 25.48 GiB
```

The lower request is a model. Measure throttling separately.

**Slide 69 · Plan a pilot from observed requests**

![Plan a pilot from observed requests](../../../visuals/slides/en/69.jpg)

## Expected result

Ten seats plus platform request 12.1 or 7.1 CPU and 25.48 GiB. Add OCP, storage, builds and headroom separately.

## If it fails

Check the actual tools and gateway requests. Never extrapolate from total viewers.

[← Lab 09 · Size a pilot](../../README.md) · [→ 9.2 · Measure one and ten](../02-measure-one-and-ten/README.md)
