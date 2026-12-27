# 7.1a · Prepare the order service and control

[中文](README.zh-CN.md) · [Workshop](../../README.md) · [Lab 07](../../lab-07-team-security/README.md)

Use the identity from 7.1, the issuer from 0.1a and the package mirror from 3.3. With an existing endpoint continue at 7.2 using its address and trust chain. With no test service skip to 7.3 and omit network conclusions.

On the helper, provision the read-only synthetic endpoint using the classroom issuer and Lab 03 mirror. Check that lab07-devspaces has one running classroom workspace.

```bash
bash integrations/orders/install.sh
```

**Example output**

```text
order.crt: OK
DS-07 130.01
```

Review policy destinations and priorities. Check the original namespace labels in this dedicated classroom. Verify the control service first, then repeat requests in the same pod with A, B and A labels.

```bash
bash integrations/orders/verify.sh
```

**Example output**

```text
ok
Allowed DS-07 130.01
ok
B blocked, curl 28
ok
Allowed DS-07 130.01
```

If the mirror also fails, check DNS and service health. Retain the control service for the sandbox test and run cleanup.sh after confirming the cluster identity.

**Slide 57 · Check the service before changing policy**

![Check the service before changing policy](../../visuals/slides/en/57.jpg)

## Source files

[cleanup.sh](cleanup.sh) · [install.sh](install.sh) · [office-db.py](office-db.py) · [verify.sh](verify.sh)

[← 7.1 · Differentiate identity and permissions](../../lab-07-team-security/steps/01-differentiate-identity-and-permissions/README.md) · [→ 7.2 · Isolate the order API](../../lab-07-team-security/steps/02-isolate-the-order-api/README.md)
