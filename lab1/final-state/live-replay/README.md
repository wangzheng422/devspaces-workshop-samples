# 本轮实机配置和读回

00:07 存储；00:28 Devfile 路径；01:10 复用；01:20 资源；01:30 remotes；01:43 Raw 编辑器；01:47 OpenCode。

工作区对象在运行时保存。历史验证依然保留在上一级索引。

## 工作区

- [lab1-default](./lab1-default/workspace.yaml) · [Pod](./lab1-default/pod.yaml)
- [lab1-nodejs](./lab1-nodejs/workspace.yaml) · [Pod](./lab1-nodejs/pod.yaml)
- [lab1-opencode](./lab1-opencode/workspace.yaml) · [Pod](./lab1-opencode/pod.yaml)
- [lab1-python](./lab1-python/workspace.yaml) · [Pod](./lab1-python/pod.yaml)
- [lab1-python-new](./lab1-python-new/workspace.yaml) · [Pod](./lab1-python-new/pod.yaml)
- [lab1-python-reuse](./lab1-python-reuse/workspace.yaml) · [Pod](./lab1-python-reuse/pod.yaml)
- [lab1-raw-editor](./lab1-raw-editor/workspace.yaml) · [Pod](./lab1-raw-editor/pod.yaml)
- [lab1-remotes](./lab1-remotes/workspace.yaml) · [Pod](./lab1-remotes/pod.yaml)
- [lab1-resources](./lab1-resources/workspace.yaml) · [Pod](./lab1-resources/pod.yaml)
- [lab1-resources-base](./lab1-resources-base/workspace.yaml) · [Pod](./lab1-resources-base/pod.yaml)
- [lab1-temporary](./lab1-temporary/workspace.yaml) · [Pod](./lab1-temporary/pod.yaml)

## 对应原生命令

```bash
PYTHON=/Users/zhengwan/.venvs/py312/bin/python ./setup-workshop.sh --lab 1
oc -n workshop-archive-devspaces get dw workshop-python -o yaml
oc -n openshift-devspaces get cm workshop-ai-tool-registry -o yaml
```

## 同一提交的四个工作区结果

| 入口 | 工作区 | UID | 运行输出 |
| --- | --- | --- | --- |
| python | `workshop-python` | `0daacda6-2829-4e41-a005-4fdbf79103a6` | `Workshop Python: 42` |
| python-reuse | `workshop-python` | `0daacda6-2829-4e41-a005-4fdbf79103a6` | `Workshop Python: 42` |
| python-new | `workshop-python-c6ot` | `b67b0771-8711-48a7-9387-062949bee8ae` | `Workshop Python: 42` |
| nodejs | `workshop-nodejs` | `004ec12c-5111-4ead-b21e-792215319de9` | `Workshop Node.js: 42` |

这四项使用同一公开 Git 提交。复用保留 UID，`new` 创建新的 UID。

## 文件

