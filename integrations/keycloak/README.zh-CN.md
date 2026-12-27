# 0.1a · 登录课堂（可选）

[英文](README.md) · [Workshop](../../README.zh-CN.md) · [Lab 00](../../lab-00-preparation/README.zh-CN.md)

管理员在平台安装前选择登录入口。已有批准的身份源且能登录时，跳到 0.2。自建课堂先按环境准备页生成 workshop.env，再建立身份服务。若还要搭建 7.1a 的合成接口，保留本地签发材料。

管理员在私网 Linux 辅助机的仓库根目录执行。只用于独立课堂。企业已有 IdP 时跳过本节，向平台团队确认开发者个人项目与管理员恢复入口。

浏览器 → OpenShift OAuth → Keycloak workshop Realm → PostgreSQL。回调地址由当前集群 ingress 域构造，路径为 /oauth2callback/workshop。Client ID 为 ocp-workshop。保留原有 HTPasswd 管理员。

先按 Lab 00 的专用准备步骤完成环境检查。把示例 IP 换成辅助机私网网桥地址，集群节点和浏览器都必须能访问 TCP 9443。

自建课堂先执行[环境预检](../../environment/README.zh-CN.md)，只有管理员可以更改集群登录配置。使用临时身份，先在另一个浏览器验证备用登录。

```bash
export WORKSHOP_HELPER_IP=192.168.50.1
bash integrations/keycloak/install.sh
```

**示例输出**

```text
Generated 16 synthetic users, 1 OTP enrolment and one scoped OAuth client
server.crt: OK
/run/postgresql:5432 - accepting connections
true
```

install.sh 为本次课堂创建专用 CA、数据库和两个容器。realm.py 随机生成 lab01 到 lab16。每位参与者只接收自己的临时输入。将 .workshop/keycloak/issuer.crt 导入专用浏览器配置，仅共享公开 CA。

```bash
bash integrations/keycloak/configure.sh
```

**示例输出**

```text
oauth.config.openshift.io/cluster
[{"name":"htpasswd","type":"HTPasswd"},{"name":"workshop","type":"OpenID"}]
```

确认保留了原登录方式。

```bash
bash integrations/keycloak/verify.sh
```

**示例输出**

```text
true
true
clusteroperator.config.openshift.io/authentication condition met
```

用独立浏览器验证登录。

在全新会话选择 workshop。lab01 首次使用认证器注册 TOTP，另一个会话用现有管理员登录。核对两种身份和实际项目。身份切换期间若 OAuth 暂不可用，先查路由、CA 与控制器，禁止关闭 TLS 校验。

回退前确认原管理员可登录，人工核对目标 cluster UID，再设 CONFIRM_CLUSTER_UID 后运行 cleanup.sh。它仅撤回本次 IdP 并保留数据库卷。轮换时先在 IdP 生成新值，经受保护文件同步 Secret，再撤销旧值。

**课件第 4 页 · 登录后要确认个人项目归属**

![登录后要确认个人项目归属](../../visuals/slides/zh/4.jpg)

## 可检查的源文件

[cleanup.sh](cleanup.sh) · [configure.sh](configure.sh) · [install.sh](install.sh) · [realm.py](realm.py) · [verify.sh](verify.sh)

[← 0.1 · 检查平台](../../lab-00-preparation/steps/01-check-the-platform/README.zh-CN.md) · [→ 0.2 · 安装开发平台](../../lab-00-preparation/steps/02-install-the-platform/README.zh-CN.md)
