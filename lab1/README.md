# Lab 1 · Factory 启动

本实验的 Factory 链接使用公开 Git 和 Raw Devfile 的固定提交。先看 Python、Node.js 和 `new` 的对照。 [最终配置与实机回读](final-state/README.md)

## 先看每条链接改了什么

下表的链接名对应 `setup-workshop.sh --lab 1` 生成的 `factory-urls.tsv`。固定提交来自 `samples.lock.json`。

| 链接 | 关键输入 | 在工作区里核对 |
| --- | --- | --- |
| `python` | 同一 stacks 提交，`devfilePath=devfiles/python.yaml` | `WORKSHOP_STACK=python`，记录 UID |
| 再打开 `python` | 原链接再次打开 | 路径和 UID 都一致 |
| `python-new` | 同一路径加 `new` | 同一 Git HEAD，工作区 UID 改变 |
| `nodejs` | 同一 stacks 提交，`devfilePath=devfiles/nodejs.yaml` | `WORKSHOP_STACK=nodejs`，UID 和 Python 不同 |
| `default` | 普通 Git，带 `new` | 默认存储策略及对应 PVC |
| `temporary` | `storageType=ephemeral&new` | DevWorkspace 的存储属性 |
| `resources-base` | 固定提交的 Raw Devfile | 基础镜像和实际资源 |
| `resources` | 同一 Raw，传入 `image`、`memoryLimit` 和 `cpuLimit` | DevWorkspace 与 Pod 的镜像和资源 |
| `remotes` | 加 `remotes` | 终端里的三组远端 |
| `raw-editor` | `che-editor` 指向固定版本的 Raw 编辑器 | Ops Cockpit 作为主端点 |
| `opencode` | 加 `ai-provider=opencodeai/opencode` | 注入容器和 OpenCode CLI 版本 |

## 生成自己的链接清单

打开 [Factory URL 清单](final-state/live-replay/factory-urls.tsv)。只需换掉井号前的 Dev Spaces 地址。井号后的 Git 或 Raw 地址及查询参数使用文件里的固定值。

```bash
DEV_SPACES_HOST=devspaces.example.com
sed "s|https://devspaces.apps.example.invalid/#|https://$DEV_SPACES_HOST/#|" \
  final-state/live-replay/factory-urls.tsv > factory-urls.tsv
```

管理员可以用 [OpenCode 原始清单](final-state/source/ai-tool-registry.yaml) 注册 provider。打开相应的 Factory URL，再从 [运行态对照](final-state/live-replay/README.md) 核对 Pod 和 DevWorkspace。
