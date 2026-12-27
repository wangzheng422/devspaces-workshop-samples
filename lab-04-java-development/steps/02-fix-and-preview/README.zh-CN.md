# 4.2 · 修复并预览

[Lab 04 · 修复一分钱误差](../../README.zh-CN.md) · [English](README.md) · [OpenShift Dev Spaces 实操课](../../../README.zh-CN.md)

开发者

若已预览旧版，先回到启动 Java 的终端，单击终端正文，按 Ctrl+C，确认提示符恢复。若有 Address already in use，先停止自己启动的旧预览。浏览器刷新后核对两笔金额，不能只看绿色测试。

![Order.java → 测试 → 预览](../../diagram-zh.svg)

在 Order.java 只将 RoundingMode.DOWN 改为 RoundingMode.HALF_UP，保存。保持服务运行，在 Explorer → Endpoints → Public 悬停 settlement 后点 Open in a new tab。

```bash
git diff -- Order.java
```

**示例输出 · 教学示例，节选**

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

**示例输出 · 本地实测**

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

**示例输出 · 教学示例，节选**

```text
PASS  129.99 + 0.015   expected 130.01   actual 130.01
PASS  89.99 + 0.014   expected 90.00   actual 90.00
PASS  -130 + -0.005   expected -130.01   actual -130.01
PASS  0.005 + 0.005   expected 0.01   actual 0.01
PASS  11.000 + 0   expected 11.00   actual 11.00
```

五项通过后服务在前台运行，不再打印启动提示。保持终端打开，检查 8080 预览。

## 成功标志

五项通过，Posted 为 130.01 和 -130.01。保留原始测试，Ctrl+C 结束服务。

## 异常处理

没有端点时检查 Devfile 的 endpoint、端口、信任提示和服务进程。

[复现舍入错误](../01-reproduce-the-rounding-defect/README.zh-CN.md) · [用 Maven 复核](../03-repeat-with-maven/README.zh-CN.md) · [最终状态](../../final-state/README.zh-CN.md)
