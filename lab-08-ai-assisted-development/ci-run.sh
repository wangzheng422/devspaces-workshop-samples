#!/usr/bin/env bash
set -euo pipefail
candidate=${1:?path to dedicated synthetic checkout}
image=${2:?approved tools image pinned to SHA-256}
[[ "$image" =~ ^[a-z0-9./:_-]+@sha256:[0-9a-f]{64}$ ]]
root=$(cd "$(dirname "$0")/.." && pwd)
ref=$root/shared/applications/orders
ns=ds-workshop-lab5
test "$(oc get clusterversion version -o jsonpath='{.metadata.uid}')" = "$(jq -er .cluster "$root/.workshop/resources.json")"
test "$image" = "$(jq -er .image "$root/.workshop/resources.json")"
test -z "$(git -C "$candidate" status --porcelain)"
python3 "$root/lab-08-ai-assisted-development/review.py" "$candidate"
revision=$(git -C "$candidate" rev-parse HEAD)
git -C "$candidate" show HEAD:Order.java | cmp - "$candidate/Order.java"
run=verify-${revision:0:10}-$(date +%s)
oc -n "$ns" create configmap "$run-tests" --from-file="$ref/test.sh" --from-file="$ref/OrderTest.java" --from-file="$ref/Preview.java"
oc -n "$ns" create configmap "$run-change" --from-file="$candidate/Order.java"
jq -n --arg r "$revision" --arg n "$run" --arg img "$image" '{apiVersion:"tekton.dev/v1",kind:"TaskRun",metadata:{name:$n},spec:{taskRef:{name:"settlement-check"},params:[{name:"revision",value:$r},{name:"tools",value:$img}],workspaces:[{name:"candidate",configMap:{name:($n+"-change")}},{name:"reference",configMap:{name:($n+"-tests")}}]}}' |oc -n "$ns" create -f -
oc -n "$ns" wait --for=condition=Succeeded taskrun/"$run" --timeout=240s
oc -n "$ns" logs "$run-pod" -c step-verify
test "$(oc -n "$ns" get taskrun "$run" -o jsonpath='{.status.results[0].value}')" = "$revision"
echo "Verified $revision via $run"
