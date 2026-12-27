# 2.2 · 切换开发栈

[Lab 02 · 构造启动链接](../../README.zh-CN.md) · [English](README.md) · [OpenShift Dev Spaces 实操课](../../../README.zh-CN.md)

开发者与讲师

![启动链接 → Devfile → 工具容器](../../diagram-zh.svg)

选择 nodejs 预设，比较同一个 GitHub 提交的 devfiles/python.yaml 与 devfiles/nodejs.yaml。只改路径。切换后在工具容器终端核对变量和输出。

```bash
git rev-parse HEAD
```

**示例输出**

```text
b8ad12d11b1d49e40c1c3fa04a81ff1fa2615d94
```

与 Python 示例的提交必须一致。

```bash
echo "$WORKSHOP_STACK"
```

**示例输出**

```text
nodejs
```

应为 nodejs。

```bash
node hello.js
```

**示例输出**

```text
Workshop Node.js: 42
```

同为 42，执行命令已变。

![devfilePath → devfiles/nodejs.yaml](../../../visuals/screens/stack.png)

实机局部 · devfilePath → devfiles/nodejs.yaml

**课件第 14 页 · 换一份定义，核对三项结果**

![换一份定义，核对三项结果](../../../visuals/slides/zh/14.jpg)

## 成功标志

同一 HEAD 选中 nodejs，输出 Workshop Node.js: 42。比较容器 env 与命令 commandLine。

## 异常处理

检查文件大小写和相对路径，再新建工作区。

[← 2.1 · 比较启动链接](../01-compare-launch-links/README.zh-CN.md) · [→ 2.3 · 验证参数覆盖](../03-inspect-overrides/README.zh-CN.md)
