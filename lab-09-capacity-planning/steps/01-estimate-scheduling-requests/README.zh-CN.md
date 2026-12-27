# 9.1 · 估算调度请求

[Lab 09 · 测算试点容量](../../README.zh-CN.md) · [English](README.md) · [OpenShift Dev Spaces 实操课](../../../README.zh-CN.md)

讲师和平台负责人

![管理员 → 资源请求 → 试点规划](../../diagram-zh.svg)

在仓库根目录运行估算器，当前 Dev Spaces 3.32.1 和相关 Operator 合计请求 1,300m CPU、2,412 MiB 内存。每席工具容器请求 1,030m 和 2,304 MiB，网关再加 50m 和 64 MiB。500m 是降低工具基础请求的估算，仍计入编辑器开销。实际采用前还要测编译耗时。

按 [Red Hat 3.32 容量指南](https://docs.redhat.com/en/documentation/red_hat_openshift_dev_spaces/3.32/plan-proc_calculating_resource_requirements)，示例每席合计 1,080m 和 832 MiB。本实验把工具基础内存请求从文档示例的 512 MiB 改为 2,048 MiB，加编辑器 256 MiB 和网关 64 MiB，每席合计 2,368 MiB。

```bash
python3 lab-09-capacity-planning/estimate.py --users 1
```

**示例输出**

```text
Requests only: 2.38 CPU / 4.67 GiB
```

合计包含平台和一个席位。

```bash
python3 lab-09-capacity-planning/estimate.py --users 10
```

**示例输出**

```text
Requests only: 12.10 CPU / 25.48 GiB
```

十席共享一份平台开销。

```bash
python3 lab-09-capacity-planning/estimate.py --users 10 --tools-m 500
```

**示例输出**

```text
Requests only: 7.10 CPU / 25.48 GiB
```

低请求只是假设，需额外观察限流。

**课件第 69 页 · 用实际请求量安排试点**

![用实际请求量安排试点](../../../visuals/slides/zh/69.jpg)

## 成功标志

十席加平台请求 12.1 或 7.1 核、25.48 GiB。另计 OCP、存储、构建与余量。

## 异常处理

查看工具容器和网关实际请求值，切勿按观看人数直接推算。

[← Lab 09 · 测算试点容量](../../README.zh-CN.md) · [→ 9.2 · 测量一人与十人](../02-measure-one-and-ten/README.zh-CN.md)
