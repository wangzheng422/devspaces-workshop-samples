#!/usr/bin/env bash
set -euo pipefail
source "$(dirname "$0")/../context.sh"
dest=$(mktemp -d .workshop/os-output-XXXXXX)
export XDG_CONFIG_HOME=$STATE/os/private/client
os(){ "$STATE/os/live/openshell" -g ds07 "$@"; }
run=${SANDBOX_NAME:-ds07-task905}
check(){ os sandbox exec "$run" -- "$@"; }
python3 lab-08-ai-assisted-development/review.py .workshop/review
tar -C shared/applications/orders -cf - Order.java OrderTest.java test.sh Preview.java|check tar xf - -C /sandbox
check bash -ec 'cd /sandbox;id -u;pwd;test ! -e /projects/a;sha256sum Order.java'
check /usr/bin/curl -fsS --max-time 8 http://lab5-mirror.ds-workshop-lab5.svc.cluster.local:8080/healthz
if check /usr/bin/curl -fsS --max-time 6 http://negative-control.ds-workshop-lab5.svc.cluster.local:8080/healthz;then exit 2;fi
if check bash -ec 'cd /sandbox;bash test.sh' > "$dest/before.log" 2>&1;then exit 3;fi
grep -E 'FAIL|2 settlement errors' "$dest/before.log"
grep -q '2 settlement errors' "$dest/before.log"
check sh -ec 'cat >/sandbox/Order.java' <.workshop/review/Order.java
check bash -ec 'cd /sandbox;bash test.sh;sha256sum Order.java'
for f in Order.java OrderTest.java Preview.java test.sh;do check cat /sandbox/"$f" >"$dest/$f";cmp "$dest/$f" ".workshop/review/$f";done
python3 lab-08-ai-assisted-development/review.py "$dest"
pair=$(oc -n openshell get pod "default--$run" -o json|jq -er '.metadata.labels["openshell.ai/boundary-pair"]')
supervisor=$(oc -n openshell get pods -l "openshell.ai/boundary-pair=$pair" -o json|jq -er '[.items[].metadata.name|select(startswith("os-supervisor-"))]|select(length==1)|.[0]')
echo "$supervisor"
oc -n openshell logs "$supervisor"|grep 'OCSF' |grep -E 'ALLOWED GET http://lab5-mirror|DENIED negative-control'|tail -2 |tee "$dest/policy.log"
grep -q 'ALLOWED GET' "$dest/policy.log"
grep -q 'DENIED' "$dest/policy.log"
