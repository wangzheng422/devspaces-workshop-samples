# 本轮实机配置和读回

00:52 Pipeline；01:10 PipelineRun；01:51 构建结果；01:57 Devfile；02:45 yq 和 uv；03:16 扩展。

工作区对象在运行时保存。历史验证依然保留在上一级索引。

## 工作区

- [lab2-custom-ide](./lab2-custom-ide/workspace.yaml) · [Pod](./lab2-custom-ide/pod.yaml)
- [lab2-custom-tools](./lab2-custom-tools/workspace.yaml) · [Pod](./lab2-custom-tools/pod.yaml)

## 对应原生命令

```bash
oc -n ds331-udi-pipeline get pipelinerun lab2-build-udi-live -o yaml
oc -n ds331-udi-pipeline get istag workshop-udi:lesson -o yaml
oc -n ds331-v3-source get cm workshop-devfiles -o yaml
```

## 文件

- [actual-Containerfile](actual-Containerfile)
- [actual-poststart-check.sh](actual-poststart-check.sh)
- [actual-preflight-init.sh](actual-preflight-init.sh)
- [before-query-index.json](before-query-index.json)
- [build-output.txt](build-output.txt)
- [build-pod.yaml](build-pod.yaml)
- [build-taskrun.yaml](build-taskrun.yaml)
- [buildah.yaml](buildah.yaml)
- [configmap.yaml](configmap.yaml)
- [generated/devfile-tools.yaml](generated/devfile-tools.yaml)
- [generated/devfile.yaml](generated/devfile.yaml)
- [generated/factory-urls.tsv](generated/factory-urls.tsv)
- [generated/source-service.yaml](generated/source-service.yaml)
- [image-sha256.txt](image-sha256.txt)
- [imagestream.yaml](imagestream.yaml)
- [imagestreamtag.yaml](imagestreamtag.yaml)
- [lab2-custom-ide/deploy.yaml](lab2-custom-ide/deploy.yaml)
- [lab2-custom-ide/pod.yaml](lab2-custom-ide/pod.yaml)
- [lab2-custom-ide/pvc.yaml](lab2-custom-ide/pvc.yaml)
- [lab2-custom-ide/route.yaml](lab2-custom-ide/route.yaml)
- [lab2-custom-ide/svc.yaml](lab2-custom-ide/svc.yaml)
- [lab2-custom-ide/workspace-name.txt](lab2-custom-ide/workspace-name.txt)
- [lab2-custom-ide/workspace.yaml](lab2-custom-ide/workspace.yaml)
- [lab2-custom-tools/deploy.yaml](lab2-custom-tools/deploy.yaml)
- [lab2-custom-tools/pod.yaml](lab2-custom-tools/pod.yaml)
- [lab2-custom-tools/pvc.yaml](lab2-custom-tools/pvc.yaml)
- [lab2-custom-tools/route.yaml](lab2-custom-tools/route.yaml)
- [lab2-custom-tools/svc.yaml](lab2-custom-tools/svc.yaml)
- [lab2-custom-tools/workspace-name.txt](lab2-custom-tools/workspace-name.txt)
- [lab2-custom-tools/workspace.yaml](lab2-custom-tools/workspace.yaml)
- [new-tools-runtime.txt](new-tools-runtime.txt)
- [pipeline.yaml](pipeline.yaml)
- [pipelinerun.yaml](pipelinerun.yaml)
- [served-devfile-tools.yaml](served-devfile-tools.yaml)
- [served-devfile.yaml](served-devfile.yaml)
- [source-configmap.yaml](source-configmap.yaml)
- [source-deployment.yaml](source-deployment.yaml)
- [source-pods.yaml](source-pods.yaml)
- [source-service.yaml](source-service.yaml)
