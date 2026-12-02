# 本轮实机配置和读回

00:07–00:41 CheCluster 默认值；00:48–01:05 Automount；01:05–01:22 清理设置。

工作区对象在运行时保存。历史验证依然保留在上一级索引。

## 工作区

该页的本轮结果见下方配置及原生命令输出。

## 对应原生命令

```bash
oc -n openshift-devspaces get checluster devspaces -o yaml
oc -n openshift-operators get devworkspaceoperatorconfig devworkspace-operator-config -o yaml
oc -n workshop-archive-policy get cm workshop-team-env workshop-gitconfig podman-fuse-storage-conf -o yaml
```

## 文件

- [after-restart-pod.yaml](after-restart-pod.yaml)
- [after-restart.txt](after-restart.txt)
- [after-update-cm.yaml](after-update-cm.yaml)
- [automount-inputs.yaml](automount-inputs.yaml)
- [before-query-index.json](before-query-index.json)
- [before-restart.txt](before-restart.txt)
- [lab0-checluster.yaml](lab0-checluster.yaml)
- [lab0-dwoc.yaml](lab0-dwoc.yaml)
- [scope-control-pod.yaml](scope-control-pod.yaml)
- [scope-control-runtime.txt](scope-control-runtime.txt)
- [scope-control-workspace.yaml](scope-control-workspace.yaml)
- [workshop-allow-pod.yaml](workshop-allow-pod.yaml)
- [workshop-allow-runtime.txt](workshop-allow-runtime.txt)
- [workshop-allow-workspace.yaml](workshop-allow-workspace.yaml)