- [ai-tool-registry.yaml](ai-tool-registry.yaml)
- [before-query-index.json](before-query-index.json)
- [factory-comparison.json](factory-comparison.json)
- [factory-runtime-matrix.json](factory-runtime-matrix.json)
- [factory-urls.tsv](factory-urls.tsv)
- [inputs-factory-urls.tsv](inputs-factory-urls.tsv)
- [lab1-default/deploy.yaml](lab1-default/deploy.yaml)
- [lab1-default/git-revision.txt](lab1-default/git-revision.txt)
- [lab1-default/pod.yaml](lab1-default/pod.yaml)
- [lab1-default/pvc.yaml](lab1-default/pvc.yaml)
- [lab1-default/route.yaml](lab1-default/route.yaml)
- [lab1-default/svc.yaml](lab1-default/svc.yaml)
- [lab1-default/workspace-name.txt](lab1-default/workspace-name.txt)
- [lab1-default/workspace.yaml](lab1-default/workspace.yaml)
- [lab1-nodejs/deploy.yaml](lab1-nodejs/deploy.yaml)
- [lab1-nodejs/git-revision.txt](lab1-nodejs/git-revision.txt)
- [lab1-nodejs/pod.yaml](lab1-nodejs/pod.yaml)
- [lab1-nodejs/pvc.yaml](lab1-nodejs/pvc.yaml)
- [lab1-nodejs/result.txt](lab1-nodejs/result.txt)
- [lab1-nodejs/route.yaml](lab1-nodejs/route.yaml)
- [lab1-nodejs/stack.txt](lab1-nodejs/stack.txt)
- [lab1-nodejs/svc.yaml](lab1-nodejs/svc.yaml)
- [lab1-nodejs/workspace-name.txt](lab1-nodejs/workspace-name.txt)
- [lab1-nodejs/workspace.yaml](lab1-nodejs/workspace.yaml)
- [lab1-opencode/deploy.yaml](lab1-opencode/deploy.yaml)
- [lab1-opencode/opencode-version.txt](lab1-opencode/opencode-version.txt)
- [lab1-opencode/pod.yaml](lab1-opencode/pod.yaml)
- [lab1-opencode/pvc.yaml](lab1-opencode/pvc.yaml)
- [lab1-opencode/route.yaml](lab1-opencode/route.yaml)
- [lab1-opencode/svc.yaml](lab1-opencode/svc.yaml)
- [lab1-opencode/workspace-name.txt](lab1-opencode/workspace-name.txt)
- [lab1-opencode/workspace.yaml](lab1-opencode/workspace.yaml)
- [lab1-python-new/deploy.yaml](lab1-python-new/deploy.yaml)
- [lab1-python-new/git-revision.txt](lab1-python-new/git-revision.txt)
- [lab1-python-new/pod.yaml](lab1-python-new/pod.yaml)
- [lab1-python-new/pvc.yaml](lab1-python-new/pvc.yaml)
- [lab1-python-new/result.txt](lab1-python-new/result.txt)
- [lab1-python-new/route.yaml](lab1-python-new/route.yaml)
- [lab1-python-new/stack.txt](lab1-python-new/stack.txt)
- [lab1-python-new/svc.yaml](lab1-python-new/svc.yaml)
- [lab1-python-new/workspace-name.txt](lab1-python-new/workspace-name.txt)
- [lab1-python-new/workspace.yaml](lab1-python-new/workspace.yaml)
- [lab1-python-reuse/deploy.yaml](lab1-python-reuse/deploy.yaml)
- [lab1-python-reuse/git-revision.txt](lab1-python-reuse/git-revision.txt)
- [lab1-python-reuse/pod.yaml](lab1-python-reuse/pod.yaml)
- [lab1-python-reuse/pvc.yaml](lab1-python-reuse/pvc.yaml)
- [lab1-python-reuse/result.txt](lab1-python-reuse/result.txt)
- [lab1-python-reuse/route.yaml](lab1-python-reuse/route.yaml)
- [lab1-python-reuse/stack.txt](lab1-python-reuse/stack.txt)
- [lab1-python-reuse/svc.yaml](lab1-python-reuse/svc.yaml)
- [lab1-python-reuse/workspace-name.txt](lab1-python-reuse/workspace-name.txt)
- [lab1-python-reuse/workspace.yaml](lab1-python-reuse/workspace.yaml)
- [lab1-python/deploy.yaml](lab1-python/deploy.yaml)
- [lab1-python/git-revision.txt](lab1-python/git-revision.txt)
- [lab1-python/pod.yaml](lab1-python/pod.yaml)
- [lab1-python/pvc.yaml](lab1-python/pvc.yaml)
- [lab1-python/result.txt](lab1-python/result.txt)
- [lab1-python/route.yaml](lab1-python/route.yaml)
- [lab1-python/stack.txt](lab1-python/stack.txt)
- [lab1-python/svc.yaml](lab1-python/svc.yaml)
- [lab1-python/workspace-name.txt](lab1-python/workspace-name.txt)
- [lab1-python/workspace.yaml](lab1-python/workspace.yaml)
- [lab1-raw-editor/deploy.yaml](lab1-raw-editor/deploy.yaml)
- [lab1-raw-editor/pod.yaml](lab1-raw-editor/pod.yaml)
- [lab1-raw-editor/pvc.yaml](lab1-raw-editor/pvc.yaml)
- [lab1-raw-editor/route.yaml](lab1-raw-editor/route.yaml)
- [lab1-raw-editor/svc.yaml](lab1-raw-editor/svc.yaml)
- [lab1-raw-editor/workspace-name.txt](lab1-raw-editor/workspace-name.txt)
- [lab1-raw-editor/workspace.yaml](lab1-raw-editor/workspace.yaml)
- [lab1-remotes/deploy.yaml](lab1-remotes/deploy.yaml)
- [lab1-remotes/git-revision.txt](lab1-remotes/git-revision.txt)
- [lab1-remotes/pod.yaml](lab1-remotes/pod.yaml)
- [lab1-remotes/pvc.yaml](lab1-remotes/pvc.yaml)
- [lab1-remotes/remotes.txt](lab1-remotes/remotes.txt)
- [lab1-remotes/route.yaml](lab1-remotes/route.yaml)
- [lab1-remotes/svc.yaml](lab1-remotes/svc.yaml)
- [lab1-remotes/workspace-name.txt](lab1-remotes/workspace-name.txt)
- [lab1-remotes/workspace.yaml](lab1-remotes/workspace.yaml)
- [lab1-resources-base/deploy.yaml](lab1-resources-base/deploy.yaml)
- [lab1-resources-base/pod.yaml](lab1-resources-base/pod.yaml)
- [lab1-resources-base/pvc.yaml](lab1-resources-base/pvc.yaml)
- [lab1-resources-base/route.yaml](lab1-resources-base/route.yaml)
- [lab1-resources-base/svc.yaml](lab1-resources-base/svc.yaml)
- [lab1-resources-base/workspace-name.txt](lab1-resources-base/workspace-name.txt)
- [lab1-resources-base/workspace.yaml](lab1-resources-base/workspace.yaml)
- [lab1-resources/deploy.yaml](lab1-resources/deploy.yaml)
- [lab1-resources/pod.yaml](lab1-resources/pod.yaml)
- [lab1-resources/pvc.yaml](lab1-resources/pvc.yaml)
- [lab1-resources/route.yaml](lab1-resources/route.yaml)
- [lab1-resources/svc.yaml](lab1-resources/svc.yaml)
- [lab1-resources/workspace-name.txt](lab1-resources/workspace-name.txt)
- [lab1-resources/workspace.yaml](lab1-resources/workspace.yaml)
- [lab1-temporary/deploy.yaml](lab1-temporary/deploy.yaml)
- [lab1-temporary/git-revision.txt](lab1-temporary/git-revision.txt)
- [lab1-temporary/pod.yaml](lab1-temporary/pod.yaml)
- [lab1-temporary/pvc.yaml](lab1-temporary/pvc.yaml)
- [lab1-temporary/route.yaml](lab1-temporary/route.yaml)
- [lab1-temporary/svc.yaml](lab1-temporary/svc.yaml)
- [lab1-temporary/workspace-name.txt](lab1-temporary/workspace-name.txt)
- [lab1-temporary/workspace.yaml](lab1-temporary/workspace.yaml)
- [pinned-base-devfile.yaml](pinned-base-devfile.yaml)
- [pinned-nodejs-devfile.yaml](pinned-nodejs-devfile.yaml)
- [pinned-python-devfile.yaml](pinned-python-devfile.yaml)
- [pinned-raw-editor.yaml](pinned-raw-editor.yaml)
- [public-source-commits.tsv](public-source-commits.tsv)
