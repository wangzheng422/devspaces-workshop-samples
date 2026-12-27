# Lab 04 · Fix the one-cent error

[OpenShift Dev Spaces Workshop](../README.md) · [中文](README.zh-CN.md) · [← Share enterprise tools](../lab-03-enterprise-environment/README.md) · [Resume your work →](../lab-05-storage-lifecycle/README.md)

Developer · [Lab 03](../lab-03-enterprise-environment/README.md)

In the IDE terminal at the root of an unchanged a.git checkout, run the original tests. Keep their exit code and output.

![Where this lab runs](overview-en.svg)

## Follow the steps

- [4.1 · Reproduce the rounding defect](steps/01-reproduce-the-rounding-defect/README.md) — Run the original tests. The sale and refund should each fail once. Preserve both assertions.

- [4.2 · Fix and preview](steps/02-fix-and-preview/README.md) — Save exactly one change in Order.java. Round the total to cents with ties away from zero.

- [4.3 · Repeat with Maven](steps/03-repeat-with-maven/README.md) — Use the separate Maven exercise and an approved artifact source. Compare the test summaries.

## Files to inspect

- [SettlementService.java](SettlementService.java)
- [maven/pom.xml](maven/pom.xml)
- [maven/src/main/java/Order.java](maven/src/main/java/Order.java)
- [maven/src/main/java/Preview.java](maven/src/main/java/Preview.java)
- [maven/src/test/java/SettlementTest.java](maven/src/test/java/SettlementTest.java)
- [maven/src/test/resources/cases.csv](maven/src/test/resources/cases.csv)
- [rest_test.py](rest_test.py)

[Compare the final state](final-state/README.md)
