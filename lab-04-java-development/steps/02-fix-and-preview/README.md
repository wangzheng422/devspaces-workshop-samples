# 4.2 · Fix and preview

[Lab 04 · Fix the one-cent error](../../README.md) · [中文](README.zh-CN.md) · [OpenShift Dev Spaces Workshop](../../../README.md)

Developer

If the old preview is running, click inside the terminal that started Java, press Ctrl+C and wait for the prompt. For Address already in use, stop your previous preview first. Refresh the browser and compare both amounts even when tests pass.

![Order.java → Tests → Preview](../../diagram-en.svg)

In Order.java change only RoundingMode.DOWN to RoundingMode.HALF_UP. Save. In Explorer → Endpoints → Public hover over settlement (8080/https), then Open in a new tab.

![Order.java → RoundingMode.HALF_UP → Ctrl+S](../../../visuals/screens/changed.png)

System detail · Order.java → RoundingMode.HALF_UP → Ctrl+S

**Slide 44 · Change only the rounding mode**

![Change only the rounding mode](../../../visuals/slides/en/44.jpg)

```bash
git diff -- Order.java
```

**Example output**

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

Only one line in Order.java should change.

```bash
bash test.sh
```

**Example output**

```text
PASS  129.99 + 0.015   expected 130.01   actual 130.01
PASS  89.99 + 0.014   expected 90.00   actual 90.00
PASS  -130 + -0.005   expected -130.01   actual -130.01
PASS  0.005 + 0.005   expected 0.01   actual 0.01
PASS  11.000 + 0   expected 11.00   actual 11.00
```

Expect five passes.

![Check that the diff only changes rounding.](../../../visuals/screens/diff.png)

Check that the diff only changes rounding.

![git diff → bash test.sh → git commit](../../../visuals/screens/green.png)

System detail · git diff → bash test.sh → git commit

**Slide 45 · Run the original five checks**

![Run the original five checks](../../../visuals/slides/en/45.jpg)

```bash
bash test.sh preview
```

**Example output**

```text
PASS  129.99 + 0.015   expected 130.01   actual 130.01
PASS  89.99 + 0.014   expected 90.00   actual 90.00
PASS  -130 + -0.005   expected -130.01   actual -130.01
PASS  0.005 + 0.005   expected 0.01   actual 0.01
PASS  11.000 + 0   expected 11.00   actual 11.00
```

Leave the process running to inspect the page.

After the five checks the server stays in the foreground without a startup banner. Keep the terminal open and check the 8080 preview.

![Explorer → Endpoints → Public → settlement](../../../visuals/screens/endpoint.png)

System detail · Explorer → Endpoints → Public → settlement

**Slide 43 · Open the application endpoint**

![Open the application endpoint](../../../visuals/slides/en/43.jpg)

![bash test.sh preview → Endpoints → Posted](../../../visuals/screens/correct.png)

System detail · bash test.sh preview → Endpoints → Posted

**Slide 46 · Verify the running application**

![Verify the running application](../../../visuals/slides/en/46.jpg)

## Expected result

All five pass. Posted values are 130.01 and -130.01. Leave the tests unchanged. Stop the server with Ctrl+C.

## If it fails

If the endpoint is absent check the Devfile endpoint, port, trust prompt and process.

[← 4.1 · Reproduce the rounding defect](../01-reproduce-the-rounding-defect/README.md) · [→ 4.3 · Repeat with Maven](../03-repeat-with-maven/README.md)
