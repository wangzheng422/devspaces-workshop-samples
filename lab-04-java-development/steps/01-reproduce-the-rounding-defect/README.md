# 4.1 · Reproduce the rounding defect

[Lab 04 · Fix the one-cent error](../../README.md) · [中文](README.zh-CN.md) · [OpenShift Dev Spaces Workshop](../../../README.md)

Developer

![Order.java → Tests → Preview](../../diagram-en.svg)

In the IDE terminal at the root of an unchanged a.git checkout, run the original tests. Keep their exit code and output.

```bash
git rev-parse HEAD
```

**Example output**

```text
1f37b4e2e95980030258f0efece203661875155f
```

```bash
bash test.sh
printf 'exit=%s\n' "$?"
```

**Example output · expected failure**

```text
FAIL  129.99 + 0.015   expected 130.01   actual 130.00
PASS  89.99 + 0.014   expected 90.00   actual 90.00
FAIL  -130 + -0.005   expected -130.01   actual -130.00
PASS  0.005 + 0.005   expected 0.01   actual 0.01
PASS  11.000 + 0   expected 11.00   actual 11.00
Exception in thread "main" java.lang.AssertionError: 2 settlement errors
	at OrderTest.main(OrderTest.java:18)
exit=1
```

The local fixture produced two FAIL lines and exit code 1. These confirm the defect.

## Expected result

Two failures are expected. The first sale and third refund each differ by a cent.

## If it fails

If already green, check branch, HEAD and local changes.

[Fix and preview](../02-fix-and-preview/README.md) · [Final state](../../final-state/README.md)
