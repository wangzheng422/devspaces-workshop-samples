# Choose a deployment / 选择部署方式

| Mode | Owner and inputs | Entry |
|---|---|---|
| Minimal | Existing workspace service and approved Git URL. 开发者使用现有账号、平台和仓库。 | [Lab 01](../lab-01-first-workspace/README.md) |
| Enterprise | Platform team provides trusted identity, images, package mirrors, approved model endpoint and permissions. 企业团队负责这些已有服务。 | [Environment](README.md) |
| Full Lab | Isolated Linux helper, single-node OpenShift, private DNS, trusted CA, NFS CSI, administrative fallback and approved registry access. 独立教学环境从基础集群安装。 | [Lab 00](../lab-00-preparation/README.md) |

Use a dedicated host with oc, jq, git, GNU Make, Python 3.9+, PyYAML, OpenSSL, curl, Podman, tar and a browser that trusts the teaching CA. Open the console through the instructor network. Confirm both API and browser TLS before creating anything. Make changes only on the dedicated profile. The other two modes use the existing developer profile.

用平台负责人给出的 API 地址核对 oc 当前目标。使用现有服务时保留 developer 模式。课堂私有 DNS 由平台提供，示例为 api.ws.example.invalid 和 *.apps.ws.example.invalid。管理机使用受保护的管理员登录，浏览器与开发账号独立。若使用 SSH 隧道，在自己的电脑上执行以下命令，核对已登记的 SSH 主机指纹。浏览器使用 SOCKS5 地址 127.0.0.1 和 1080 端口，DNS 通过隧道解析。

On your computer, substitute the classroom SSH alias and verify its pinned host key. Use SOCKS5 at 127.0.0.1 port 1080 with remote DNS.

```bash
ssh -N -D 127.0.0.1:1080 -o ExitOnForwardFailure=yes workshop-helper
```

**Example output / 示例输出**

```text
(no output while the tunnel remains connected)
```

Trust only the designated public issuer. Never transfer private CA keys or credentials in handouts. 仅信任指定 CA 的公开证书，私钥和登录资料不得进入教材。
