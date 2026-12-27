# Synthetic order endpoint

[中文](README.zh-CN.md) · [Workshop](../../README.md) · [Lab 07](../../lab-07-team-security/README.md)

On the helper, provision the read-only synthetic endpoint using the classroom issuer and Lab 03 mirror. Check that lab07-devspaces has one running classroom workspace.

```bash
bash integrations/orders/install.sh
```

**Example output · illustrative, check your own result**

```text
order.crt: OK
DS-07 130.01
```

Review policy destinations and priorities. Check the original namespace labels in this dedicated classroom. Verify the control service first, then repeat requests in the same pod with A, B and A labels.

```bash
bash integrations/orders/verify.sh
```

**Example output · illustrative, check your own result**

```text
ok
Allowed DS-07 130.01
ok
B blocked, curl 28
ok
Allowed DS-07 130.01
```

If the mirror also fails, check DNS and service health. Retain the control service for the sandbox test and run cleanup.sh after confirming the cluster identity.

## Source files

[cleanup.sh](cleanup.sh) · [install.sh](install.sh) · [office-db.py](office-db.py) · [verify.sh](verify.sh)
