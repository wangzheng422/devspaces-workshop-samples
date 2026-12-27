# OpenShift Dev Spaces 实操课

[English](README.md)

**Dev Spaces 3.32.1** 从一个 Git 地址进入合成订单项目，直到修复通过独立审核。在线演示只需浏览器。课后可在独立环境用自己的身份、存储和获批服务重做。

[平台准备](environment/README.zh-CN.md) · [讲师指南](instructor/README.zh-CN.md) · [启动链接](lab-02-factory-url/README.zh-CN.md)

[Keycloak](integrations/keycloak/README.zh-CN.md) · [OpenCode](integrations/opencode/README.zh-CN.md) · [OpenShell](integrations/openshell/README.zh-CN.md) · [合成接口](integrations/orders/README.zh-CN.md) · [部署选择](environment/profiles.md) · [Versions](integrations/versions.md)

## 按角色开始

**观看者** · 打开网站或阅读 Lab 01、02 和 04。观看不需要集群。

**开发者** · 已有开发平台时向讲师获取 Git A、B 地址，从 Lab 01 开始。

**管理员** · 先看 Lab 00。专用安装程序拒绝接管已有安装，推广前务必验证。

## 课程目录

- [Lab 00 · 准备独立课堂](lab-00-preparation/README.zh-CN.md) · 平台管理员

- [Lab 01 · 打开第一个工作区](lab-01-first-workspace/README.zh-CN.md) · 开发者

- [Lab 02 · 构造启动链接](lab-02-factory-url/README.zh-CN.md) · 开发者与讲师

- [Lab 03 · 统一企业工具](lab-03-enterprise-environment/README.zh-CN.md) · 管理员和开发者

- [Lab 04 · 修复一分钱误差](lab-04-java-development/README.zh-CN.md) · 开发者

- [Lab 05 · 恢复工作](lab-05-storage-lifecycle/README.zh-CN.md) · 开发者和存储管理员

- [Lab 06 · 用 Python 复算](lab-06-python-notebook/README.zh-CN.md) · 开发者和存储管理员

- [Lab 07 · 控制团队访问](lab-07-team-security/README.zh-CN.md) · 管理员和两个账号

- [Lab 08 · 审核 AI 修改](lab-08-ai-assisted-development/README.zh-CN.md) · 开发者和独立审核人

- [Lab 09 · 测算试点容量](lab-09-capacity-planning/README.zh-CN.md) · 讲师和平台负责人

## 本地验证与网站

```bash
python3 -m venv .workshop/venv && source .workshop/venv/bin/activate
```

**示例输出**

```text
（正常静默）
```

在新的 Linux 工作目录创建。

```bash
python3 -c "import sys; print(sys.prefix.split('/')[-1])"
```

**示例输出**

```text
venv
```

确认进入虚拟环境。

```bash
python3 -m pip install -r website/requirements.txt
```

**示例输出**

```text
Successfully installed markdown-it-py-3.0.0 PyYAML-6.0.2
```

已安装时可显示 Requirement already satisfied。

```bash
make test
```

**示例输出**

```text
2 failures -> 5 passes, altered tests rejected
Offline checks complete. Cluster acceptance remains separate.
```

静态检查不代表平台已安装。

```bash
make site
```

**示例输出**

```text
113 pages + 2 builders, local links OK
```

打开 dist/zh.html。检查需要 Python 3.9+、Git、Java 17、Node.js、Bash 及本机回环。检查不能证明集群安装成功。禁止提交环境文件、凭据、集群导出及真实业务源码。

## 在线与离线入口

[Workshop](https://wangzheng422.github.io/devspaces-workshop-samples/zh/) · [Factory URL](https://wangzheng422.github.io/devspaces-workshop-samples/classroom/factory-zh.html) · [Release](https://github.com/wangzheng422/devspaces-workshop-samples/releases)
