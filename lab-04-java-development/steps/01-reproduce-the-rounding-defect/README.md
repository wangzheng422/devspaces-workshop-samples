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
```

**Example output**

```text
FAIL  129.99 + 0.015   expected 130.01   actual 130.00
PASS  89.99 + 0.014   expected 90.00   actual 90.00
FAIL  -130 + -0.005   expected -130.01   actual -130.00
PASS  0.005 + 0.005   expected 0.01   actual 0.01
PASS  11.000 + 0   expected 11.00   actual 11.00
Exception in thread "main" java.lang.AssertionError: 2 settlement errors
	at OrderTest.main(OrderTest.java:18)
```

Expect exactly two failures. Read the exit code immediately.

```bash
printf 'exit=%s\n' "$?"
```

**Example output**

```text
exit=1
```

Check the failing lines as well as the nonzero exit.

The local fixture produced two FAIL lines and exit code 1. These confirm the defect.

In a tools workspace with the settlement endpoint, compile the original version to inspect the incorrect totals.

![Terminal → cd /projects/a → bash test.sh](../../../visuals/screens/red.png)

System detail · Terminal → cd /projects/a → bash test.sh

**Slide 41 · Reproduce both failures**

![Reproduce both failures](../../../visuals/slides/en/41.jpg)

```bash
java -m jdk.compiler/com.sun.tools.javac.Main -d /tmp Order.java Preview.java && echo Starting-original-app && java -cp /tmp Preview
```

**Example output**

```text
Starting-original-app
```

From Explorer → Endpoints → Public open settlement 8080. Look for 130.00 and −130.00. Return to the terminal and press Ctrl+C.

![Explorer → Endpoints → settlement 8080 → Open in a new tab](../../../visuals/screens/incorrect.png)

System detail · Explorer → Endpoints → settlement 8080 → Open in a new tab

**Slide 42 · See the same issue in the application**

![See the same issue in the application](../../../visuals/slides/en/42.jpg)

## Expected result

Two failures are expected. The first sale and third refund each differ by a cent.

## If it fails

If already green, check branch, HEAD and local changes.

[← Lab 04 · Fix the one-cent error](../../README.md) · [→ 4.2 · Fix and preview](../02-fix-and-preview/README.md)
