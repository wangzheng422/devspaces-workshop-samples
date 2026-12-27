#!/usr/bin/env bash
set -euo pipefail
umask 077
source "$(dirname "$0")/../context.sh"
test "$(oc get clusterversion version -o jsonpath='{.metadata.uid}')" = "$(jq -er .cluster .workshop/resources.json)"
ns=${AI_NAMESPACE:-lab08-devspaces}
[[ "$ns" =~ ^lab[0-9]{2}-devspaces$ ]]
pod=$(oc -n "$ns" get pods -l controller.devfile.io/devworkspace_id -o json | jq -er --arg img "$(jq -er .image .workshop/resources.json)" '[.items[]|select(.metadata.deletionTimestamp==null and any(.spec.containers[]; .name=="tools" and .image==$img))]|select(length==1)|.[0].metadata.name')
inside(){ oc -n "$ns" exec -i "$pod" -c tools -- "$@"; }
test "$(inside git -C /projects/a rev-parse HEAD </dev/null)" = "$(jq -er .gitA .workshop/resources.json)"
case "$1" in
  client)
    inside bash -ec 'umask 077;cd /projects/a;test -z "$(git status --porcelain)";mkdir /tmp/ds07-bin;cat >/tmp/ds07-bin/opencode;test "$(sha256sum /tmp/ds07-bin/opencode | cut -d" " -f1)" = e92f7128630d206bd32ae5a8e9adfed106b1c97082ffdc591e742ae6a396d34f;chmod 700 /tmp/ds07-bin/opencode;sha256sum /tmp/ds07-bin/opencode;/tmp/ds07-bin/opencode --version'
    test -n "$pod"
    for f in workspace_client.py pod_http.py approval.py;do
      inside sh -ec 'umask 077;test ! -e "$1";cat >"$1"' sh "/tmp/$f" <"$ROOT/integrations/opencode/$f"
    done
    ;;
  relay) exec oc -n "$ns" exec -i "$pod" -c tools -- python3 -u /tmp/pod_http.py ;;
  *) exit 2 ;;
esac
