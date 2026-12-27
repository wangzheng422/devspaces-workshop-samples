# 1.2 · 继续原工作区

[Lab 01 · 打开第一个工作区](../../README.zh-CN.md) · [English](README.md) · [OpenShift Dev Spaces 实操课](../../../README.zh-CN.md)

开发者

![浏览器 → Dev Spaces → 工作区](../../diagram-zh.svg)

记录 Workspaces 的 Name 与 Project(s)，关闭编辑器后在同一行点 Open，打开 Terminal → New Terminal。

![Workspaces → 项目名称 → Open](../../../visuals/screens/dashboard.png)

实机局部 · Workspaces → 项目名称 → Open

**课件第 10 页 · 用 Open 回到原工作区**

![用 Open 回到原工作区](../../../visuals/slides/zh/10.jpg)

```bash
git status --short && echo 'status checked'
```

**示例输出**

```text
status checked
```

关注提示前是否有未提交文件。

干净工作树没有文件列表。若有改动，文件名会出现在提示前。

```bash
java -version
```

**示例输出**

```text
openjdk version "17.0.20" 2026-07-21 LTS
```

比较工具版本，不以浏览器版本推断。

```bash
command -v copilot || echo 'Copilot CLI not on PATH'
```

**示例输出**

```text
Copilot CLI not on PATH
```

基线可以没有 Copilot。

初始镜像可能没有该工具。改用企业镜像后，示例路径为 /usr/local/bin/copilot。

![Explorer → a → Order.java → Terminal](../../../visuals/screens/editor.png)

实机局部 · Explorer → a → Order.java → Terminal

**课件第 9 页 · 看到源码之后再检查工具**

![看到源码之后再检查工具](../../../visuals/slides/zh/9.jpg)

## 成功标志

记录工具，基线可能没有 Copilot。重新打开已有工作区不能证明新默认镜像生效。

## 异常处理

核对原账号和工作区 UID，避免重复新建。

[← 1.1 · 导入仓库](../01-import-a-repository/README.zh-CN.md) · [→ 最终状态 · Lab 01 · 打开第一个工作区](../../final-state/README.zh-CN.md)
