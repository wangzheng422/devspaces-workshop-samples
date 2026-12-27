# 6.2 · 核对两条计算路径

[Lab 06 · 用 Python 复算](../../README.zh-CN.md) · [English](README.md) · [OpenShift Dev Spaces 实操课](../../../README.zh-CN.md)

开发者 · 在 6.1 使用的终端和目录中执行。

![复算](../../diagram-zh.svg)

核对 Notebook 与 Java 预览的两笔金额。

```bash
python - <<'PYTHON'
import json
from pathlib import Path
doc = json.loads(Path("orders-executed.ipynb").read_text())
output = doc["cells"][1]["outputs"][0]["text"]
values = json.loads("".join(output))
assert values == {"DS-07": "130.01", "DS-07-R": "-130.01"}
print("PASS", values["DS-07"], values["DS-07-R"])
PYTHON
```

**示例输出**

```text
PASS 130.01 -130.01
```

**课件第 54 页 · 把复算结果与浏览器预览逐笔比较**

![把复算结果与浏览器预览逐笔比较](../../../visuals/slides/zh/54.jpg)

## 成功标志

核对 Notebook 与 Java 预览的两笔金额。

## 异常处理

确认运行的是当前目录的订单文件，重新执行上一步。

[← 6.1 · 复算销售与退款](../01-recompute-both-amounts/README.zh-CN.md) · [→ 最终状态 · Lab 06 · 用 Python 复算](../../final-state/README.zh-CN.md)
