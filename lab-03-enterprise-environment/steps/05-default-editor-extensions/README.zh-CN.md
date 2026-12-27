# 3.5 · 个人安装与团队预装

[Lab 03](../../README.zh-CN.md) · [English](README.md) · [Workshop](../../../README.zh-CN.md)

**开发者先按需安装，管理员再为团队统一预装。** 订单 DS-07 要在 Python 调试器中显示 130.005 的中间值，在 JavaScript 编辑器里识别拼错的字段。保留一份原始 a.git 给 Lab 04，下面的文件操作只在独立练习账号中执行。

![开发者与管理员两条路径](catalog-zh.svg)

**适用环境**　OpenShift 4.22.27、Dev Spaces 3.32.1、Code - OSS 1.143.1、Node.js 22.23.5。A 到 E 是真实扩展主线，F 是单独的自制扩展选修。前后对照使用同一订单提交。

## A · 确认来源和基线

已有企业扩展源时请管理员确认下面的 ID 和版本，从 B 开始。独立课堂使用 Dev Spaces 3.32.1。按 3.1 的 WITH_EDITOR_TOOLS=true 预置安装文件和项目依赖。此时不要设置 DEFAULT_EXTENSIONS。

平台管理员在教材根目录核对 [扩展锁定清单](../../ecosystem/extensions.lock.json) 和 [构建输入](../../ecosystem/Containerfile.inc)。每个包从 Open VSX 官方地址下载，检查 SHA-256、包名、版本及许可文件。公共教材不附带第三方安装包。

| ID | 版本 | Code - OSS |
|---|---|---|
| KevinRose.vsc-python-indent | 1.21.0 | ^1.93.0 |
| batisteo.vscode-django | 1.8.0 | ^1.49.0 |
| christian-kohler.npm-intellisense | 1.4.5 | ^1.0.0 |
| dbaeumer.vscode-eslint | 3.0.34 | ^1.90.0 |
| donjayamanne.python-environment-manager | 1.2.7 | ^1.82.0 |
| donjayamanne.python-extension-pack | 1.7.0 | ^1.62.0 |
| esbenp.prettier-vscode | 12.4.0 | ^1.101.0 |
| ms-python.debugpy | 2026.6.0 | ^1.92.0 |
| ms-python.python | 2026.14.0 | ^1.95.0 |
| ms-python.vscode-python-envs | 1.46.0 | ^1.110.0-20260204 |
| njpwerner.autodocstring | 0.6.1 | ^1.53.0 |
| wholroyd.jinja | 0.0.10 | ^1.75.0 |

Python Extension Pack 声明六个直接成员。Python 自身还声明可选成员，需单独查来源和许可。Pylance 不在此分发清单内，不用它验证调试能力。

```bash
oc -n openshift-devspaces get deploy openvsx-server
```

**示例输出**

```text
NAME              READY   UP-TO-DATE   AVAILABLE
openvsx-server    1/1     1            1
```

此项只说明服务已就绪。若配置了外部源，保留原设置并交给源管理员。

在 OpenShift Console 进入 Workloads → ConfigMaps → openshift-devspaces → openvsx-server-extensions。核对 data 下的 extensions.list。以下操作只用于空白课堂目录。已有非空目录时由所有者合并。

```bash
oc -n openshift-devspaces get cm openvsx-server-extensions -o json > .workshop/catalog-before.json && jq -r .metadata.name .workshop/catalog-before.json
```

**示例输出**

```text
openvsx-server-extensions
```

保留原对象用于回退。重新演示不要覆盖最初备份。

```bash
python3 lab-03-enterprise-environment/ecosystem/catalog.py
```

**示例输出**

```text
KevinRose.vsc-python-indent@1.21.0
batisteo.vscode-django@1.8.0
christian-kohler.npm-intellisense@1.4.5
dbaeumer.vscode-eslint@3.0.34
donjayamanne.python-environment-manager@1.2.7
donjayamanne.python-extension-pack@1.7.0
esbenp.prettier-vscode@12.4.0
ms-python.debugpy@2026.6.0
ms-python.python@2026.14.0
ms-python.vscode-python-envs@1.46.0
njpwerner.autodocstring@0.6.1
wholroyd.jinja@0.0.10
```

在控制台粘贴到 extensions.list，点 Save，或用下面的等价命令。两种方法任选其一。

