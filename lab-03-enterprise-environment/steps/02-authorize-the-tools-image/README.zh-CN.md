# 3.2 · 授权工具镜像

[Lab 03 · 统一企业工具](../../README.zh-CN.md) · [English](README.md) · [OpenShift Dev Spaces 实操课](../../../README.zh-CN.md)

管理员和开发者

在学员点击前，专用集群管理员可以在另一终端运行 `python3 environment/prepare-seats.py lab05`。lab05 是示例账号，替换为本次分配的合成账号。脚本等待工作区服务账号出现，再仅授权其读取企业镜像。此时不要同时运行其他写入安装记录的命令。若发生 ImagePullBackOff，确认授权完成后从原条目 Open。

![PipelineRun → 镜像仓库 → 工具镜像](../../diagram-zh.svg)

若已启动自动授权，不必重复手工授权。使用新账号导入 a.git，从 Dashboard 取得实际项目和工作区名称。仅在构建了内部镜像时，由管理员运行授权。

```bash
oc get dw -A
```

**示例输出**

```text
NAMESPACE         NAME     DEVWORKSPACE ID             PHASE
lab05-devspaces   a-9qtu   workspacee6e357663abc40a5   Running
```

把实际的 NAMESPACE 和 NAME 赋给 PROJECT 和 WORKSPACE。

```bash
make grant PROJECT="$PROJECT" WORKSPACE="$WORKSPACE"
```

**示例输出**

```text
Created ds-workshop-lab5/rolebinding/read-workspacee6e357663abc40a5
```

只授权指定工作区的服务账号。

```bash
oc -n "$PROJECT" get pods -l controller.devfile.io/devworkspace_id -o jsonpath='{range .items[*].status.containerStatuses[?(@.name=="tools")]}{.imageID}{"\n"}{end}'
```

**示例输出**

```text
image-registry.openshift-image-registry.svc:5000/ds-workshop-lab5/enterprise-udi@sha256:4e5a36057ffb9f0ae553a3cbc81fc043c74b8c6839dd892d933c6612d482dfe9
```

![新账号 → 导入 a.git → Terminal → New Terminal](../../../visuals/screens/tools.png)

实机局部 · 新账号 → 导入 a.git → Terminal → New Terminal

**课件第 20 页 · 用同一提交核对新环境**

![用同一提交核对新环境](../../../visuals/slides/zh/20.jpg)

## 成功标志

如果工作区已停止，重新 Open。将 tools 的镜像 SHA-256 与构建输出比对，再检查 copilot --version。

## 异常处理

不要给全部项目开放拉取权限。重建工作区后重新核实服务账号。

[← 3.1 · 构建与发布工具](../01-build-and-publish-tools/README.zh-CN.md) · [→ 3.3 · 检查共享配置](../03-check-shared-settings/README.zh-CN.md)
