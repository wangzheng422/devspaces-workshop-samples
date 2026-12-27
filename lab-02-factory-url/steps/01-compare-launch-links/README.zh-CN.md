# 2.1 · 比较启动链接

[Lab 02 · 构造启动链接](../../README.zh-CN.md) · [English](README.md) · [OpenShift Dev Spaces 实操课](../../../README.zh-CN.md)

开发者与讲师

![启动链接 → Devfile → 工具容器](../../diagram-zh.svg)

打开生成器，替换服务域名，依次比较 python 和 python-new。若只允许一个运行中的工作区，先停止原条目。

```bash
git rev-parse HEAD
```

**示例输出**

```text
b8ad12d11b1d49e40c1c3fa04a81ff1fa2615d94
```

```bash
echo "$WORKSHOP_STACK"
```

**示例输出**

```text
python
```

```bash
python3 hello.py
```

**示例输出**

```text
Workshop Python: 42
```

主实验使用生成器中固定 GitHub 提交的预设。还要核对 WORKSHOP_STACK=python 和命令列表。只看到 42 说明程序能运行，不能证明选中了指定 Devfile。

## 对照 · 自建 Git

以下地址只作兼容性测试。在本次 3.29.1 预演中，stacks.git 导入了根目录的 devfile.yaml，临时存储生效，但没有 WORKSHOP_STACK，也没有 Python 命令。用另一个账号测试。管理机在仓库根目录生成链接。

```bash
base=$(oc -n openshift-devspaces get checluster devspaces -o jsonpath='{.status.cheURL}')
gitbase=$(jq -er .origin .workshop/resources.json)
url="${base%/}/#${gitbase}/stacks.git?devfilePath=python.yaml&storageType=ephemeral"
printf '%s\n' "$url" "$url&new"
```

**示例输出**

```text
https://devspaces.apps.ws.example.invalid/#https://order-git.apps.ws.example.invalid/stacks.git?devfilePath=python.yaml&storageType=ephemeral
https://devspaces.apps.ws.example.invalid/#https://order-git.apps.ws.example.invalid/stacks.git?devfilePath=python.yaml&storageType=ephemeral&new
```

## 成功标志

Python 样例输出 Workshop Python: 42。比较 metadata.uid。继续原工作请点 Open。

## 异常处理

不带 new 也可能新建，检查 Stopped 对象和并发上限。

[切换开发栈](../02-change-the-stack/README.zh-CN.md) · [最终状态](../../final-state/README.zh-CN.md)
