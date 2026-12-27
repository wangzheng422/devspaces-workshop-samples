# 4.1 · 复现舍入错误

[Lab 04 · 修复一分钱误差](../../README.zh-CN.md) · [English](README.md) · [OpenShift Dev Spaces 实操课](../../../README.zh-CN.md)

开发者

![Order.java → 测试 → 预览](../../diagram-zh.svg)

在未经修改的 a.git 根目录打开 IDE 终端，运行原始测试并记录退出码和输出。

```bash
git rev-parse HEAD
```

**示例输出**

```text
1f37b4e2e95980030258f0efece203661875155f
```

```bash
bash test.sh
```

**示例输出**

```text
FAIL  129.99 + 0.015   expected 130.01   actual 130.00
PASS  89.99 + 0.014   expected 90.00   actual 90.00
FAIL  -130 + -0.005   expected -130.01   actual -130.00
PASS  0.005 + 0.005   expected 0.01   actual 0.01
PASS  11.000 + 0   expected 11.00   actual 11.00
Exception in thread "main" java.lang.AssertionError: 2 settlement errors
	at OrderTest.main(OrderTest.java:18)
```

应只有两条失败，立即读取退出码。

```bash
printf 'exit=%s\n' "$?"
```

**示例输出**

```text
exit=1
```

编译错误也可能非零，必须同时核对失败行。

本地重跑合成测试。两行 FAIL 和退出码 1 是复现缺陷的证据。

在包含 settlement 端点的工具镜像工作区中，可在终端编译错误版本，查看原始金额。

![Terminal → cd /projects/a → bash test.sh](../../../visuals/screens/red.png)

实机局部 · Terminal → cd /projects/a → bash test.sh

**课件第 41 页 · 先复现两笔错误**

![先复现两笔错误](../../../visuals/slides/zh/41.jpg)

```bash
java -m jdk.compiler/com.sun.tools.javac.Main -d /tmp Order.java Preview.java && echo Starting-original-app && java -cp /tmp Preview
```

**示例输出**

```text
Starting-original-app
```

从 Explorer → Endpoints → Public 打开 settlement 8080。两笔金额为 130.00 和 −130.00。对照后回到终端按 Ctrl+C。

![Explorer → Endpoints → settlement 8080 → Open in a new tab](../../../visuals/screens/incorrect.png)

实机局部 · Explorer → Endpoints → settlement 8080 → Open in a new tab

**课件第 42 页 · 在应用里找到同一个问题**

![在应用里找到同一个问题](../../../visuals/slides/zh/42.jpg)

## 成功标志

预期两项失败。第一项销售和第三项退款都相差一分钱。

## 异常处理

如果已经通过，核对分支、提交和本地改动。

[← Lab 04 · 修复一分钱误差](../../README.zh-CN.md) · [→ 4.2 · 修复并预览](../02-fix-and-preview/README.zh-CN.md)
