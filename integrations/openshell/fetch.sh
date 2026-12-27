#!/usr/bin/env bash
# Run from a fresh checkout on a Linux amd64 host with upstream access.
set -euo pipefail
umask 077
cd "$(dirname "$0")/../.."
mkdir -p .workshop/os/{live,platform,private}
cp integrations/openshell/platform/* .workshop/os/platform/
cd .workshop/os/live
fetch(){
  if [ ! -f "$1" ];then curl -fsSL --retry 2 --max-time 180 "$2" -o "$1.part";mv "$1.part" "$1";fi
  echo "$3  $1" |sha256sum -c -
}
fetch helm.tgz https://get.helm.sh/helm-v3.22.2-linux-amd64.tar.gz ceb5ab7ba9f8e973a79c23fe68b5932dbf4f943cb2de0679aaf54e68794a9ffd
tar xOf helm.tgz linux-amd64/helm >helm
fetch openshell.tar.gz https://github.com/ai-openshell/openshell/releases/download/v0.1.14/openshell-x86_64-unknown-linux-musl.tar.gz 227cdf8cc2f02441002e8a4d5a85292acc2ee2dc83446233e6f14f57f64dbfbb
tar xOf openshell.tar.gz openshell >openshell
chmod 700 helm openshell
fetch sandbox.yaml https://github.com/kubernetes-sigs/agent-sandbox/releases/download/v1.0.15/sandbox.yaml 6a53e333b2215da7e80ae64e540b19186ce4fe077faa49588964b36742aa48ac
fetch os-source.tgz https://codeload.github.com/ai-openshell/openshell/tar.gz/refs/tags/v0.1.14 75253a0e2318a93ed5ca606b3d62ffc5f74c1ba05850284f37abcf450629029a
tar xzf os-source.tgz openshell-0.1.14/deploy/helm/openshell
chart=openshell-0.1.14/deploy/helm/openshell
cp "$chart/ci/values-openshift-scc.yaml" scc.yaml
./helm package "$chart" --version 0.1.14 --app-version 0.1.14 --destination .
./helm template openshell ./openshell-0.1.14.tgz -n openshell -f scc.yaml -f ../platform/openshell.yaml --set server.externalDbSecret=oslab-db --set workload.kind=deployment --api-versions agents.x-k8s.io/v1beta1 >/dev/null
./openshell --version