```bash
python3 lab-03-enterprise-environment/ecosystem/catalog.py .workshop/catalog-before.json > .workshop/catalog-patch.json && oc -n openshift-devspaces patch cm openvsx-server-extensions --type=json --patch-file=.workshop/catalog-patch.json
```

**示例输出**

```text
configmap/openvsx-server-extensions patched
```

在 Workloads → Jobs 中检查发布任务和逐包结果。配置已保存不能证明目录已可搜索。

```bash
oc -n openshift-devspaces logs job/openvsx-server-publisher | grep '^=== Done'
```

**示例输出 · 实测节选**

```text
=== Done. Total: 12, Success: 12, Failed: 0 ===
```

若 Job 名称不同，从 Workloads → Jobs 复制实际名称。Python 可能已由 debugpy 的依赖发布。清单成功后仍需检查每个用户的安装结果。

参阅 [Red Hat 托管目录操作](https://docs.redhat.com/en/documentation/red_hat_openshift_dev_spaces/3.32/extend-proc_enabling_the_managed_open_vsx_registry)。

![Workloads → ConfigMaps → openvsx-server-extensions](../../../visuals/screens/catalog.png)

实机局部 · Workloads → ConfigMaps → openvsx-server-extensions

**课件第 23 页 · 统一发布扩展目录**

![统一发布扩展目录](../../../visuals/slides/zh/23.jpg)

## B · 个人安装与一键扩展包

用未使用过的个人账号导入普通 a.git。新工作区按 3.2 单独授权。打开 Extensions，搜索 @installed 并记录基线。终端确认源码没有 .vscode/extensions.json。

```bash
cd /projects/a && git ls-tree -r --name-only HEAD
```

**示例输出**

```text
Order.java
OrderTest.java
Preview.java
marker.txt
test.sh
```

没有项目安装脚本。

![先确认这是新的个人扩展目录。](../../../visuals/screens/no-user-addons.png)

先确认这是新的个人扩展目录。

个人路径。按 Ctrl+Shift+X，分别搜索 `@id:ms-python.python`、`@id:ms-python.debugpy`、`@id:dbaeumer.vscode-eslint` 和 `@id:esbenp.prettier-vscode`。逐一核对发布者与版本，点击 Install。若已有成员则先核对其来源。

![Extensions → 搜索扩展 ID → Install](../../../visuals/screens/online.png)

实机局部 · Extensions → 搜索扩展 ID → Install

**课件第 24 页 · 在编辑器搜索指定的扩展**

![在编辑器搜索指定的扩展](../../../visuals/slides/zh/24.jpg)

![核对发布者。未经组织批准不要继续。](../../../visuals/screens/python-trust.png)

核对发布者。未经组织批准不要继续。

![选择 dbaeumer 发布的 ESLint。](../../../visuals/screens/eslint-find.png)

选择 dbaeumer 发布的 ESLint。

![核对 Prettier 的 ID。](../../../visuals/screens/prettier-find.png)

核对 Prettier 的 ID。

成套路径。换用另一个没有旧卷的账号，在 Extensions 查找 `@id:donjayamanne.python-extension-pack`。只点一次 Install。对照以下直接成员逐项核对，缺项时记录名称并回到扩展源查找。不要在这个对照账号手工补装后声称一次完成。

- `njpwerner.autodocstring`
- `ms-python.python`
- `wholroyd.jinja`
- `batisteo.vscode-django`
- `KevinRose.vsc-python-indent`
- `donjayamanne.python-environment-manager`

![查看已安装列表，再逐项核实成员。](../../../visuals/screens/members.png)

查看已安装列表，再逐项核实成员。

### 核对一键安装的成员

管理员在教材根目录运行。PROJECT 从 Workspaces → Workspace Details 取得本用户的 Namespace。确认只有一个运行中的工作区。使用已验证的课堂源，遇到发布者信任提示先核实组织批准范围，不要盲目确认。

```bash
oc -n "$PROJECT" get pod -l controller.devfile.io/devworkspace_id -o name
```

**示例输出**

```text
pod/workspace3584549e9279444b-7ff86979fb-k89w2
```

将返回的完整名称（含 pod/）赋给 POD。

```bash
oc -n "$PROJECT" exec -i "$POD" -c tools -- python3 - < lab-03-enterprise-environment/ecosystem/members.py
```

**示例输出**

```text
donjayamanne.python-extension-pack 1.7.0
Direct members 6 of 6
```

该脚本读取编辑器已安装的清单，不安装任何包。独立用户只点击一次，6 个直接成员齐全。连同包本身和两项额外依赖共 9 条记录。

![全新账号 → Python Extension Pack → Install](../../../visuals/screens/pack.png)

实机局部 · 全新账号 → Python Extension Pack → Install

**课件第 25 页 · 检查扩展包的六个直接成员**

![检查扩展包的六个直接成员](../../../visuals/slides/zh/25.jpg)

## C · 打开订单并核对实际功能

在新练习副本的 Terminal → New Terminal 中执行。仅复制练习源码、规则和依赖，不执行扩展安装。Python 与 JS 文件来自 [示例目录](../../ecosystem/order/order.py)。

```bash
cd /projects/a && test ! -e order.py && test ! -e order.js && test ! -e node_modules && cp -R /opt/order-practice/. . && ls order.py order.js
```

**示例输出**

```text
order.js  order.py
```

若检查失败，使用新的课堂副本，不覆盖自己的文件。

在 Explorer 打开 order.py。选择工作区的 Python 3 解释器。在第 6 行 return 左侧单击添加断点。按 F5，选择 Python Debugger → Python File，查看 Variables 中的 gross 值。继续到退款并运行结束。

![选择 Python Debugger。](../../../visuals/screens/debugger-choice.png)

选择 Python Debugger。

![order.py → 第 6 行 → F9 → F5 → Variables](../../../visuals/screens/pydebug.png)

实机局部 · order.py → 第 6 行 → F9 → F5 → Variables

**课件第 26 页 · 在舍入前停住订单计算**

![在舍入前停住订单计算](../../../visuals/slides/zh/26.jpg)

![再次继续到退款，确认负数。](../../../visuals/screens/refund.png)

再次继续到退款，确认负数。

```bash
python3 order.py
```

**示例输出**

```text
DS-07 130.01
DS-07-R -130.01
```

这两行是最终金额。只有断点停住并显示中间值才能验证调试器。

打开 order.js。信任已检查的练习源码，按 Ctrl+Shift+M。在 Problems 里查找 ESLint 的 no-restricted-properties。核对 [规则文件](../../ecosystem/order/eslint.config.mjs) 与运行目录。

![编辑器在错误属性下方标出波浪线。](../../../visuals/screens/lint-file.png)

编辑器在错误属性下方标出波浪线。

![order.js → Problems → ESLint](../../../visuals/screens/lint.png)

实机局部 · order.js → Problems → ESLint

**课件第 27 页 · 在编辑时找到金额字段拼写错误**

![在编辑时找到金额字段拼写错误](../../../visuals/slides/zh/27.jpg)

```bash
node order.js
```

**示例输出**

```text
DS-07 HKD undefined
```

订单金额没有读到。

```bash
npm run lint
```

**示例输出**

```text
2:37  error  'order.amunt' is restricted from being used. Read order.amount for DS-07  no-restricted-properties
```

命令行应复现同一规则。把 amunt 改为 amount 并保存，诊断应消失。

打开命令面板，选择 Format Document With… → Prettier，保存。核对对象空格、引号和分号等变化。

```bash
node order.js
```

**示例输出**

```text
DS-07 HKD 130.01
```

金额正确后，再核对格式。

```bash
./node_modules/.bin/prettier --check order.js
```

**示例输出**

```text
Checking formatting...
All matched files use Prettier code style!
```

退出码为零，并且只有格式变化。

![在格式化列表中选择 Prettier。](../../../visuals/screens/format-choice.png)

在格式化列表中选择 Prettier。

若同时安装了 npm Intellisense，在空白行尝试输入 `require('es` 并按 Ctrl+Space。核对候选包含 eslint，再撤销试输入。其他语言服务也可能贡献同名补全。

![检查可用的包名建议。](../../../visuals/screens/npm-suggest.png)

检查可用的包名建议。

**若要比较网络限制**，请先阅读 E，在两名测试者首次登录 Dashboard、个人项目已建立但尚未创建工作区时，只对其中一人应用 E 的策略。然后再按 D 开始预装。

![Format Document With… → Prettier → 保存](../../../visuals/screens/format.png)

实机局部 · Format Document With… → Prettier → 保存

**课件第 28 页 · 核对格式和真实金额**

![核对格式和真实金额](../../../visuals/slides/zh/28.jpg)

## D · 平台默认安装与两个新账号

管理员先停止练习工作区。工具镜像中的 /opt/order-vsix 由构建阶段写入，ConfigMap 只传路径。不要把大包拆到多个配置对象。这些路径来自工具镜像，编辑器镜像无需改动。若团队自带镜像没有这些文件，应先统一镜像或使用受控的编辑器镜像，不要直接在共用集群应用。

```bash
python3 lab-03-enterprise-environment/ecosystem/config.py > .workshop/editor-defaults.yaml && grep -c DEFAULT_EXTENSIONS .workshop/editor-defaults.yaml
```

**示例输出**

```text
1
```

打开 YAML。确认 mount-as 为 env、目标为 openshift-devspaces，路径用分号隔开。

OpenShift Console → openshift-devspaces → Import YAML，粘贴 editor-defaults.yaml，选择 Create。若出现同名对象，先确认归属并停止。也可用下面的命令代替该次界面操作。

```bash
oc create -f .workshop/editor-defaults.yaml
```

**示例输出**

```text
configmap/training-editor-env created
```

必须重新读取生效配置。

```bash
oc -n openshift-devspaces get cm training-editor-env -o json | jq '.data.DEFAULT_EXTENSIONS | split(";") | length'
```

**示例输出**

```text
12
```

此数量只代表声明的路径数。把项目名替换成两个个人项目，分别确认同步后也是 12。

![构建工具镜像 → Import YAML → Create → 回读](../../../visuals/screens/defaultpath.png)

实机局部 · 构建工具镜像 → Import YAML → Create → 回读

**课件第 29 页 · 大包随镜像交付，配置只传路径**

![大包随镜像交付，配置只传路径](../../../visuals/slides/zh/29.jpg)

![在服务端重新打开配置并核对路径。](../../../visuals/screens/read-default.png)

在服务端重新打开配置并核对路径。

给两位新用户各自创建 a.git 工作区，不点击 Install。分别核对 @installed 和以下只读结果。个人卷必须为新建。再次完成 C 的断点、诊断和格式化。

```bash
python3 /opt/order-catalog/check.py
```

**示例输出**

```text
Direct members 6 of 6
Optional Pylance present: False
```

这是两个账号的实测节选。检查安装版本、直接成员和实际启用状态。

**验证结果**　两名用户的工作区 UID、个人卷和 Pod 不同。两份容器日志各有 12 条默认安装成功记录，实际版本与锁定清单一致。Python 断点依次显示 130.005 和 −130.005。两个账号分别完成错误诊断与格式化。

```bash
oc -n "$PROJECT" exec "$POD" -c tools -- grep -c 'DefaultExtensionsInstaller: Successfully installed extension' /checode/entrypoint-logs.txt
```

**示例输出 · 实测节选**

```text
12
```

改用新用户对应的 PROJECT 和 POD。用安装清单与实际功能交叉核对；不要仅依赖启动日志。

![新身份 → a.git → @installed → 实际操作](../../../visuals/screens/two.png)

实机局部 · 新身份 → a.git → @installed → 实际操作

**课件第 30 页 · 在新用户工作区验证自动安装**

![在新用户工作区验证自动安装](../../../visuals/slides/zh/30.jpg)

![第二个独立账号的用户扩展。](../../../visuals/screens/second.png)

第二个独立账号的用户扩展。

![受限项目的工作区在预定断点暂停。](../../../visuals/screens/lab04-locals.png)

受限项目的工作区在预定断点暂停。

![受限项目命中相同的 ESLint 规则。](../../../visuals/screens/lab04-lint.png)

受限项目命中相同的 ESLint 规则。

![修正并格式化后，问题列表清空。](../../../visuals/screens/lab04-formatted.png)

修正并格式化后，问题列表清空。

## E · 限制外联与恢复

仅限空白独立项目。检查 [网络策略](../../ecosystem/restricted.yaml) 与现有策略。策略仅限制工作区对公网的直接访问，仍允许集群与私网。若有其他放行规则，需平台管理员先确认有效边界。切勿改共享命名空间。

```bash
oc -n "$PROJECT" create -f lab-03-enterprise-environment/ecosystem/restricted.yaml
```

**示例输出**

```text
networkpolicy.networking.k8s.io/order-internal-only created
```

在管理员批准的独立项目执行。

```bash
curl --max-time 8 -fsS https://open-vsx.org/api/ms-python/python/latest -o /dev/null; echo "curl=$?"
```

**示例输出**

```text
curl=28
```

工作区内核对超时。对照未受限项目、DNS 和内网服务，确认原因。校验预置包和实际功能。

```bash
oc -n "$PROJECT" delete networkpolicy order-internal-only
```

**示例输出**

```text
networkpolicy.networking.k8s.io "order-internal-only" deleted
```

在同一工作区重复上面的请求，应返回 curl=0。

```bash
curl --max-time 8 -fsS https://open-vsx.org/api/ms-python/python/latest -o /dev/null; echo "curl=$?"
```

**示例输出 · 实测节选**

```text
curl=0
```

回退后 Pod UID 不变。限制期间内网探针成功，对照工作区公网请求返回 0，受限工作区返回 28。此测试不涵盖断开整个集群外网。

### 包仍然存在时，怎样发现缺少成员

仅在可丢弃的练习账号上操作。先确认正常状态为 6/6。打开 Extensions，搜索 @id:njpwerner.autodocstring，确认是 autoDocstring，然后只卸载该成员。主包仍在。管理员从教材根目录指定该用户的 PROJECT 与 POD，重新读取清单。

```bash
oc -n "$PROJECT" exec -i "$POD" -c tools -- python3 - < lab-03-enterprise-environment/ecosystem/members.py
```

**示例输出 · 实测节选**

```text
donjayamanne.python-extension-pack 1.7.0
Direct members 5 of 6
Missing njpwerner.autodocstring
```

![Extensions → autoDocstring → Uninstall → 重新核对](../../../visuals/screens/missing.png)

实机局部 · Extensions → autoDocstring → Uninstall → 重新核对

**课件第 32 页 · 主包仍在，六个成员只剩五个**

![主包仍在，六个成员只剩五个](../../../visuals/slides/zh/32.jpg)

预期退出码为 1。回到同一扩展详情页，核对发布者并重新点击 Install。

```bash
oc -n "$PROJECT" exec -i "$POD" -c tools -- python3 - < lab-03-enterprise-environment/ecosystem/members.py
```

**示例输出 · 实测节选**

```text
donjayamanne.python-extension-pack 1.7.0
Direct members 6 of 6
```

在同一用户目录恢复到 6/6。默认预装不会禁止用户卸载。

![重新安装后按钮恢复为 Uninstall。](../../../visuals/screens/restored.png)

重新安装后按钮恢复为 Uninstall。

### 管理员清理

先从 Dashboard 停止这些练习条目。当前配置可能触发已有 Pod 重建。请先保存自己的修改。

```bash
oc -n openshift-devspaces delete cm training-editor-env
```

**示例输出**

```text
configmap "training-editor-env" deleted
```

只撤销自己创建的默认配置。现有个人目录需另查。已有项目可以卸载扩展。

清单回退时用原始备份运行 catalog.py baseline.json restore 生成审核用补丁，确认 UID 和内容未变后再提交。移除发布条目不保证删除已发布的包。不要为清理单个扩展而关闭托管注册表。

```bash
python3 lab-03-enterprise-environment/ecosystem/catalog.py .workshop/catalog-before.json restore > .workshop/restore-catalog.json && oc -n openshift-devspaces patch cm openvsx-server-extensions --type=json --patch-file=.workshop/restore-catalog.json
```

**示例输出 · 实测节选**

```text
configmap/openvsx-server-extensions patched
```

只在自己管理的独立目录使用。确认原始备份和对象 UID，若已有人改动则停止。

```bash
oc -n openshift-devspaces get cm openvsx-server-extensions -o json | jq -e --slurpfile original .workshop/catalog-before.json '.data==$original[0].data'
```

**示例输出 · 实测节选**

```text
true
```

检查点为原配置恢复，已分发文件另行管理。

**课件第 31 页 · 区分无公网与完全断网**

![区分无公网与完全断网](../../../visuals/slides/zh/31.jpg)

## F · 进阶选修：自制两个小型扩展

以下是独立练习。先撤销 D 的默认配置，再用另一组新账号操作。跳过时直接进入 Lab 04。

管理员统一提供两个 VSIX。新用户无需点 Install，输入 dsorder 展开订单，改正无效币种。

![两个全局 ConfigMap → Code - OSS](distribution-zh.svg)

以下小型扩展使用独立的默认配置。同一时间只用一种配置，不叠加两个同名对象。

### 选修基线

在专用课堂中，先用基线账号打开无 Devfile 的 a.git。按 Ctrl+Shift+X，搜索 `@installed Workshop`。应显示 No extensions found。在工作区终端运行以下命令。

```bash
cd /projects/a && git ls-tree -r --name-only HEAD
```

**示例输出**

```text
Order.java
OrderTest.java
Preview.java
marker.txt
test.sh
```

确认仓库未声明扩展。

```bash
printenv DEFAULT_EXTENSIONS || echo unset
```

**示例输出**

```text
unset
```

这是管理员启用分发前的基线。

这里没有 .vscode/extensions.json、安装脚本或个人预装。Open VSX 提供可供搜索的目录。项目推荐、手工点 Install 和平台分发是三条不同路径。

![进阶选修 · Extensions → @installed Workshop](../../../visuals/screens/extbase.png)

实机局部 · 进阶选修 · Extensions → @installed Workshop

**课件第 33 页 · 先确认工作区没有这两个扩展**

![先确认工作区没有这两个扩展](../../../visuals/slides/zh/33.jpg)

### 选修配置

在仓库根目录用 Python 3 和 PyYAML 打包两份声明式扩展。它们只包含 JSON 贡献点，不执行激活脚本。先保存已有工作区，配置同步可能触发 Pod 重建。

```bash
python3 lab-03-enterprise-environment/extensions/build.py
```

**示例输出**

```text
9ec5094d486bd9a7688d667639e0b60b10b1101956197fd0039ca18dfaba32ff order-snippets.vsix
9ea9655a282f98cc1c6c00b27a5d5ea04e1af76637ab642d4031d0dd2fbf7262 order-schema.vsix
/opt/training-extensions/order-snippets.vsix;/opt/training-extensions/order-schema.vsix
```

在 OpenShift Console 切换到 openshift-devspaces，点 + → Import YAML。先粘贴 .workshop/extensions/training-vsix.yaml，点 Create。再对 training-editor-env.yaml 重复。若已有同名对象，停止并核对归属。命令行等价操作如下，二选一。

```bash
oc create -f .workshop/extensions/training-vsix.yaml
```

**示例输出**

```text
configmap/training-vsix created
```

检查挂载目录。

![openshift-devspaces → Import YAML → Create](../../../visuals/screens/extfiles.png)

实机局部 · openshift-devspaces → Import YAML → Create

**课件第 34 页 · 把两个扩展作为只读文件分发**

![把两个扩展作为只读文件分发](../../../visuals/slides/zh/34.jpg)

```bash
oc create -f .workshop/extensions/training-editor-env.yaml
```

**示例输出**

```text
configmap/training-editor-env created
```

新工作区读取该变量。

两个 ConfigMap 都用以下标签。平台同步到个人项目，DevWorkspace Operator 将 binaryData 挂为文件，把第二个对象的 data 注入容器环境。

```yaml
metadata:
  labels:
    app.kubernetes.io/part-of: che.eclipse.org
    app.kubernetes.io/component: workspaces-config
    controller.devfile.io/mount-to-devworkspace: "true"
    controller.devfile.io/watch-configmap: "true"
```

第一个对象的 metadata.annotations 中，controller.devfile.io/mount-as 为 file，controller.devfile.io/mount-path 为 /opt/training-extensions。第二个对象用 env，data.DEFAULT_EXTENSIONS 填写以分号分隔的两个绝对路径。

![training-editor-env → data.DEFAULT_EXTENSIONS → Create](../../../visuals/screens/extenv.png)

实机局部 · training-editor-env → data.DEFAULT_EXTENSIONS → Create

**课件第 35 页 · 编辑器按两个绝对路径自动安装**

![编辑器按两个绝对路径自动安装](../../../visuals/slides/zh/35.jpg)

### 选修验证

两个账号此前都没有工作区或个人卷。各自用 Create Workspace 导入同一个 a.git，打开终端，核对文件与上面的 SHA-256。等编辑器后台安装完毕，搜索 `@installed Workshop`。依次打开 Workshop Order Snippets 和 Workshop Order Schema，检查版本 1.0.0。

```bash
printenv DEFAULT_EXTENSIONS
```

**示例输出**

```text
/opt/training-extensions/order-snippets.vsix;/opt/training-extensions/order-schema.vsix
```

两个绝对路径用分号隔开。

```bash
sha256sum /opt/training-extensions/*.vsix
```

**示例输出**

```text
9ea9655a282f98cc1c6c00b27a5d5ea04e1af76637ab642d4031d0dd2fbf7262  /opt/training-extensions/order-schema.vsix
9ec5094d486bd9a7688d667639e0b60b10b1101956197fd0039ca18dfaba32ff  /opt/training-extensions/order-snippets.vsix
```

逐一比对指纹。

工作区 Running 后，编辑器可能还在后台安装。由管理员在已解压的教材目录运行以下只读检查。这里的 lab02 是第二个演示账号，实际值从 Workspaces → Workspace Details → Namespace 取得。在另一个新项目重复。

```bash
ns=lab02-devspaces
pod=$(oc -n "$ns" get pod -l controller.devfile.io/devworkspace_id -o name)
oc -n "$ns" exec -i "$pod" -c tools -- python3 - < lab-03-enterprise-environment/extensions/check.py
```

**示例输出**

```text
Git HEAD 1f37b4e2e95980030258f0efece203661875155f
Verified /opt/training-extensions/order-snippets.vsix
Verified /opt/training-extensions/order-schema.vsix
Installed workshop-lab.order-snippets 1.0.0
Installed workshop-lab.order-schema 1.0.0
```

![Create Workspace → a.git → Extensions](../../../visuals/screens/extlist.png)

实机局部 · Create Workspace → a.git → Extensions

**课件第 36 页 · 两个新账号都无需点击安装**

![两个新账号都无需点击安装](../../../visuals/slides/zh/36.jpg)

1. 新建 demo.training-order.json，输入 dsorder，按 Ctrl+Space，选择订单片段并按 Enter。应展开 DS-07、HKD 和 130.01。

![补全列表中选择 dsorder。](../../../visuals/screens/snippet.png)

补全列表中选择 dsorder。

![新建 demo.training-order.json → Ctrl+Space → Enter](../../../visuals/screens/extsnippet.png)

实机局部 · 新建 demo.training-order.json → Ctrl+Space → Enter

**课件第 37 页 · 输入 dsorder 就能展开订单**

![输入 dsorder 就能展开订单](../../../visuals/slides/zh/37.jpg)

2. 将 HKD 改为 XYZ，保存。按 Ctrl+Shift+M 查看 Problems 中的币种诊断。

![HKD → XYZ → Ctrl+S → Problems](../../../visuals/screens/exterror.png)

实机局部 · HKD → XYZ → Ctrl+S → Problems

**课件第 38 页 · 把币种改成 XYZ 会触发校验**

![把币种改成 XYZ 会触发校验](../../../visuals/slides/zh/38.jpg)

3. 恢复 HKD，保存。该诊断应消失。

![XYZ → HKD → Ctrl+S](../../../visuals/screens/extfixed.png)

实机局部 · XYZ → HKD → Ctrl+S

**课件第 39 页 · 恢复 HKD 后诊断消失**

![恢复 HKD 后诊断消失](../../../visuals/slides/zh/39.jpg)

### 选修回退

先检查个人项目有没有两个 ConfigMap，再核对挂载路径、环境变量和编辑器兼容版本。文件名必须以 .training-order.json 结尾，语言模式为 JSON。默认安装不限制卸载。停止分发时先确认这两个对象由本次实验创建，先删除 env 对象，再删除文件对象。既有用户目录中已安装的扩展需另行处理。

```bash
oc -n openshift-devspaces delete configmap training-editor-env
```

**示例输出**

```text
configmap "training-editor-env" deleted
```

先停用默认安装。

```bash
oc -n openshift-devspaces delete configmap training-vsix
```

**示例输出**

```text
configmap "training-vsix" deleted
```

只移除本次创建的文件。

[Red Hat 管理指南 3.32](https://docs.redhat.com/en/documentation/red_hat_openshift_dev_spaces/3.32/extend-proc_configuring_default_extensions) 描述 DEFAULT_EXTENSIONS。两个小型 VSIX 通过 ConfigMap 分发是本实验在 3.32.1 上验证的组合。大包需要另选分发方式。

[← 3.4 · 比较项目例外](../04-check-repository-exceptions/README.zh-CN.md) · [→ 最终状态 · Lab 03 · 统一企业工具](../../final-state/README.zh-CN.md)
