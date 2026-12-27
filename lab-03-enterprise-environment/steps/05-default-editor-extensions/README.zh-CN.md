# 3.5 · 让新工作区自动获得两个扩展

[Lab 03](../../README.zh-CN.md) · [English](README.md) · [Workshop](../../../README.zh-CN.md)

管理员统一提供两个 VSIX。新用户无需点 Install，输入 dsorder 展开订单，改正无效币种。

![两个全局 ConfigMap → Code - OSS](distribution-zh.svg)

## 先确认扩展来自哪里

在专用课堂中，先用基线账号打开无 Devfile 的 a.git。按 Ctrl+Shift+X，搜索 `@installed Workshop`。应显示 No extensions found。在工作区终端运行以下命令。

```bash
cd /projects/a
git ls-tree -r --name-only HEAD
printenv DEFAULT_EXTENSIONS || echo unset
```

**示例输出**

```text
Order.java
OrderTest.java
Preview.java
marker.txt
test.sh
unset
```

这里没有 .vscode/extensions.json、安装脚本或个人预装。Open VSX 提供可供搜索的目录。项目推荐、手工点 Install 和平台分发是三条不同路径。

## 管理员准备并发布

在仓库根目录用 Python 3 和 PyYAML 打包两份声明式扩展。它们只包含 JSON 贡献点，不执行激活脚本。先保存已有工作区，配置同步可能触发 Pod 重建。

```bash
python3 lab-03-enterprise-environment/extensions/build.py
```

**示例输出**

```text
9ec5094d486bd9a7688d667639e0b60b10b1101956197fd0039ca18dfaba32ff order-snippets.vsix
9ea9655a282f98cc1c6c00b27a5d5ea04e1af76637ab642d4031d0dd2fbf7262 order-schema.vsix
/opt/training-extensions/order-snippets.vsix;/opt/training-extensions/order-schema.vsix
```

在 OpenShift Console 切换到 openshift-devspaces，点 + → Import YAML。先粘贴 .workshop/extensions/training-vsix.yaml，点 Create。再对 training-editor-env.yaml 重复。若已有同名对象，停止并核对归属。命令行等价操作如下，二选一。

```bash
oc create -f .workshop/extensions/training-vsix.yaml
oc create -f .workshop/extensions/training-editor-env.yaml
```

**示例输出**

```text
configmap/training-vsix created
configmap/training-editor-env created
```

两个 ConfigMap 都用以下标签。平台同步到个人项目，DevWorkspace Operator 将 binaryData 挂为文件，把第二个对象的 data 注入容器环境。

```yaml
metadata:
  labels:
    app.kubernetes.io/part-of: che.eclipse.org
    app.kubernetes.io/component: workspaces-config
    controller.devfile.io/mount-to-devworkspace: "true"
    controller.devfile.io/watch-configmap: "true"
```

第一个对象的 metadata.annotations 中，controller.devfile.io/mount-as 为 file，controller.devfile.io/mount-path 为 /opt/training-extensions。第二个对象用 env，data.DEFAULT_EXTENSIONS 填写以分号分隔的两个绝对路径。

## 两个新用户分别验证

两个账号此前都没有工作区或个人卷。各自用 Create Workspace 导入同一个 a.git，打开终端，核对文件与上面的 SHA-256。等编辑器后台安装完毕，搜索 `@installed Workshop`。依次打开 Workshop Order Snippets 和 Workshop Order Schema，检查版本 1.0.0。

```bash
printenv DEFAULT_EXTENSIONS
sha256sum /opt/training-extensions/*.vsix
```

**示例输出**

```text
/opt/training-extensions/order-snippets.vsix;/opt/training-extensions/order-schema.vsix
9ea9655a282f98cc1c6c00b27a5d5ea04e1af76637ab642d4031d0dd2fbf7262  /opt/training-extensions/order-schema.vsix
9ec5094d486bd9a7688d667639e0b60b10b1101956197fd0039ca18dfaba32ff  /opt/training-extensions/order-snippets.vsix
```

工作区 Running 后，编辑器可能还在后台安装。由管理员在已解压的教材目录运行以下只读检查。这里的 lab02 是第二个演示账号，实际值从 Workspaces → Workspace Details → Namespace 取得。在另一个新项目重复。

```bash
ns=lab02-devspaces
pod=$(oc -n "$ns" get pod -l controller.devfile.io/devworkspace_id -o name)
oc -n "$ns" exec -i "$pod" -c tools -- python3 - < lab-03-enterprise-environment/extensions/check.py
```

**示例输出**

```text
Git HEAD 1f37b4e2e95980030258f0efece203661875155f
Verified /opt/training-extensions/order-snippets.vsix
Verified /opt/training-extensions/order-schema.vsix
Installed workshop-lab.order-snippets 1.0.0
Installed workshop-lab.order-schema 1.0.0
```

1. 新建 demo.training-order.json，输入 dsorder，按 Ctrl+Space，选择订单片段并按 Enter。应展开 DS-07、HKD 和 130.01。
2. 将 HKD 改为 XYZ，保存。按 Ctrl+Shift+M 查看 Problems 中的币种诊断。
3. 恢复 HKD，保存。该诊断应消失。

## 排查与回退

先检查个人项目有没有两个 ConfigMap，再核对挂载路径、环境变量和编辑器兼容版本。文件名必须以 .training-order.json 结尾，语言模式为 JSON。默认安装不限制卸载。停止分发时先确认这两个对象由本次实验创建，先删除 env 对象，再删除文件对象。既有用户目录中已安装的扩展需另行处理。

```bash
oc -n openshift-devspaces delete configmap training-editor-env
oc -n openshift-devspaces delete configmap training-vsix
```

**示例输出**

```text
configmap "training-editor-env" deleted
configmap "training-vsix" deleted
```

[3.4](../04-check-repository-exceptions/README.zh-CN.md) · [最终状态](../../final-state/README.zh-CN.md)

[Red Hat 管理指南 3.32](https://docs.redhat.com/en/documentation/red_hat_openshift_dev_spaces/3.32/extend-proc_configuring_default_extensions) 描述 DEFAULT_EXTENSIONS。两个小型 VSIX 通过 ConfigMap 分发是本实验在 3.32.1 上验证的组合。大包需要另选分发方式。
