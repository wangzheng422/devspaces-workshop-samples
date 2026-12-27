# 3.1 · 构建与发布工具

[Lab 03 · 统一企业工具](../../README.zh-CN.md) · [English](README.md) · [OpenShift Dev Spaces 实操课](../../../README.zh-CN.md)

管理员和开发者

检查基础镜像时，先确定外部索引对应哪个 linux/amd64 子镜像。比对索引里的 dockerImageManifests[].digest 与内部基础标签的 image.metadata.name。最后单独核对构建输出、企业标签和 Pod 的镜像 SHA-256。

![PipelineRun → 镜像仓库 → 工具镜像](../../diagram-zh.svg)

保留普通仓库基线后先核对镜像仓库前提。管理员在仓库根目录执行，打开 Pipelines → PipelineRuns 和构建日志。

先完成 Lab 02，保存修改并停止基线工作区。共享配置同步可能重建 Pod。下方命令会自动发布。若改用 Console，在管理机运行 `WITH_EDITOR_TOOLS=true WORKSHOP_CONSOLE=true make publish-tools`，按提示导入 .workshop/run.yaml。等构建结束，再把 .workshop/components.yaml 中的 defaultComponents 添加到 CheCluster → YAML → spec.devEnvironments。若 Save 报版本冲突，点 Reload，检查最新内容后只重做这一处修改。

先审核 [工具清单](../../ecosystem/extensions.lock.json)。此选项为 3.5 把获准的 VSIX 与订单示例预置到工具镜像。构建需要 Open VSX 与 npm。只使用基础工具时省略 WITH_EDITOR_TOOLS 并跳过扩展配置。

下方实测哈希值是基础订单课堂的构建示例。启用扩展包后会生成新的企业镜像，请比较自己同一次构建的完整输出，不要照抄样例值。

![构建项目 → Import YAML → PipelineRun → Create](../../../visuals/screens/fields.png)

实机局部 · 构建项目 → Import YAML → PipelineRun → Create

**课件第 17 页 · 把工具版本变成可追溯的构建**

![把工具版本变成可追溯的构建](../../../visuals/slides/zh/17.jpg)

```bash
WITH_EDITOR_TOOLS=true make publish-tools
```

**示例输出 · 实测节选**

```text
Default for new projects image-registry.openshift-image-registry.svc:5000/ds-workshop-lab5/enterprise-udi@sha256:4e5a36057ffb9f0ae553a3cbc81fc043c74b8c6839dd892d933c6612d482dfe9
```

等命令成功退出，再核对记录。镜像哈希值会随构建改变。

等上面的命令正常退出并打印 Default for new projects。管理员在同一目录核对下列两行完全一致后，才开始分配新工作区。镜像哈希值以现场构建为准。

![PipelineRun → Succeeded → True](../../../visuals/screens/build.png)

实机局部 · PipelineRun → Succeeded → True

**课件第 18 页 · 从构建记录追到镜像仓库**

![从构建记录追到镜像仓库](../../../visuals/slides/zh/18.jpg)

```bash
jq -er .image .workshop/resources.json
```

**示例输出 · 实测节选**

```text
image-registry.openshift-image-registry.svc:5000/ds-workshop-lab5/enterprise-udi@sha256:4e5a36057ffb9f0ae553a3cbc81fc043c74b8c6839dd892d933c6612d482dfe9
```

记录安装器选择的镜像。

![CheCluster → YAML → 保存 → 重新加载](../../../visuals/screens/saved.png)

实机局部 · CheCluster → YAML → 保存 → 重新加载

**课件第 19 页 · 把企业镜像设为默认值**

![把企业镜像设为默认值](../../../visuals/slides/zh/19.jpg)

```bash
oc -n openshift-devspaces get checluster devspaces -o json | jq -er '.spec.devEnvironments.defaultComponents[0].container.image'
```

**示例输出 · 实测节选**

```text
image-registry.openshift-image-registry.svc:5000/ds-workshop-lab5/enterprise-udi@sha256:4e5a36057ffb9f0ae553a3cbc81fc043c74b8c6839dd892d933c6612d482dfe9
```

两行必须一致，冲突时先重载。

```bash
oc -n ds-workshop-lab5 get pr
```

**示例输出**

```text
NAME                               SUCCEEDED   REASON    STARTTIME   COMPLETIONTIME
lab5-build-udi-3321-39b7faa0cbb8   True        Succeeded   4m        30s
```

选择本次实际运行编号，确认 Succeeded。

```bash
oc -n ds-workshop-lab5 get istag enterprise-udi:3.32.1 -o jsonpath='{.image.metadata.name}{"\n"}'
```

**示例输出 · 实测节选**

```text
sha256:4e5a36057ffb9f0ae553a3cbc81fc043c74b8c6839dd892d933c6612d482dfe9
```

与流水线输出 IMAGE_DIGEST 比较。

讲师可选择 Console 操作。用 `WITH_EDITOR_TOOLS=true WORKSHOP_CONSOLE=true make publish-tools` 替换上面的第一条命令。等提示后，在构建项目点 Import YAML，粘贴 .workshop/run.yaml 并点 Create。构建完成后，等下一条提示，在 openshift-devspaces 打开 CheCluster devspaces 的 YAML。只把 .workshop/components.yaml 里的 defaultComponents 列表加入 spec.devEnvironments 并保存。脚本分别等待 15 分钟，检查同一对象和实际回读。手工创建的 PipelineRun 须单独清理。

## 成功标志

将 IMAGE_DIGEST 与镜像标签、CheCluster.spec.devEnvironments.defaultComponents[0].container.image 比对。外部镜像模式跳过构建。

## 异常处理

重试前检查 Buildah 和基础镜像拉取权限。失败的运行需要新名称。

[← Lab 03 · 统一企业工具](../../README.zh-CN.md) · [→ 3.2 · 授权工具镜像](../02-authorize-the-tools-image/README.zh-CN.md)
