# Lab 02 · 构造启动链接

[OpenShift Dev Spaces 实操课](../README.zh-CN.md) · [English](README.md) · [← 打开第一个工作区](../lab-01-first-workspace/README.zh-CN.md) · [统一企业工具 →](../lab-03-enterprise-environment/README.zh-CN.md)

开发者与讲师 · [Lab 01](../lab-01-first-workspace/README.zh-CN.md)

打开生成器，替换服务域名，依次比较 python 和 python-new。若只允许一个运行中的工作区，先停止原条目。

![本章在系统中的位置](overview-zh.svg)

## 按顺序操作

- [2.1 · 比较启动链接](steps/01-compare-launch-links/README.zh-CN.md) — 服务地址后接 /# 和 Git 来源。问号引出参数，& 分隔选项。链接由讲师提供，生成器只在本地处理输入。

- [2.2 · 切换开发栈](steps/02-change-the-stack/README.zh-CN.md) — 比较两个工具栈。程序都输出 42，变量和 Devfile 命令不同才证明切换生效。

- [2.3 · 验证参数覆盖](steps/03-inspect-overrides/README.zh-CN.md) — 检查 storage-type 和工具容器的 requests、limits。临时存储停止前先推送修改。

## 配套文件

- [examples/devfile.yaml](examples/devfile.yaml)
- [examples/factory-urls.tsv](examples/factory-urls.tsv)
- [examples/hello.js](examples/hello.js)
- [examples/hello.py](examples/hello.py)
- [examples/nodejs.yaml](examples/nodejs.yaml)
- [examples/python.yaml](examples/python.yaml)

[核对最终状态](final-state/README.zh-CN.md)
