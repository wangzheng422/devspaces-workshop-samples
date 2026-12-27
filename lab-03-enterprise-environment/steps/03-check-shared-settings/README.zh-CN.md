# 3.3 · 检查共享配置

[Lab 03 · 统一企业工具](../../README.zh-CN.md) · [English](README.md) · [OpenShift Dev Spaces 实操课](../../../README.zh-CN.md)

管理员和开发者

![PipelineRun → 镜像仓库 → 工具镜像](../../diagram-zh.svg)

在工具终端检查文件与环境变量。Maven 使用 -s settings.xml，npm 和 pip 查看两个注入变量。

```bash
ls -A1 /opt/workshop-baseline
```

**示例输出 · 教学示例，节选**

```text
.npmrc
pip.conf
settings.xml
```

```bash
printenv NPM_CONFIG_USERCONFIG PIP_CONFIG_FILE
```

**示例输出 · V8 实测节选**

```text
/opt/workshop-baseline/.npmrc
/opt/workshop-baseline/pip.conf
```

```bash
cat /.agent/REVISION
```

**示例输出 · V8 实测节选**

```text
2d028c612536d94c6c8fce20e658c3229b388c70
```

```bash
sha256sum /.agent/AGENTS.md
```

**示例输出 · V8 实测节选**

```text
9aaaf4f4f136d510461c0eec208e834eb7b69a7c392abcb672c00c27fd673309  /.agent/AGENTS.md
```

在管理机仓库根目录，先切换到刚才的个人项目。从第一条输出选择该工作区正在运行的 Pod 名，输入后回车。探针需要容器内有 Maven、npm 和 pip。

```bash
oc get pods -l controller.devfile.io/devworkspace_id
```

**示例输出**

```text
NAME                                         READY   STATUS    RESTARTS   AGE
workspacef2cf020b8041426c-7978c66d84-7hl7j   2/2     Running   0          4m
```

```bash
read -r POD
printf '%s\n' "$POD"
```

**示例输出**

```text
workspacef2cf020b8041426c-7978c66d84-7hl7j
```

```bash
oc exec -i "$POD" -c tools -- sh -ec 'test ! -e /tmp/ds07-probe.xml && cat > /tmp/ds07-probe.xml' < shared/services/probe-pom.xml &&
oc exec -i "$POD" -c tools -- bash -s < environment/packages.sh
```

**示例输出 · V8 实测节选**

```text
Maven  OK  workspace-baseline-1.0.0.jar
lab5-workspace-baseline-1.0.0.tgz
npm    OK  lab5-workspace-baseline-1.0.0.tgz
pip    OK  lab5_workspace_baseline-1.0.0-py3-none-any.whl
```

预期 Maven、npm、pip 各输出 OK。若同名文件已存在，先核对归属，勿覆盖。此探针使用合成包服务。

## 成功标志

比较平台与个人项目的 lab5-client-files、lab5-client-env、lab5-agent-release，再验证实际下载。

## 异常处理

文件挂载不等于助手读取了指令，客户端发现机制单独验证。

[授权工具镜像](../02-authorize-the-tools-image/README.zh-CN.md) · [比较项目例外](../04-check-repository-exceptions/README.zh-CN.md) · [最终状态](../../final-state/README.zh-CN.md)
