# 4.2 · Fix and preview

[Lab 04 · Fix the one-cent error](../../README.md) · [中文](README.zh-CN.md) · [OpenShift Dev Spaces Workshop](../../../README.md)

Developer

If the old preview is running, click inside the terminal that started Java, press Ctrl+C and wait for the prompt. For Address already in use, stop your previous preview first. Refresh the browser and compare both amounts even when tests pass.

![Order.java → Tests → Preview](../../diagram-en.svg)

In Order.java change only RoundingMode.DOWN to RoundingMode.HALF_UP. Save. In Explorer → Endpoints → Public hover over settlement (8080/https), then Open in a new tab.

```bash
git diff -- Order.java
```

**Example output · illustrative excerpt**

```text
@@ -4,6 +4,6 @@
 public final class Order {
     public static BigDecimal settle(String fare, String adjustment) {
         BigDecimal gross = new BigDecimal(fare).add(new BigDecimal(adjustment));
-        return gross.setScale(2, RoundingMode.DOWN);
+        return gross.setScale(2, RoundingMode.HALF_UP);
     }
 }
```

```bash
bash test.sh
```

**Example output · local run**

```text
PASS  129.99 + 0.015   expected 130.01   actual 130.01
PASS  89.99 + 0.014   expected 90.00   actual 90.00
PASS  -130 + -0.005   expected -130.01   actual -130.01
PASS  0.005 + 0.005   expected 0.01   actual 0.01
PASS  11.000 + 0   expected 11.00   actual 11.00
```

```bash
bash test.sh preview
```

**Example output · illustrative excerpt**

```text
PASS  129.99 + 0.015   expected 130.01   actual 130.01
PASS  89.99 + 0.014   expected 90.00   actual 90.00
PASS  -130 + -0.005   expected -130.01   actual -130.01
PASS  0.005 + 0.005   expected 0.01   actual 0.01
PASS  11.000 + 0   expected 11.00   actual 11.00
```

After the five checks the server stays in the foreground without a startup banner. Keep the terminal open and check the 8080 preview.

## Expected result

All five pass. Posted values are 130.01 and -130.01. Leave the tests unchanged. Stop the server with Ctrl+C.

## If it fails

If the endpoint is absent check the Devfile endpoint, port, trust prompt and process.

[Reproduce the rounding defect](../01-reproduce-the-rounding-defect/README.md) · [Repeat with Maven](../03-repeat-with-maven/README.md) · [Final state](../../final-state/README.md)
