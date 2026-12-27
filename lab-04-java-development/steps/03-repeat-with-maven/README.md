# 4.3 · Repeat with Maven

[Lab 04 · Fix the one-cent error](../../README.md) · [中文](README.zh-CN.md) · [OpenShift Dev Spaces Workshop](../../../README.md)

Developer

![Order.java → Tests → Preview](../../diagram-en.svg)

In a checkout of this workshop use the Maven sample with an approved repository. Run once, fix src/main/java/Order.java the same way, then repeat.

```bash
cd lab-04-java-development/maven
mvn -B -ntp test
```

**Example output · V8 excerpt**

```text
[ERROR]   SettlementTest.settle:8 expected: <130.01> but was: <130.00>
[ERROR]   SettlementTest.settle:8 expected: <-130.01> but was: <-130.00>
[ERROR] Tests run: 5, Failures: 2, Errors: 0, Skipped: 0
[ERROR] BUILD FAILURE
```

Save the fix in src/main/java/Order.java and rerun in this directory.

```bash
mvn -B -ntp test
```

**Example output · V8 excerpt**

```text
[INFO] Tests run: 5, Failures: 0, Errors: 0, Skipped: 0
[INFO] BUILD SUCCESS
```

## Expected result

JUnit reports five cases, two failures before the edit and none after it.

## If it fails

The synthetic mirror provides probes only. Supply a mirror containing the real Maven plugins and JUnit dependencies.

[Fix and preview](../02-fix-and-preview/README.md) · [Final state](../../final-state/README.md)
