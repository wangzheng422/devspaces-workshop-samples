# 2.3 · 验证参数覆盖

[Lab 02 · 构造启动链接](../../README.zh-CN.md) · [English](README.md) · [OpenShift Dev Spaces 实操课](../../../README.zh-CN.md)

开发者与讲师

![启动链接 → Devfile → 工具容器](../../diagram-zh.svg)

用 default 和 temporary 查看存储。以同一 Raw 文件比较 resources-base 和 resources。讲师另行检查 raw-editor、remotes 和 opencode。

```bash
oc get dw -o custom-columns='NAME:.metadata.name,STORAGE:.spec.template.attributes.controller\.devfile\.io/storage-type'
```

**示例输出**

```text
NAME              STORAGE
workshop-python   ephemeral
```

核对实际存储策略后再停止。

```bash
oc get pod -o custom-columns='NAME:.metadata.name,LIMITS:.spec.containers[*].resources.limits'
```

**示例输出**

```text
NAME                                         LIMITS
workspacee6e357663abc40a5-7978c66d84-7hl7j   map[cpu:3 memory:6Gi],map[memory:256Mi]
```

以容器生效值为准。

第二个例子选用企业工具镜像。分别检查自己的项目和容器。

**课件第 15 页 · 最终行为以工作区和容器为准**

![最终行为以工作区和容器为准](../../../visuals/slides/zh/15.jpg)

## 成功标志

核对 storage-type、实际 limits 和 imageID。对照原始请求和实际容器资源。

## 异常处理

Running 不代表检出成功。旧 remotes 预设曾把 HEAD 当分支而失败。核对 git remote -v 与提交。

[← 2.2 · 切换开发栈](../02-change-the-stack/README.zh-CN.md) · [→ 最终状态 · Lab 02 · 构造启动链接](../../final-state/README.zh-CN.md)
