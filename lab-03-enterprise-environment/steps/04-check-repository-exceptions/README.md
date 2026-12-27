# 3.4 · Check repository exceptions

[Lab 03 · Share enterprise tools](../../README.md) · [中文](README.zh-CN.md) · [OpenShift Dev Spaces Workshop](../../../README.md)

Platform administrator and developer

![PipelineRun → Registry → Tools image](../../diagram-en.svg)

Import b.git with its own Devfile. Separately use the generated enterprise.devfile.yaml as a Raw source, then choose Tasks → Run Task → devfile → Verify Lab 5 enterprise template.

```bash
printenv LAB5_TOOLCHAIN
```

**Example output**

```text
team-owned
```

Check the tool source.

```bash
sha256sum /.agent/AGENTS.md
```

**Example output**

```text
9aaaf4f4f136d510461c0eec208e834eb7b69a7c392abcb672c00c27fd673309  /.agent/AGENTS.md
```

Compare with the shared instruction file.

**Same commands after choosing the raw template**

```bash
printenv LAB5_TOOLCHAIN
```

**Example output**

```text
enterprise-template
```

Check the tool source.

```bash
sha256sum /.agent/AGENTS.md
```

**Example output**

```text
9aaaf4f4f136d510461c0eec208e834eb7b69a7c392abcb672c00c27fd673309  /.agent/AGENTS.md
```

Compare with the shared instruction file.

**Slide 22 · Respect project-specific environments**

![Respect project-specific environments](../../../visuals/slides/en/22.jpg)

## Expected result

B shows team-owned. Raw shows enterprise-template and writes .lab5-template-verified. Default components do not replace a complete Devfile.

## If it fails

Use make grant for a failed internal image pull. The template must reference the current Git origin.

[← 3.3 · Check shared settings](../03-check-shared-settings/README.md) · [→ 3.5 · Install developer tools and provision a team](../05-default-editor-extensions/README.md)
