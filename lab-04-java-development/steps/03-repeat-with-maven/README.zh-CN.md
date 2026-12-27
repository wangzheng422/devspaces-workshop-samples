# 4.3 · 用 Maven 复核

[Lab 04 · 修复一分钱误差](../../README.zh-CN.md) · [English](README.md) · [OpenShift Dev Spaces 实操课](../../../README.zh-CN.md)

开发者

![Order.java → 测试 → 预览](../../diagram-zh.svg)

在教材仓库副本里使用 Maven 示例及获批仓库。先运行一次，再同样修正 src/main/java/Order.java 后重跑。

```bash
cd lab-04-java-development/maven && mvn -B -ntp test
```

**示例输出 · 实测节选**

```text
[ERROR] Tests run: 5, Failures: 2, Errors: 0, Skipped: 0, Time elapsed: 0.074 s <<< FAILURE! -- in SettlementTest
[ERROR]   SettlementTest.settle:8 expected: <130.01> but was: <130.00>
[ERROR]   SettlementTest.settle:8 expected: <-130.01> but was: <-130.00>
[ERROR] Tests run: 5, Failures: 2, Errors: 0, Skipped: 0
```

对照失败和成功的测试数。

改好 src/main/java/Order.java 并保存，在同一目录再次运行。

```bash
mvn -B -ntp test
```

**示例输出 · 实测节选**

```text
[INFO] Tests run: 5, Failures: 0, Errors: 0, Skipped: 0
[INFO] BUILD SUCCESS
```

对照失败和成功的测试数。

**课件第 47 页 · 在 Maven 项目复现相同修复**

![在 Maven 项目复现相同修复](../../../visuals/slides/zh/47.jpg)

## 成功标志

JUnit 共五项，修复前两项失败，修复后全部通过。

## 异常处理

示例包仓只提供探针。请提供包含真实插件和 JUnit 依赖的镜像或独立离线缓存。

[← 4.2 · 修复并预览](../02-fix-and-preview/README.zh-CN.md) · [→ 最终状态 · Lab 04 · 修复一分钱误差](../../final-state/README.zh-CN.md)
