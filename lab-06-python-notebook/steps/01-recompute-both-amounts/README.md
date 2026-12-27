# 6.1 · Recompute both amounts

[Lab 06 · Reconcile in Python](../../README.md) · [中文](README.zh-CN.md) · [OpenShift Dev Spaces Workshop](../../../README.md)

Developer

Run with nbclient in the workspace terminal, then open the saved result in the web IDE. Use an image containing Python 3.11 and an approved package source.

![Notebook → Python → Report](../../diagram-en.svg)

Use the lab directory in your workshop checkout. Run the script first. Then open orders.ipynb with an approved Python 3 kernel and run its cell.

```bash
cd lab-06-python-notebook && python3 reconcile.py
```

**Example output**

```text
{"DS-07": "130.01", "DS-07-R": "-130.01"}
```

Check signs and cents.

```bash
python3.11 -m venv /tmp/nb-env && source /tmp/nb-env/bin/activate
```

**Example output**

```text
(no output on success)
```

Use a fresh dedicated environment.

```bash
python -c "import sys; print(sys.prefix)"
```

**Example output**

```text
/tmp/nb-env
```

Install only in that environment.

```bash
python -m pip install nbclient==0.11.0 ipykernel==7.4.0
```

**Example output**

```text
Successfully installed ipykernel-7.4.0 nbclient-0.11.0
```

Check both versions.

An existing setup may print Requirement already satisfied.

```bash
python - <<'PYTHON'
import nbformat
from nbclient import NotebookClient
from traitlets.config import Config
import tempfile
private = tempfile.TemporaryDirectory(dir="/tmp")
config = Config({"KernelManager": {"transport": "ipc", "ip": private.name + "/kernel"}})
doc = nbformat.read("orders.ipynb", as_version=4)
NotebookClient(doc,config=config, kernel_name="python3", timeout=60).execute()
print(doc.cells[1].outputs[0].text.strip())
nbformat.write(doc, "orders-executed.ipynb")
PYTHON
ls -1 orders-executed.ipynb
```

**Example output**

```text
{"DS-07": "130.01", "DS-07-R": "-130.01"}
orders-executed.ipynb
```

The kernel saves its output in this file. Open it to verify both amounts.

![Tools container → nbclient → orders-executed.ipynb](../../../visuals/screens/notebook.png)

System detail · Tools container → nbclient → orders-executed.ipynb

**Slide 53 · Run the calculation in a workspace kernel**

![Run the calculation in a workspace kernel](../../../visuals/slides/en/53.jpg)

## Expected result

Both paths report DS-07 130.01 and DS-07-R -130.01. No binary floating point rounding.

## If it fails

Do not approve unknown extension publishers. Keep the terminal path when a kernel is unavailable.

[← Lab 06 · Reconcile in Python](../../README.md) · [→ 6.2 · Compare the two calculations](../02-compare-results/README.md)
