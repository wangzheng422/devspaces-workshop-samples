# 2.1 · 比较启动链接

[Lab 02 · 构造启动链接](../../README.zh-CN.md) · [English](README.md) · [OpenShift Dev Spaces 实操课](../../../README.zh-CN.md)

开发者与讲师

![启动链接 → Devfile → 工具容器](../../diagram-zh.svg)

打开生成器，替换服务域名，依次比较 python 和 python-new。若只允许一个运行中的工作区，先停止原条目。

![链接生成器 → python → python-new](../../../visuals/screens/options-zh.png)

实机局部 · 链接生成器 → python → python-new

**课件第 12 页 · 三种入口分开使用**

![三种入口分开使用](../../../visuals/slides/zh/12.jpg)

```bash
git rev-parse HEAD
```

**示例输出**

```text
b8ad12d11b1d49e40c1c3fa04a81ff1fa2615d94
```

后续比较使用同一个提交。

```bash
echo "$WORKSHOP_STACK"
```

**示例输出**

```text
python
```

应为 python。

```bash
python3 hello.py
```

**示例输出**

```text
Workshop Python: 42
```

还要核对变量和启动命令。

主实验使用生成器中固定 GitHub 提交的预设。还要核对 WORKSHOP_STACK=python 和命令列表。只看到 42 说明程序能运行，不能证明选中了指定 Devfile。

如果使用企业 Git，先核实服务是否解析 devfilePath。变量或命令缺失时检查实际 DevWorkspace，不把同一语法当作兼容性保证。

![同一提交 → 新建 → 核对提交与 UID](../../../visuals/screens/new.png)

实机局部 · 同一提交 → 新建 → 核对提交与 UID

**课件第 13 页 · 比较同一账号的两个工作区**

![比较同一账号的两个工作区](../../../visuals/slides/zh/13.jpg)

## 成功标志

Python 样例输出 Workshop Python: 42。比较 metadata.uid。继续原工作请点 Open。

## 异常处理

不带 new 也可能新建，检查 Stopped 对象和并发上限。

[← Lab 02 · 构造启动链接](../../README.zh-CN.md) · [→ 2.2 · 切换开发栈](../02-change-the-stack/README.zh-CN.md)
