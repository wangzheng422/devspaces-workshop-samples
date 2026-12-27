# Lab 02 · 构造启动链接

[OpenShift Dev Spaces 实操课](../README.zh-CN.md) · [English](README.md) · [← 打开第一个工作区](../lab-01-first-workspace/README.zh-CN.md) · [统一企业工具 →](../lab-03-enterprise-environment/README.zh-CN.md)

开发者与讲师 · [Lab 01](../lab-01-first-workspace/README.zh-CN.md)

打开生成器，替换服务域名，依次比较 python 和 python-new。若只允许一个运行中的工作区，先停止原条目。

![本章在系统中的位置](overview-zh.svg)

## 按顺序操作

1. [比较启动链接](steps/01-compare-launch-links/README.zh-CN.md) — Python 样例输出 Workshop Python: 42。比较 metadata.uid。继续原工作请点 Open。

2. [切换开发栈](steps/02-change-the-stack/README.zh-CN.md) — 同一 HEAD 选中 nodejs，输出 Workshop Node.js: 42。比较容器 env 与命令 commandLine。

3. [验证参数覆盖](steps/03-inspect-overrides/README.zh-CN.md) — 核对 storage-type、实际 limits 和 imageID。此前 2000m、4Gi 声明在工具容器变成 2500m、5Gi。

## 配套文件

- [examples/devfile.yaml](examples/devfile.yaml)
- [examples/factory-urls.tsv](examples/factory-urls.tsv)
- [examples/hello.js](examples/hello.js)
- [examples/hello.py](examples/hello.py)
- [examples/nodejs.yaml](examples/nodejs.yaml)
- [examples/python.yaml](examples/python.yaml)

[核对最终状态](final-state/README.zh-CN.md)
