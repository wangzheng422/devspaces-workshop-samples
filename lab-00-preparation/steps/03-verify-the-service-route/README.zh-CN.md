# 0.3 · 核对服务入口

[Lab 00 · 准备独立课堂](../../README.zh-CN.md) · [English](README.md) · [OpenShift Dev Spaces 实操课](../../../README.zh-CN.md)

平台管理员

![平台管理员 → OpenShift → Dev Spaces](../../diagram-zh.svg)

管理员从授课网络检查服务入口和合成仓库提交。

### 1. 查找浏览器入口和 Git 提交

```bash
make verify
```

**示例输出 · 实测节选**

```text
Succeeded devspacesoperator.v3.32.1
Succeeded devworkspace-operator.v1.1.1
Runtime 3.32.1 Active
https://devspaces.apps.ws.example.invalid
Verified Git https://order-git.apps.ws.example.invalid/a.git 1f37b4e2e95980030258f0efece203661875155f
Verified Git https://order-git.apps.ws.example.invalid/b.git 73bcaef057f99df3489f026e60c16c61ba7d5b44
Verified Git https://order-git.apps.ws.example.invalid/stacks.git 86b7268d46acbeaaa072acfab0fb0a2cbec82400
```

只替换了示例域名。

第一个网址是浏览器入口。后面三行分别给出仓库地址和提交号。把示例域名换成你自己的，提交号应与本次安装的 .workshop/resources.json 一致。

### 2. 直接读取平台状态和版本

```bash
oc -n openshift-devspaces get checluster devspaces \
  -o custom-columns='PHASE:.status.chePhase,VERSION:.status.cheVersion,URL:.status.cheURL'
```

**示例输出**

```text
PHASE    VERSION   URL
Active   3.32.1    https://devspaces.apps.ws.example.invalid
```

检查 PHASE 是否为 Active，URL 是否与上面的上面的 Dev Spaces 网址相同。字段为空时先等平台就绪。

### 3. 确认 Git 路由指向的服务

```bash
oc -n ds-workshop-lab5 get route lab5-sources \
  -o custom-columns='NAME:.metadata.name,HOST:.spec.host,SERVICE:.spec.to.name,TLS:.spec.tls.termination'
```

**示例输出**

```text
NAME           HOST                                SERVICE        TLS
lab5-sources   order-git.apps.ws.example.invalid   lab5-sources   edge
```

HOST 对应三个 Git 链接的主机名。创建工作区时粘贴完整的 a.git 地址。

![Installed Operators → Dev Spaces → 3.32.1](../../../visuals/screens/route.png)

实机局部 · Installed Operators → Dev Spaces → 3.32.1

**课件第 6 页 · 用真实账号验证入口**

![用真实账号验证入口](../../../visuals/slides/zh/6.jpg)

## 成功标志

平台为 Active，Git 提交匹配。分别记录浏览器和 Git 地址。

## 异常处理

排查 DNS、TLS 和 Git 根证书，不关闭证书校验。

[← 0.2 · 安装开发平台](../02-install-the-platform/README.zh-CN.md) · [→ 最终状态 · Lab 00 · 准备独立课堂](../../final-state/README.zh-CN.md)
