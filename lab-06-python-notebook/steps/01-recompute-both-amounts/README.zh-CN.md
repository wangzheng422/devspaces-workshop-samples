# 6.1 · 复算销售与退款

[Lab 06 · 用 Python 复算](../../README.zh-CN.md) · [English](README.md) · [OpenShift Dev Spaces 实操课](../../../README.zh-CN.md)

开发者

本课可在工作区终端用 nbclient 执行，Web IDE 打开保存的结果。使用含 Python 3.11 的工具镜像，在获批包源创建独立环境。

![Notebook → Python → 计算结果](../../diagram-zh.svg)

在教材副本的实验目录先运行脚本，再用获批 Python 3 内核运行 orders.ipynb。

```bash
cd lab-06-python-notebook && python3 reconcile.py
```

**示例输出**

```text
{"DS-07": "130.01", "DS-07-R": "-130.01"}
```

核对正负号与分位。

```bash
python3.11 -m venv /tmp/nb-env && source /tmp/nb-env/bin/activate
```

**示例输出**

```text
（正常静默）
```

使用新建的专用虚拟环境。

```bash
python -c "import sys; print(sys.prefix)"
```

**示例输出**

```text
/tmp/nb-env
```

路径正确后安装依赖。

```bash
python -m pip install nbclient==0.11.0 ipykernel==7.4.0
```

**示例输出**

```text
Successfully installed ipykernel-7.4.0 nbclient-0.11.0
```

核对两项版本。

已安装时会看到 Requirement already satisfied。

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

**示例输出**

```text
{"DS-07": "130.01", "DS-07-R": "-130.01"}
orders-executed.ipynb
```

内核结果保存在文件里，打开它核对两笔金额。

![工具容器 → nbclient → orders-executed.ipynb](../../../visuals/screens/notebook.png)

实机局部 · 工具容器 → nbclient → orders-executed.ipynb

**课件第 53 页 · 在工作区里执行复算**

![在工作区里执行复算](../../../visuals/slides/zh/53.jpg)

## 成功标志

两条路径均应得到 130.01 与 -130.01，使用十进制计算。

## 异常处理

不要信任未知扩展发布者。缺少内核时保留终端操作。

[← Lab 06 · 用 Python 复算](../../README.zh-CN.md) · [→ 6.2 · 核对两条计算路径](../02-compare-results/README.zh-CN.md)
