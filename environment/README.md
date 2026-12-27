# Operator and platform boundaries

Start with [Lab 00](../lab-00-preparation/README.md). Use an existing approved identity provider, DNS and storage class. For a fresh SNO, arrange these before the workshop. The dedicated path targets a disposable cluster. Do not use it to adopt a shared installation. The default developer profile is read-only. It requires an existing project and an instructor-provided Git URL.

1. Run `cp environment/workshop.env.example workshop.env` once, set API_SERVER to the output of `oc whoami --show-server`. Use your active oc session. The file contains only nonsecret settings. Use an approved CA file if the sample route has a private issuer.
2. For dedicated mode confirm 4.22.27, no prior subscriptions, the selected storage class and the [registry prerequisite](registry.md). The CLI needs git, jq, oc, Python 3.9+ and PyYAML. Approving a plan also requires permission in the two operator namespaces.
3. Inspect [the two subscriptions](bootstrap.yaml). The installer creates a separate operator group for Pipelines. With manual approval, run `make install`, inspect the plan in Console, approve only the specified CSVs and repeat until ready. Never approve an upgrade blindly. APPROVE_PLANS=true allows only exact matching manual plans. Do not edit the ledger.
4. Open the Git A URL printed by the installer before publishing defaults. Record its revision and UID. Then run `WITH_EDITOR_TOOLS=true make publish-tools`. Setting TOOLS_IMAGE uses an existing digest instead of installing Pipelines and building. Independent TaskRun validation still needs Pipelines.
5. Use `make grant PROJECT=your-project-devspaces WORKSPACE=actual-name` only for the dedicated build. This binds one workspace account to the tools image only. An early failed pull may require Open again. For external images arrange access separately.
6. Run `make verify` from a client able to reach the Git route, then follow the individual labs. This check covers services and configured values only. Check actual tools in each workspace.
7. Save work and stop and remove exercise entries via Dashboard. Review `make status`. Run `CONFIRM_CLEANUP=your-run-id make cleanup` only after review. It checks UIDs and ownership labels. It retains operator subscriptions, namespaces, storage, identities, registry and manually created resources. Revert manual exercises from their instructions. For full lab reset restore the isolated baseline using the infrastructure owner.

Core installation was tested on a dedicated single node. The CI checks do not provision a cluster.

## Dedicated preflight

Use this instead of manually creating workshop.env. Replace all three sample values on the dedicated helper in a fresh checkout.

```bash
export EXPECTED_API=https://api.ws.example.invalid:6443
export WORKSHOP_HELPER_IP=192.168.50.1
export WORKSHOP_CA=/etc/workshop/issuer.crt
bash environment/prepare.sh
```

**Example output · illustrative, check your own result**

```text
PASS API readiness
PASS 4.22.27
PASS no target CSVs
Dev Spaces stable devspacesoperator.v3.32.1
```

Read the Red Hat channel and the actual InstallPlan. After installation check the running service. Resolve DWO separately.

```bash
python3 environment/verify-release.py
```

**Example output · illustrative, check your own result**

```text
devspaces devspacesoperator.v3.32.1 3.32.1 Succeeded
Subscription stable devspacesoperator.v3.32.1
Runtime 3.32.1 Active https://devspaces.apps.ws.example.invalid
```
