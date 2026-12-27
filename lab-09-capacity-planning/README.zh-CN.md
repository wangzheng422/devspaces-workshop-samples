# Lab 09 · 测算试点容量

[OpenShift Dev Spaces 实操课](../README.zh-CN.md) · [English](README.md) · [← 审核 AI 修改](../lab-08-ai-assisted-development/README.zh-CN.md)

讲师和平台负责人 · [Lab 03](../lab-03-enterprise-environment/README.zh-CN.md)

在仓库根目录运行估算器，模型基于示例配置的资源请求量，不能作为硬件或成本承诺。

![本章在系统中的位置](overview-zh.svg)

## 按顺序操作

- [9.1 · 估算调度请求](steps/01-estimate-scheduling-requests/README.zh-CN.md) — 调度用 requests，突发受 limits 限制。降低请求量的效果需要在客户实际负载上验证。

- [9.2 · 测量一人与十人](steps/02-measure-one-and-ten/README.zh-CN.md) — 将工作区运行、浏览器看到源码、编译通过和编译重叠分别记录。

## 配套文件

- [bench.py](bench.py)
- [capacity.py](capacity.py)
- [estimate.py](estimate.py)
- [ramp-report.py](ramp-report.py)

[核对最终状态](final-state/README.zh-CN.md)
