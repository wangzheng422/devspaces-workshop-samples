# 7.1 · 区分身份和授权

[Lab 07 · 控制团队访问](../../README.zh-CN.md) · [English](README.md) · [OpenShift Dev Spaces 实操课](../../../README.zh-CN.md)

管理员和两个账号

![工作区 → 出口策略 → 订单接口](../../diagram-zh.svg)

用两个合成账号核对各自项目。管理员用模拟身份检查指定教学对象。

```bash
oc whoami
```

**示例输出**

```text
admin
```

先用本次课堂的项目名和登录名设置变量。拒绝访问时，下一条检查会返回 no。

```bash
TEAM_B=lab06-devspaces
USER_A=lab07
oc -n "$TEAM_B" auth can-i get configmap/handbook --as="$USER_A"
```

**示例输出 · 预期失败**

```text
no
```

仅在专用课堂，先确认两个账号的项目和 API。核对 API 地址，把下方保留域名替换成管理员提供的地址，再执行。仅对没有 workshop-scope 标签的独立 B 项目执行。脚本创建并撤回临时授权，结束后删除本次添加的标签。

```bash
oc whoami --show-server
```

**示例输出**

```text
https://api.ws.example.invalid:6443
```

```bash
oc get ns -L workshop-scope
```

**示例输出 · 教学示例，节选**

```text
NAME              STATUS   AGE   WORKSHOP-SCOPE
lab06-devspaces   Active   10m   <none>
```

```bash
API_SERVER=https://api.ws.example.invalid:6443
export API_SERVER TEAM_B USER_A
test "$(oc whoami --show-server)" = "$API_SERVER" &&
oc label ns "$TEAM_B" workshop-scope=exercise &&
bash lab-07-team-security/permissions.sh &&
oc label ns "$TEAM_B" workshop-scope-
```

**示例输出 · V8 实测节选**

```text
namespace/lab06-devspaces labeled
no
configmap/handbook created
role.rbac.authorization.k8s.io/handbook-reader created
rolebinding.rbac.authorization.k8s.io/temporary-handbook created
yes
orders
rolebinding.rbac.authorization.k8s.io "temporary-handbook" deleted from lab06-devspaces namespace
no
Error from server (Forbidden): configmaps "handbook" is forbidden: User "lab07" cannot get resource "configmaps" in API group "" in the namespace "lab06-devspaces"
role.rbac.authorization.k8s.io "handbook-reader" deleted from lab06-devspaces namespace
configmap "handbook" deleted from lab06-devspaces namespace
namespace/lab06-devspaces unlabeled
```

示例使用 lab06-devspaces 与 lab07。最后的 Forbidden 表示撤权成功。

## 成功标志

记录临时授权前 no、授权时 yes、移除后 no。逐次对照实际读取。

## 异常处理

不能据此推断企业账号注销或已有连接立即断开。

[隔离订单接口](../02-isolate-the-order-api/README.zh-CN.md) · [最终状态](../../final-state/README.zh-CN.md)
