# 本轮实机配置和读回

00:07 Dashboard；00:50 README；01:17 PR；01:31 CI；02:58 模型配置；03:08 鉴权调用。

工作区对象在运行时保存。历史验证依然保留在上一级索引。

## 工作区

- [lab4-ci](./lab4-ci/workspace.yaml) · [Pod](./lab4-ci/pod.yaml)
- [lab4-pr-review](./lab4-pr-review/workspace.yaml) · [Pod](./lab4-pr-review/pod.yaml)
- [lab4-readme](./lab4-readme/workspace.yaml) · [Pod](./lab4-readme/pod.yaml)

## 对应原生命令

```bash
oc -n openshift-devspaces get cm workshop-getting-started-samples -o yaml
oc -n ds331-v3-runtime get job workshop-reproduce-ci -o yaml
oc -n ds331-v3-runtime get deployment,service workshop-model -o yaml
```

## 文件

- [before-query-index.json](before-query-index.json)
- [ci-failed-job.yaml](ci-failed-job.yaml)
- [ci-failed-output.txt](ci-failed-output.txt)
- [ci-failed-pods.yaml](ci-failed-pods.yaml)
- [ci-repaired-job.yaml](ci-repaired-job.yaml)
- [ci-repaired-output.txt](ci-repaired-output.txt)
- [ci-repaired-pods.yaml](ci-repaired-pods.yaml)
- [dashboard-card-data.json](dashboard-card-data.json)
- [dashboard-effective.yaml](dashboard-effective.yaml)
- [generated/factory-urls.tsv](generated/factory-urls.tsv)
- [generated/git-ci-job.yaml](generated/git-ci-job.yaml)
- [generated/repaired-job.yaml](generated/repaired-job.yaml)
- [lab4-ci/deploy.yaml](lab4-ci/deploy.yaml)
- [lab4-ci/git-revision.txt](lab4-ci/git-revision.txt)
- [lab4-ci/pod.yaml](lab4-ci/pod.yaml)
- [lab4-ci/pvc.yaml](lab4-ci/pvc.yaml)
- [lab4-ci/route.yaml](lab4-ci/route.yaml)
- [lab4-ci/svc.yaml](lab4-ci/svc.yaml)
- [lab4-ci/workspace-name.txt](lab4-ci/workspace-name.txt)
- [lab4-ci/workspace.yaml](lab4-ci/workspace.yaml)
- [lab4-dashboard.yaml](lab4-dashboard.yaml)
- [lab4-pr-review/deploy.yaml](lab4-pr-review/deploy.yaml)
- [lab4-pr-review/git-revision.txt](lab4-pr-review/git-revision.txt)
- [lab4-pr-review/pod.yaml](lab4-pr-review/pod.yaml)
- [lab4-pr-review/pvc.yaml](lab4-pr-review/pvc.yaml)
- [lab4-pr-review/route.yaml](lab4-pr-review/route.yaml)
- [lab4-pr-review/svc.yaml](lab4-pr-review/svc.yaml)
- [lab4-pr-review/workspace-name.txt](lab4-pr-review/workspace-name.txt)
- [lab4-pr-review/workspace.yaml](lab4-pr-review/workspace.yaml)
- [lab4-readme/deploy.yaml](lab4-readme/deploy.yaml)
- [lab4-readme/pod.yaml](lab4-readme/pod.yaml)
- [lab4-readme/pvc.yaml](lab4-readme/pvc.yaml)
- [lab4-readme/route.yaml](lab4-readme/route.yaml)
- [lab4-readme/svc.yaml](lab4-readme/svc.yaml)
- [lab4-readme/workspace-name.txt](lab4-readme/workspace-name.txt)
- [lab4-readme/workspace.yaml](lab4-readme/workspace.yaml)
- [model-client-secret-metadata.json](model-client-secret-metadata.json)
- [model-completion.json](model-completion.json)
- [model-deployment.yaml](model-deployment.yaml)
- [model-from-workspace.txt](model-from-workspace.txt)
- [model-health.json](model-health.json)
- [model-list.json](model-list.json)
- [model-pods.yaml](model-pods.yaml)
- [model-service.yaml](model-service.yaml)
- [model-sha256.txt](model-sha256.txt)
- [model-unauthorized-status.txt](model-unauthorized-status.txt)
- [model-unauthorized.json](model-unauthorized.json)
- [model-workspace-secret-metadata.json](model-workspace-secret-metadata.json)
