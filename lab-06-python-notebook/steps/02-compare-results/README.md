# 6.2 · Compare the two calculations

[Lab 06 · Reconcile in Python](../../README.md) · [中文](README.zh-CN.md) · [OpenShift Dev Spaces Workshop](../../../README.md)

Developer · Use the same terminal and directory as step 6.1.

![Compare](../../diagram-en.svg)

Compare both notebook amounts with the Java preview.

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

**Example output**

```text
PASS 130.01 -130.01
```

**Slide 54 · Compare the notebook with the application**

![Compare the notebook with the application](../../../visuals/slides/en/54.jpg)

## Expected result

Compare both notebook amounts with the Java preview.

## If it fails

Check the current directory and repeat the notebook execution.

[← 6.1 · Recompute both amounts](../01-recompute-both-amounts/README.md) · [→ Final state · Lab 06 · Reconcile in Python](../../final-state/README.md)
