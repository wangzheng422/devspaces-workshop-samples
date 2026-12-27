# Optional isolated checks

Keep the IDE and OpenCode in the user project. The platform owner maintains an independent sandbox service and a supervisor outside the task. A script can transfer the four named synthetic files after approval. Never mount the user's home, real repository, model secrets or kubeconfig. Run only the reviewed exercise with the original tests. Compare the returned bytes and run independent CI. Traditional development needs no sandbox.

The policy is illustrative. Resolve the approved mirror service address before linting it. Use a pre-approved, separately installed gateway, its matching CLI and an isolated runtime. This repository does not create privileged controllers. Do not install the sample policy on a shared tenant without review.

```bash
service=$(oc -n ds-workshop-lab5 get svc lab5-mirror -o jsonpath='{.spec.clusterIP}')
test -n "$service"
sed "s/@SERVICE_IP@/$service/g" lab-08-ai-assisted-development/sandbox-policy.yaml.in > .workshop/policy.yaml
openshell policy lint .workshop/policy.yaml
```

**Example output**

```text
Policy is valid (offline): .workshop/policy.yaml
Gateway checks for providers, external middleware, images and drivers are not run.
```

Policy syntax alone does not prove runtime isolation. Verify allowed and denied destinations using approved fixtures. Whole-workspace hosting and automatic delegation are not claimed.
