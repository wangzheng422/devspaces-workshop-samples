# Lab 09 · 测算试点容量

[OpenShift Dev Spaces 实操课](../README.zh-CN.md) · [English](README.md) · [← 审核 AI 修改](../lab-08-ai-assisted-development/README.zh-CN.md)

讲师和平台负责人 · [Lab 03](../lab-03-enterprise-environment/README.zh-CN.md)

在仓库根目录运行估算器，模型基于历史请求量，不能作为硬件或成本承诺。

![本章在系统中的位置](overview-zh.svg)

## 按顺序操作

1. [估算调度请求](steps/01-estimate-scheduling-requests/README.zh-CN.md) — 十席加平台请求 12.1 或 7.1 核、25.48 GiB。另计 OCP、存储、构建与余量。

2. [测量一人与十人](steps/02-measure-one-and-ten/README.zh-CN.md) — 分开报告成功数、范围、中位数、实际重叠、限流和缺失样本。

## 配套文件

- [bench.py](bench.py)
- [capacity.py](capacity.py)
- [estimate.py](estimate.py)
- [ramp-report.py](ramp-report.py)

[核对最终状态](final-state/README.zh-CN.md)
