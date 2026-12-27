# 8.4 · 独立沙箱验证（选修）

[英文](README.md) · [Workshop](../../README.zh-CN.md) · [Lab 08](../../lab-08-ai-assisted-development/README.zh-CN.md)

可直接进入最终状态。选修需要 7.1a 对照服务和通过审核的四份文件。助手仍在工作区，独立沙箱只运行交接任务，执行后必须核对回读。

管理员在隔离课堂的辅助机执行，需要 Helm 所需的出站访问和独立的构建项目。默认工作区不依赖此步骤。助手留在工作区，脚本向独立沙箱转交四份已审核文件。

Controller → Gateway → Supervisor → Sandbox。先检查平台没有现存的 Agent Sandbox 控制器。脚本只用于空白专机。下载锁定版本，校验后用上游源码生成 Chart。

```bash
bash integrations/openshell/fetch.sh
```

**示例输出**

```text
helm.tgz: OK
openshell.tar.gz: OK
sandbox.yaml: OK
os-source.tgz: OK
openshell 0.1.14
```

完成 Lab 03 企业镜像和 Lab 07 受限服务。使用独立 PostgreSQL 和 mTLS。本实验数据库是临时的。SCC 覆盖使用命名空间分配的身份，镜像授权限定在企业镜像。

```bash
bash integrations/openshell/controls.sh sandbox-install
```

**示例输出**

```text
openshell 0.1.14
```

核对 CLI 版本。

```bash
bash integrations/openshell/controls.sh sandbox-attach
```

**示例输出**

```text
No sandboxes found.
Policy is valid (offline): ds07-policy.yaml
```

确认连接和策略。

沙箱任务使用临时 emptyDir。删除 Pod 前先导出审核过的文件。开发工作区保留独立的存储配置。

```bash
bash integrations/openshell/create-sandbox.sh ds07-task905
```

**示例输出**

```text
NAME          PHASE
ds07-task905  Ready
```

执行前完成助手提案审核。核对合成包仓允许、对照服务拒绝、原始两条失败、修复后五项通过和文件字节一致。独立 CI 仍须执行。

```bash
bash integrations/openshell/verify.sh
```

**示例输出**

```text
FAIL  129.99 + 0.015   expected 130.01   actual 130.00
PASS  129.99 + 0.015   expected 130.01   actual 130.01
ALLOWED GET http://lab5-mirror.ds-workshop-lab5.svc.cluster.local:8080/healthz
DENIED negative-control.ds-workshop-lab5.svc.cluster.local
```

收尾时先核对并删除自己的沙箱，检查导出的文件，再按 cleanup.sh 的范围卸载实例。控制器与 CRD 由它们的所有者另行审查。未验证自动委派或完整 IDE 托管。

**课件第 66 页 · 独立沙箱是可选的任务边界**

![独立沙箱是可选的任务边界](../../visuals/slides/zh/66.jpg)

## 可检查的源文件

[cleanup.sh](cleanup.sh) · [controls.sh](controls.sh) · [create-sandbox.sh](create-sandbox.sh) · [fetch.sh](fetch.sh) · [os-db.sh](os-db.sh) · [verify.sh](verify.sh)

[← 8.3 · 在工作区外独立验证](../../lab-08-ai-assisted-development/steps/03-verify-outside-the-workspace/README.zh-CN.md) · [→ 最终状态 · Lab 08 · 审核 AI 修改](../../lab-08-ai-assisted-development/final-state/README.zh-CN.md)
