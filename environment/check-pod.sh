#!/usr/bin/env bash
set -euo pipefail
source "$(dirname "$0")/../integrations/context.sh"
ns=${1:?project}
[[ "$ns" =~ ^lab[0-9]{2}-devspaces$ ]]
pod=$(oc -n "$ns" get pod -l controller.devfile.io/devworkspace_id -o json|jq -er --arg img "$(jq -er .image .workshop/resources.json)" '[.items[]|select(.metadata.deletionTimestamp==null and .status.phase=="Running" and any(.spec.containers[];.name=="tools" and .image==$img))]|select(length==1)|.[0].metadata.name')
inside(){ oc -n "$ns" exec -i "$pod" -c tools -- "$@"; }
test "$(inside git -C /projects/a rev-parse HEAD </dev/null)" = "$(jq -er .gitA .workshop/resources.json)"
oc -n "$ns" get pod "$pod" -o json|jq -r '.status.containerStatuses[]|select(.name=="tools")|.imageID'
inside sh -ec 'cd /projects/a;printenv LAB5_TOOLCHAIN NPM_CONFIG_USERCONFIG PIP_CONFIG_FILE;cat /.agent/REVISION;sha256sum /.agent/AGENTS.md;copilot --version;java -version;mvn --version;npm --version;pip --version' </dev/null
inside sh -ec 'umask 077;test ! -e /tmp/ds07-probe.xml;cat >/tmp/ds07-probe.xml' <shared/services/probe-pom.xml
inside sh -ec 'umask 077;test ! -e /tmp/ds07-packages.sh;cat >/tmp/ds07-packages.sh' <environment/packages.sh
inside bash /tmp/ds07-packages.sh </dev/null
