# 0.2 · 安装开发平台

[Lab 00 · 准备独立课堂](../../README.zh-CN.md) · [English](README.md) · [OpenShift Dev Spaces 实操课](../../../README.zh-CN.md)

平台管理员

![平台管理员 → OpenShift → Dev Spaces](../../diagram-zh.svg)

在仓库根目录复制环境样例。填写 PROFILE=dedicated、实际 API_SERVER 和存储类。私有路由填写 INGRESS_CA 公共证书路径。每次运行后检查安装计划。

```bash
cp -n environment/workshop.env.example workshop.env
test -s workshop.env && echo 'workshop.env ready'
```

**示例输出**

```text
workshop.env ready
```

**先停在这里。** 编辑 workshop.env，填写真实 API 地址、存储类和 dedicated 模式，保存后再继续。

```bash
make doctor
```

**示例输出 · V8 实测节选**

```text
Local CLI tools present. No cluster changes.
API, cluster version, storage and namespace permission OK
```

```bash
make plan
```

**示例输出 · V8 实测，域名已替换**

```text
Profile: dedicated API: https://api.ws.example.invalid:6443 storage: nfs-csi
Dedicated only: namespaces, pinned manual subscriptions, CheCluster, sample Git and mirror. Additional step: publish-tools. No live changes.
```

```bash
make install
```

**示例输出 · V8 实测节选**

```text
Created /namespace/ds-workshop-lab5
Created /namespace/openshift-devspaces
Created openshift-operators/subscriptions.operators.coreos.com/ds07-devspaces
Review install-272l4 in Console → Ecosystem → Installed Operators. Approve the pinned versions, then repeat make install.
```

手工审批模式会在这里暂停。安装计划名每次不同。先核对版本并批准，再重跑，直到出现仓库地址。

```bash
make install
```

**示例输出 · V8 实测，域名已替换**

```text
deployment "lab5-sources" successfully rolled out
Input A https://order-git.apps.ws.example.invalid/a.git B https://order-git.apps.ws.example.invalid/b.git Stacks https://order-git.apps.ws.example.invalid/stacks.git
deployment "lab5-mirror" successfully rolled out
Capture the plain Git A baseline before make publish-tools.
```

## 成功标志

核对 Red Hat stable 当前 Dev Spaces、安装计划内实际 DWO 版本和 Pipelines 1.25.0。每次批准后重新执行 make install，直到显示 A 和 B 仓库。

## 异常处理

版本不一致就停止。已有平台使用开发者模式和预置项目。

[检查平台](../01-check-the-platform/README.zh-CN.md) · [核对服务入口](../03-verify-the-service-route/README.zh-CN.md) · [最终状态](../../final-state/README.zh-CN.md)
