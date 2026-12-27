# 3.3 · 检查共享配置

[Lab 03 · 统一企业工具](../../README.zh-CN.md) · [English](README.md) · [OpenShift Dev Spaces 实操课](../../../README.zh-CN.md)

管理员和开发者

![PipelineRun → 镜像仓库 → 工具镜像](../../diagram-zh.svg)

在工具终端检查文件与环境变量。Maven 使用 -s settings.xml，npm 和 pip 查看两个注入变量。

管理员在 openshift-devspaces 查看三个 ConfigMap。标签决定同步，注解决定挂载方式。随后在个人项目检查副本，在 tools 终端验证客户端实际使用了对应文件。

| ConfigMap | controller.devfile.io/mount-as | controller.devfile.io/mount-path | data |
|---|---|---|---|
| lab5-client-files | file | /opt/workshop-baseline | settings.xml, .npmrc, pip.conf |
| lab5-client-env | env | — | NPM_CONFIG_USERCONFIG, PIP_CONFIG_FILE, COPILOT_CUSTOM_INSTRUCTIONS_DIRS |
| lab5-agent-release | file | /.agent | REVISION, AGENTS.md |

```yaml
metadata:
  labels:
    app.kubernetes.io/part-of: che.eclipse.org
    app.kubernetes.io/component: workspaces-config
    controller.devfile.io/mount-to-devworkspace: "true"
    controller.devfile.io/watch-configmap: "true"
  annotations:
    controller.devfile.io/mount-as: file
    controller.devfile.io/mount-path: /opt/workshop-baseline
```

![共享变量在平台项目中的实际配置。](../../../visuals/screens/common.png)

共享变量在平台项目中的实际配置。

```bash
oc -n openshift-devspaces get cm lab5-client-files lab5-client-env lab5-agent-release -o name
```

**示例输出**

```text
configmap/lab5-client-files
configmap/lab5-client-env
configmap/lab5-agent-release
```

将命令中的项目替换成学员实际 Namespace，再检查一次。

```bash
oc -n openshift-devspaces get cm lab5-client-env -o json | jq -r '.data.NPM_CONFIG_USERCONFIG,.data.PIP_CONFIG_FILE,.data.COPILOT_CUSTOM_INSTRUCTIONS_DIRS'
```

**示例输出**

```text
/opt/workshop-baseline/.npmrc
/opt/workshop-baseline/pip.conf
/.agent
```

Maven 在命令中用 -s 或 --settings 指定 settings.xml。npm 和 pip 分别读取上述路径。最后一行仅指定指令目录，不证明助手已加载。

```bash
ls -A1 /opt/workshop-baseline
```

**示例输出**

```text
.npmrc
pip.conf
settings.xml
```

```bash
printenv NPM_CONFIG_USERCONFIG PIP_CONFIG_FILE
```

**示例输出 · 实测节选**

```text
/opt/workshop-baseline/.npmrc
/opt/workshop-baseline/pip.conf
```

必须与挂载目录一致。

```bash
cat /.agent/REVISION
```

**示例输出 · 实测节选**

```text
2d028c612536d94c6c8fce20e658c3229b388c70
```

记录共享版本。

```bash
sha256sum /.agent/AGENTS.md
```

**示例输出 · 实测节选**

```text
9aaaf4f4f136d510461c0eec208e834eb7b69a7c392abcb672c00c27fd673309  /.agent/AGENTS.md
```

哈希值相同只证明文件相同。

在管理机仓库根目录，先切换到刚才的个人项目。从第一条输出选择该工作区正在运行的 Pod 名，输入后回车。探针需要容器内有 Maven、npm 和 pip。

```bash
oc get pods -l controller.devfile.io/devworkspace_id
```

**示例输出**

```text
NAME                                         READY   STATUS    RESTARTS   AGE
workspacee6e357663abc40a5-7978c66d84-7hl7j   2/2     Running   0          4m
```

```bash
read -r POD
printf '%s\n' "$POD"
```

**示例输出**

```text
workspacee6e357663abc40a5-7978c66d84-7hl7j
```

```bash
oc exec -i "$POD" -c tools -- sh -ec 'test ! -e /tmp/ds07-probe.xml && cat > /tmp/ds07-probe.xml' < shared/services/probe-pom.xml
```

**示例输出**

```text
（正常静默）
```

探针文件只需上传一次。

```bash
oc exec "$POD" -c tools -- sh -c 'test -s /tmp/ds07-probe.xml && echo ready'
```

**示例输出**

```text
ready
```

文件存在后再下载依赖。

```bash
oc exec -i "$POD" -c tools -- bash -s < environment/packages.sh
```

**示例输出 · 实测节选**

```text
Maven  OK  workspace-baseline-1.0.0.jar
npm    OK  lab5-workspace-baseline-1.0.0.tgz
pip    OK  lab5_workspace_baseline-1.0.0-py3-none-any.whl
```

三项客户端都必须成功。

预期 Maven、npm、pip 各输出 OK。若同名文件已存在，先核对归属，勿覆盖。此探针使用合成包服务。

![ConfigMap → /opt/workshop-baseline → Maven / npm / pip](../../../visuals/screens/packages.png)

实机局部 · ConfigMap → /opt/workshop-baseline → Maven / npm / pip

**课件第 21 页 · 挂载配置后，还要真实下载**

![挂载配置后，还要真实下载](../../../visuals/slides/zh/21.jpg)

## 成功标志

比较平台与个人项目的 lab5-client-files、lab5-client-env、lab5-agent-release，再验证实际下载。

## 异常处理

文件挂载不等于助手读取了指令，客户端发现机制单独验证。

[← 3.2 · 授权工具镜像](../02-authorize-the-tools-image/README.zh-CN.md) · [→ 3.4 · 比较项目例外](../04-check-repository-exceptions/README.zh-CN.md)
