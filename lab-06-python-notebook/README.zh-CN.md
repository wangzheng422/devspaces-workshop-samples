# Lab 06 · 用 Python 复算

[OpenShift Dev Spaces 实操课](../README.zh-CN.md) · [English](README.md) · [← 恢复工作](../lab-05-storage-lifecycle/README.zh-CN.md) · [控制团队访问 →](../lab-07-team-security/README.zh-CN.md)

开发者 · [Lab 01](../lab-01-first-workspace/README.zh-CN.md)

在教材副本的实验目录先运行脚本，再用获批 Python 3 内核运行 orders.ipynb。

本实验使用 RustFS 提供的 S3 兼容对象存储。

![本章在系统中的位置](overview-zh.svg)

## 按顺序操作

1. [复算销售与退款](steps/01-recompute-both-amounts/README.zh-CN.md) — 两条路径均应得到 130.01 与 -130.01，使用十进制计算。

2. [核对两条计算路径](steps/02-compare-results/README.zh-CN.md) — 核对 Notebook 与 Java 预览的两笔金额。

## 配套文件

- [orders.csv](orders.csv)
- [orders.ipynb](orders.ipynb)
- [reconcile.py](reconcile.py)

[核对最终状态](final-state/README.zh-CN.md)
