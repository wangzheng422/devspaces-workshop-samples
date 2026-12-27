# Lab 04 · Fix the one-cent error

[OpenShift Dev Spaces Workshop](../README.md) · [中文](README.zh-CN.md) · [← Share enterprise tools](../lab-03-enterprise-environment/README.md) · [Resume your work →](../lab-05-storage-lifecycle/README.md)

Developer · [Lab 03](../lab-03-enterprise-environment/README.md)

In the IDE terminal at the root of an unchanged a.git checkout, run the original tests. Keep their exit code and output.

![Where this lab runs](overview-en.svg)

## Follow the steps

1. [Reproduce the rounding defect](steps/01-reproduce-the-rounding-defect/README.md) — Two failures are expected. The first sale and third refund each differ by a cent.

2. [Fix and preview](steps/02-fix-and-preview/README.md) — All five pass. Posted values are 130.01 and -130.01. Leave the tests unchanged. Stop the server with Ctrl+C.

3. [Repeat with Maven](steps/03-repeat-with-maven/README.md) — JUnit reports five cases, two failures before the edit and none after it.

## Files to inspect

- [SettlementService.java](SettlementService.java)
- [maven/pom.xml](maven/pom.xml)
- [maven/src/main/java/Order.java](maven/src/main/java/Order.java)
- [maven/src/main/java/Preview.java](maven/src/main/java/Preview.java)
- [maven/src/test/java/SettlementTest.java](maven/src/test/java/SettlementTest.java)
- [maven/src/test/resources/cases.csv](maven/src/test/resources/cases.csv)
- [rest_test.py](rest_test.py)

[Compare the final state](final-state/README.md)
