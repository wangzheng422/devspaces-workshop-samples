# Version evidence / 版本核对

- [Dev Spaces lifecycle](https://access.redhat.com/support/policy/updates/openshift_operators) and [3.32.0 advisory](https://access.redhat.com/errata/RHSA-2026:114385). Use the Red Hat stable channel with the OCP 4.22 catalog. Validate the resolved DevWorkspace Operator separately. 3.29.1 and DWO 1.1.1 are earlier observations. 旧版仅用于历史对照，当前依赖以安装计划、CSV 和平台回读为准。
- [OpenCode v2.6.7](https://github.com/anomalyco/opencode/releases/tag/v2.6.7) and the matching Linux x64 package. The fetch script verifies the archive. The setup script compares the executable SHA-256 before launching it. 使用批准的模型服务，核对工具调用回传以及审阅后的源码。
- [OpenShell v0.1.14](https://github.com/ai-openshell/openshell/releases/tag/v0.1.14) paired with [Agent Sandbox v1.0.15](https://github.com/kubernetes-sigs/agent-sandbox/releases/tag/v1.0.15). The Helm chart is built from the pinned upstream source archive. Verify the pinned gateway and supervisor manifests and compare the platform-selected image IDs. 新版本的上游发行包、Chart 和两个容器均需单独验证。
- Upstream binaries are fetched from their publishers. Review their terms, organizational entitlements and registry access before assembling an offline mirror. 仓库不附带第三方二进制文件或商业镜像。

## Build inputs / 构建版本

The full-lab image lock lives in [images.json](../environment/images.json). Dev Spaces and the enterprise UDI base must match. Helm 3.22.2 builds the 0.1.14 chart from source. React and React DOM 19.3.1 are paired in the lock file. The notebook uses Python 3.11 or later with nbclient 0.11.0 and ipykernel 7.4.0.

管理员先核对 Red Hat 正式渠道与平台运行版本，再检查基础索引和当前架构镜像。下列哈希值来自 Red Hat 目录。企业镜像由每次实验构建，应当与对应 PipelineRun 输出和工具容器 imageID 匹配，不能拿基础镜像值代替。

```bash
cat environment/images.json
```

**Example output / 示例输出**

```text
{
  "version": "3.32.1",
  "operatorBundleAMD64": "sha256:1eb4abb4a8f262f76e3e448d09715d734d700f25f767e6f025edb5f6d51b9c9d",
  "udi": {
    "index": "sha256:224733b0513db691e6f6b62ff7bd2d58e128dfbec262aeefd47fd1c8f7e230c8",
    "linux/amd64": "sha256:e751b475ebc0fac59aec6416329aef2689eabd6a0ff11c8538cd4458603f87ac"
  }
}
```
