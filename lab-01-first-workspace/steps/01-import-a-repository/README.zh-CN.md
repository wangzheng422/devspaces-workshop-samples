# 1.1 · 导入仓库

[Lab 01 · 打开第一个工作区](../../README.zh-CN.md) · [English](README.md) · [OpenShift Dev Spaces 实操课](../../../README.zh-CN.md)

开发者

![浏览器 → Dev Spaces → 工作区](../../diagram-zh.svg)

用授课账号登录，选择 Create Workspace → Git repo URL，粘贴讲师提供的 a.git 地址。点击 Create & Open，确认来源再点 Continue。

```bash
pwd
```

**示例输出**

```text
/projects/a
```

```bash
git rev-parse HEAD
```

**示例输出**

```text
1f37b4e2e95980030258f0efece203661875155f
```

```bash
ls -1
```

**示例输出**

```text
Order.java
OrderTest.java
Preview.java
marker.txt
test.sh
```

## 成功标志

在 Explorer 打开 Order.java，确认 RoundingMode.DOWN 和讲师记录的提交。

## 异常处理

工作区 Running 却没有源码时检查克隆日志和仓库访问权限。

[继续原工作区](../02-resume-the-original-entry/README.zh-CN.md) · [最终状态](../../final-state/README.zh-CN.md)
