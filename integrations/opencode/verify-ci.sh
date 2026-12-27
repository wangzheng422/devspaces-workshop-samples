#!/usr/bin/env bash
set -euo pipefail
source "$(dirname "$0")/../context.sh"
ns=${AI_NAMESPACE:-lab08-devspaces}
pod=$(oc -n "$ns" get pod -l controller.devfile.io/devworkspace_id -o json|jq -er '[.items[]|select(.metadata.deletionTimestamp==null and .status.phase=="Running")]|select(length==1)|.[0].metadata.name')
repo=$(mktemp -d .workshop/ci-XXXXXXXX)
inside(){ oc -n "$ns" exec "$pod" -c tools -- git -C /projects/a "$@"; }
revision=$(inside rev-parse HEAD)
test "$(inside rev-parse HEAD^)" = "$(jq -er .gitA .workshop/resources.json)"
test -z "$(inside status --porcelain)"
inside bundle create - HEAD > "$repo/accepted.bundle"
git -c core.hooksPath=/dev/null clone -q "$repo/accepted.bundle" "$repo/source"
test "$(git -C "$repo/source" rev-parse HEAD)" = "$revision"
test "$(git -C "$repo/source" diff --name-only HEAD^ HEAD)" = Order.java
cmp .workshop/review/Order.java "$repo/source/Order.java"
echo "Controller received $revision"
python3 lab-08-ai-assisted-development/review.py "$repo/source"
cp -r shared/applications/orders "$repo/rejected"
cp "$repo/source/Order.java" "$repo/rejected/"
echo '// Unexpected change' >> "$repo/rejected/OrderTest.java"
if python3 lab-08-ai-assisted-development/review.py "$repo/rejected";then exit 1;fi
bash lab-08-ai-assisted-development/ci-run.sh "$repo/source" "$(jq -er .image .workshop/resources.json)"
