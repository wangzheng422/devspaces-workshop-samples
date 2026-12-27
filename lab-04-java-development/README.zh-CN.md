# Lab 04 · 修复一分钱误差

[OpenShift Dev Spaces 实操课](../README.zh-CN.md) · [English](README.md) · [← 统一企业工具](../lab-03-enterprise-environment/README.zh-CN.md) · [恢复工作 →](../lab-05-storage-lifecycle/README.zh-CN.md)

开发者 · [Lab 03](../lab-03-enterprise-environment/README.zh-CN.md)

在未经修改的 a.git 根目录打开 IDE 终端，运行原始测试并记录退出码和输出。

![本章在系统中的位置](overview-zh.svg)

## 按顺序操作

1. [复现舍入错误](steps/01-reproduce-the-rounding-defect/README.zh-CN.md) — 预期两项失败。第一项销售和第三项退款都相差一分钱。

2. [修复并预览](steps/02-fix-and-preview/README.zh-CN.md) — 五项通过，Posted 为 130.01 和 -130.01。保留原始测试，Ctrl+C 结束服务。

3. [用 Maven 复核](steps/03-repeat-with-maven/README.zh-CN.md) — JUnit 共五项，修复前两项失败，修复后全部通过。

## 配套文件

- [SettlementService.java](SettlementService.java)
- [maven/pom.xml](maven/pom.xml)
- [maven/src/main/java/Order.java](maven/src/main/java/Order.java)
- [maven/src/main/java/Preview.java](maven/src/main/java/Preview.java)
- [maven/src/test/java/SettlementTest.java](maven/src/test/java/SettlementTest.java)
- [maven/src/test/resources/cases.csv](maven/src/test/resources/cases.csv)
- [rest_test.py](rest_test.py)

[核对最终状态](final-state/README.zh-CN.md)
