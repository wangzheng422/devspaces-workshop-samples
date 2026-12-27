# 安装与回退边界

[进入 Lab 0](../lab-00-preparation/README.zh-CN.md) · [English](README.md)

在已有企业集群，默认使用只读 developer 模式，复用现有账号和平台。以下 dedicated 只适合全新的单节点教学集群。管理机需要 oc、git、jq、Bash、Python 3.9+ 和 PyYAML，必须已通过受保护会话登录。准备能访问目标服务的浏览器，以及运行 Java 17 和 Node.js 的工作区镜像。

1. 在仓库根目录执行 `cp -n environment/workshop.env.example workshop.env`，将 API_SERVER 填为 `oc whoami --show-server` 的实际输出。选择现有存储类和路由 CA，环境文件禁止写入密钥。使用 `make doctor` 核对 API、版本和存储，再用 `python3 tests/s0.py` 只读检查空白基线。
2. 先核对[镜像仓库条件](registry.md)。集成仓库为 Removed 且未设存储时，只能由存储管理员在隔离集群配置 RWX 仓库。外部 TOOLS_IMAGE 需使用完整 SHA-256，指定后跳过堆栈内的镜像构建和 Pipelines 安装。
3. 查看[订阅版本](bootstrap.yaml)。执行 `make install`，在 Console 审核准确的安装计划，每批准一次重新执行。只允许指定 CSV 集合，任何升级计划都另行审阅。APPROVE_PLANS=true 启用精确匹配审批。
4. 保存 a.git 第一次导入时的配置后再运行 `make publish-tools`。先核查镜像构建，再从新账号打开 a.git。若首次拉取先于授权，取 Dashboard 显示的命名空间和工作区名，执行 `make grant PROJECT=实际项目 WORKSPACE=实际工作区名`，再点原条目的 Open。外部镜像由管理员另行授权。
5. `make verify` 检查运行状态、Git 来源与配置。还需逐章核对真实用户操作。保留 .workshop 中的私有回执，禁止提交。
6. 备份个人工作，删除本次练习工作区后查看 `make status`。确认目标后执行 `CONFIRM_CLEANUP=实际运行号 make cleanup`。仅删除对应运行登记的应用对象。保留命名空间、Operator、存储、身份、仓库与手工资源。全量恢复应由基础设施负责人恢复 S0 并清点外部服务和数据。

V8 已在专用 SNO 实测基础安装与恢复。教学环境以外的组合单独验证。


## 专用环境预检

在管理机的全新仓库目录，使用以下命令替代手工创建 workshop.env。先把示例值替换为实际的基础设施输入。

```bash
export EXPECTED_API=https://api.ws.example.invalid:6443
export WORKSHOP_HELPER_IP=192.168.50.1
export WORKSHOP_CA=/etc/workshop/issuer.crt
bash environment/prepare.sh
```

**示例输出 · 格式示例，按实际结果核对**

```text
PASS API readiness
PASS 4.22.27
PASS no target CSVs
Dev Spaces stable devspacesoperator.v3.32.1
```

以 Red Hat 渠道和实际 InstallPlan 为准。新装完成后运行以下检查。DWO 是单独的依赖，不能从平台版本名推断。

```bash
python3 environment/verify-release.py
```

**示例输出 · 格式示例，按实际结果核对**

```text
devspaces devspacesoperator.v3.32.1 3.32.1 Succeeded
Subscription stable devspacesoperator.v3.32.1
Runtime 3.32.1 Active https://devspaces.apps.ws.example.invalid
```
