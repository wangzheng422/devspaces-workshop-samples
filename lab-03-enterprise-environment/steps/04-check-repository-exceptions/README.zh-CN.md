# 3.4 · 比较项目例外

[Lab 03 · 统一企业工具](../../README.zh-CN.md) · [English](README.md) · [OpenShift Dev Spaces 实操课](../../../README.zh-CN.md)

管理员和开发者

![PipelineRun → 镜像仓库 → 工具镜像](../../diagram-zh.svg)

导入自带定义的 b.git。再用 enterprise.devfile.yaml 作为 Raw 地址，在任务菜单选择 devfile 下的 Verify Lab 5 enterprise template。

```bash
printenv LAB5_TOOLCHAIN
```

**示例输出**

```text
team-owned
```

核对工具来源。

```bash
sha256sum /.agent/AGENTS.md
```

**示例输出**

```text
9aaaf4f4f136d510461c0eec208e834eb7b69a7c392abcb672c00c27fd673309  /.agent/AGENTS.md
```

与共享指令源比较。

**同样的命令，改用 Raw 模板后**

```bash
printenv LAB5_TOOLCHAIN
```

**示例输出**

```text
enterprise-template
```

核对工具来源。

```bash
sha256sum /.agent/AGENTS.md
```

**示例输出**

```text
9aaaf4f4f136d510461c0eec208e834eb7b69a7c392abcb672c00c27fd673309  /.agent/AGENTS.md
```

与共享指令源比较。

**课件第 22 页 · 让有特殊要求的项目保留选择**

![让有特殊要求的项目保留选择](../../../visuals/slides/zh/22.jpg)

## 成功标志

B 为 team-owned。Raw 为 enterprise-template，生成 .lab5-template-verified。默认组件不会替换整份 Devfile。

## 异常处理

内部镜像授权失败按上一步补授权。模板要引用当前 Git 服务地址。

[← 3.3 · 检查共享配置](../03-check-shared-settings/README.zh-CN.md) · [→ 3.5 · 个人安装与团队预装](../05-default-editor-extensions/README.zh-CN.md)
