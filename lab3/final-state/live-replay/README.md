# 本轮实机配置和读回

00:07 JupyterLab 独立主机名；00:22 Notebook；00:35 Ops 同域入口；00:53 匿名对照。

工作区对象在运行时保存。历史验证依然保留在上一级索引。

## 工作区

- [lab3-jupyter](./lab3-jupyter/workspace.yaml) · [Pod](./lab3-jupyter/pod.yaml)
- [lab3-ops](./lab3-ops/workspace.yaml) · [Pod](./lab3-ops/pod.yaml)

## 对应原生命令

```bash
oc -n openshift-devspaces get cm workshop-jupyterlab-editor ds331-workshop-ops-cockpit-editor -o yaml
oc -n workshop-archive-devspaces get dw,pods,services,routes -o yaml
```

## 文件

- [before-query-index.json](before-query-index.json)
- [ds331-workshop-ops-cockpit-editor.yaml](ds331-workshop-ops-cockpit-editor.yaml)
- [factory-urls.tsv](factory-urls.tsv)
- [lab3-jupyter-editor.yaml](lab3-jupyter-editor.yaml)
- [lab3-jupyter/deploy.yaml](lab3-jupyter/deploy.yaml)
- [lab3-jupyter/pod.yaml](lab3-jupyter/pod.yaml)
- [lab3-jupyter/pvc.yaml](lab3-jupyter/pvc.yaml)
- [lab3-jupyter/route.yaml](lab3-jupyter/route.yaml)
- [lab3-jupyter/svc.yaml](lab3-jupyter/svc.yaml)
- [lab3-jupyter/workspace-name.txt](lab3-jupyter/workspace-name.txt)
- [lab3-jupyter/workspace.yaml](lab3-jupyter/workspace.yaml)
- [lab3-ops-editor.yaml](lab3-ops-editor.yaml)
- [lab3-ops/deploy.yaml](lab3-ops/deploy.yaml)
- [lab3-ops/pod.yaml](lab3-ops/pod.yaml)
- [lab3-ops/pvc.yaml](lab3-ops/pvc.yaml)
- [lab3-ops/route.yaml](lab3-ops/route.yaml)
- [lab3-ops/svc.yaml](lab3-ops/svc.yaml)
- [lab3-ops/workspace-name.txt](lab3-ops/workspace-name.txt)
- [lab3-ops/workspace.yaml](lab3-ops/workspace.yaml)
- [notebook-result.txt](notebook-result.txt)
- [ops-anonymous.txt](ops-anonymous.txt)
- [served-jupyter-editor-devfile.yaml](served-jupyter-editor-devfile.yaml)
- [served-ops-editor-devfile.yaml](served-ops-editor-devfile.yaml)
- [workshop-jupyterlab-editor.yaml](workshop-jupyterlab-editor.yaml)
