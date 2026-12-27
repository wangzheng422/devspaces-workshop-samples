# Lab 04 · 修复一分钱误差

[OpenShift Dev Spaces 实操课](../README.zh-CN.md) · [English](README.md) · [← 统一企业工具](../lab-03-enterprise-environment/README.zh-CN.md) · [恢复工作 →](../lab-05-storage-lifecycle/README.zh-CN.md)

开发者 · [Lab 03](../lab-03-enterprise-environment/README.zh-CN.md)

在未经修改的 a.git 根目录打开 IDE 终端，运行原始测试并记录退出码和输出。

![本章在系统中的位置](overview-zh.svg)

## 按顺序操作

- [4.1 · 复现舍入错误](steps/01-reproduce-the-rounding-defect/README.zh-CN.md) — 在原始提交运行脚本。销售和退款各失败一次，保留这两条断言。

- [4.2 · 修复并预览](steps/02-fix-and-preview/README.zh-CN.md) — 在 Order.java 修改一行并保存。先合计，再舍入到分，正好一半时远离零。

- [4.3 · 用 Maven 复核](steps/03-repeat-with-maven/README.zh-CN.md) — 进入教材的 Maven 子项目，使用获准的依赖源，比较修改前后的测试统计。

## 配套文件

- [SettlementService.java](SettlementService.java)
- [maven/pom.xml](maven/pom.xml)
- [maven/src/main/java/Order.java](maven/src/main/java/Order.java)
- [maven/src/main/java/Preview.java](maven/src/main/java/Preview.java)
- [maven/src/test/java/SettlementTest.java](maven/src/test/java/SettlementTest.java)
- [maven/src/test/resources/cases.csv](maven/src/test/resources/cases.csv)
- [rest_test.py](rest_test.py)

[核对最终状态](final-state/README.zh-CN.md)
