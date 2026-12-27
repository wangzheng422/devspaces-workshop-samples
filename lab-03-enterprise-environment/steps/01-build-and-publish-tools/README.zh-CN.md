# 3.1 · 构建与发布工具

[Lab 03 · 统一企业工具](../../README.zh-CN.md) · [English](README.md) · [OpenShift Dev Spaces 实操课](../../../README.zh-CN.md)

管理员和开发者

检查基础镜像时，先确定外部索引对应哪个 linux/amd64 子镜像。比对索引里的 dockerImageManifests[].digest 与内部基础标签的 image.metadata.name。最后单独核对构建输出、企业标签和 Pod 的镜像 SHA-256。

![PipelineRun → 镜像仓库 → 工具镜像](../../diagram-zh.svg)

保留普通仓库基线后先核对镜像仓库前提。管理员在仓库根目录执行，打开 Pipelines → PipelineRuns 和构建日志。

先完成 Lab 02，保存修改并停止基线工作区。共享配置同步可能重建 Pod。下方命令会自动发布。若改用 Console，在管理机运行 `WORKSHOP_CONSOLE=true make publish-tools`，按提示导入 .workshop/run.yaml。等构建结束，再把 .workshop/components.yaml 中的 defaultComponents 添加到 CheCluster → YAML → spec.devEnvironments。若 Save 报版本冲突，点 Reload，检查最新内容后只重做这一处修改。

```bash
make publish-tools
```

**示例输出 · 教学示例，节选**

```text
Default for new projects image-registry.openshift-image-registry.svc:5000/ds-workshop-lab5/enterprise-udi@sha256:7c5ee8733810e808657ed6f008ff8697aa9534e65fc467e1ec986077733e0d58
```

等上面的命令正常退出并打印 Default for new projects。管理员在同一目录核对下列两行完全一致后，才开始分配新工作区。镜像哈希值以现场构建为准。

```bash
jq -er .image .workshop/resources.json
oc -n openshift-devspaces get checluster devspaces -o json | jq -er '.spec.devEnvironments.defaultComponents[0].container.image'
```

**示例输出**

```text
image-registry.openshift-image-registry.svc:5000/ds-workshop-lab5/enterprise-udi@sha256:7c5ee8733810e808657ed6f008ff8697aa9534e65fc467e1ec986077733e0d58
image-registry.openshift-image-registry.svc:5000/ds-workshop-lab5/enterprise-udi@sha256:7c5ee8733810e808657ed6f008ff8697aa9534e65fc467e1ec986077733e0d58
```

```bash
oc -n ds-workshop-lab5 get pr
```

**示例输出 · V8 实测节选**

```text
NAME                  SUCCEEDED   REASON      STARTTIME   COMPLETIONTIME
lab5-build-udi-3321   True        Succeeded   4m13s       30s
```

```bash
oc -n ds-workshop-lab5 get istag enterprise-udi:3.32.1 -o jsonpath='{.image.metadata.name}{"\n"}'
```

**示例输出 · V8 实测节选**

```text
sha256:7c5ee8733810e808657ed6f008ff8697aa9534e65fc467e1ec986077733e0d58
```

讲师可选择 Console 操作。用 `WORKSHOP_CONSOLE=true make publish-tools` 替换上面的第一条命令。等提示后，在构建项目点 Import YAML，粘贴 .workshop/run.yaml 并点 Create。构建完成后，等下一条提示，在 openshift-devspaces 打开 CheCluster devspaces 的 YAML。只把 .workshop/components.yaml 里的 defaultComponents 列表加入 spec.devEnvironments 并保存。脚本分别等待 15 分钟，检查同一对象和实际回读。手工创建的 PipelineRun 须单独清理。

## 成功标志

将 IMAGE_DIGEST 与镜像标签、CheCluster.spec.devEnvironments.defaultComponents[0].container.image 比对。外部镜像模式跳过构建。

## 异常处理

重试前检查 Buildah 和基础镜像拉取权限。失败的运行需要新名称。

[授权工具镜像](../02-authorize-the-tools-image/README.zh-CN.md) · [最终状态](../../final-state/README.zh-CN.md)
