#!/usr/bin/env bash
source "$(dirname "$0")/../context.sh"
n=${AI_NAMESPACE:-lab08-devspaces}
[[ "$n" =~ ^lab[0-9]{2}-devspaces$ ]]
pod=$(oc -n "$n" get po -l controller.devfile.io/devworkspace_id -o json|jq -er '[.items[]|select(.status.phase=="Running" and .metadata.deletionTimestamp==null)]|select(length==1)|.[0].metadata.name')
case "${1:?proposed or rejected}" in
  proposed)
    mkdir -m700 .workshop/review
    for f in Order.java OrderTest.java Preview.java test.sh;do
        oc -n "$n" exec "$pod" -c tools -- cat /tmp/ds07-guided/order/"$f" >.workshop/review/"$f"
    done
    python3 lab-08-ai-assisted-development/review.py .workshop/review
    ;;
  rejected)
    oc -n "$n" exec "$pod" -c tools -- bash -ec 'cd /projects/a; for f in Order.java OrderTest.java test.sh Preview.java;do cmp "$f" "/tmp/ds07-review2/order/$f";sha256sum "$f" "/tmp/ds07-review2/order/$f";done;git diff --exit-code HEAD;echo Unchanged'
    ;;
  *) exit 2;;
esac
