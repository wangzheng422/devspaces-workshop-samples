# 0.1a · Classroom sign-in (optional)

[中文](README.zh-CN.md) · [Workshop](../../README.md) · [Lab 00](../../lab-00-preparation/README.md)

Choose sign-in before installing the platform. With a working identity provider, go to 0.2. Otherwise create workshop.env via the environment preflight first. Retain the classroom issuer locally if using the synthetic API in 7.1a.

Run at the repository root on the private Linux helper as the dedicated lab administrator. When using an existing identity service, skip installation and confirm the personal namespace and recovery login with its owner.

Browser → OpenShift OAuth → workshop realm → PostgreSQL. Use client ID ocp-workshop. The issuer callback uses the cluster ingress domain and /oauth2callback/workshop. Preserve the original HTPasswd administrator.

Complete dedicated preflight first. Substitute a private bridge address on the helper that the browser and cluster can reach on TCP 9443.

For a new class run [dedicated preflight](../../environment/README.md) first. Only the administrator changes cluster sign-in. Use temporary identities and verify fallback access in another browser.

```bash
export WORKSHOP_HELPER_IP=192.168.50.1
bash integrations/keycloak/install.sh
```

**Example output**

```text
Generated 16 synthetic users, 1 OTP enrolment and one scoped OAuth client
server.crt: OK
/run/postgresql:5432 - accepting connections
true
```

The installer generates a dedicated issuer, database and two containers. realm.py creates lab01 through lab16. Deliver each temporary account separately. Import only the public .workshop/keycloak/issuer.crt into a dedicated browser profile.

```bash
bash integrations/keycloak/configure.sh
```

**Example output**

```text
oauth.config.openshift.io/cluster
[{"name":"htpasswd","type":"HTPasswd"},{"name":"workshop","type":"OpenID"}]
```

Confirm that the original sign-in remains available.

```bash
bash integrations/keycloak/verify.sh
```

**Example output**

```text
true
true
clusteroperator.config.openshift.io/authentication condition met
```

Sign in from a separate browser.

In a new session choose workshop. Enrol lab01 in TOTP. Check the original administrator in another session. Compare the identities and assigned projects. If OAuth is unavailable during rollout, inspect the route, CA and controllers without disabling TLS checks.

Before cleanup.sh verify fallback login and set CONFIRM_CLUSTER_UID to the checked cluster object UID. Cleanup removes this provider and retains its database volume. Rotate the client in the IdP, synchronize the Secret from a private file and revoke the old value.

**Slide 4 · Check your project after sign-in**

![Check your project after sign-in](../../visuals/slides/en/4.jpg)

## Source files

[cleanup.sh](cleanup.sh) · [configure.sh](configure.sh) · [install.sh](install.sh) · [realm.py](realm.py) · [verify.sh](verify.sh)

[← 0.1 · Check the platform](../../lab-00-preparation/steps/01-check-the-platform/README.md) · [→ 0.2 · Install the platform](../../lab-00-preparation/steps/02-install-the-platform/README.md)
