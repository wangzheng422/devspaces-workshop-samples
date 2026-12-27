#!/usr/bin/env bash
set -euo pipefail
source "$(dirname "$0")/../context.sh"
test -z "$(oc get ns -l ds07-team -o name)"
test -z "$(oc get adminnetworkpolicy -o name)"
d=lab-07-team-security
oc create -f "$d/closed-api.yaml"
oc -n ds-workshop-lab5 rollout status deployment/negative-control --timeout=120s
ns=lab07-devspaces
pod=$(oc -n "$ns" get pods -l controller.devfile.io/devworkspace_id -o json | jq -er '.items|select(length==1)|.[0].metadata.name')
oc -n "$ns" exec -i "$pod" -c tools -- sh -ec 'umask 077;cat >/tmp/issuer.crt' <"$STATE/keycloak/issuer.crt"
inside(){ oc -n "$ns" exec "$pod" -c tools -- "$@"; }
inside curl -fsS --max-time 6 http://negative-control.ds-workshop-lab5.svc:8080/healthz
sed "s@ORDER_API_CIDR@${BRIDGE:?}/32@g" "$d/team.yaml.in" > .workshop/team.yaml
oc create -f .workshop/team.yaml
oc label ns "$ns" ds07-team=a
trap 'oc label ns "$ns" ds07-team-' EXIT
for team in a b a;do
    oc label ns "$ns" ds07-team="$team" --overwrite
    sleep 4
    oc -n "$ns" get pod "$pod" -o jsonpath='{.metadata.uid}{"\n"}'
    inside curl -fsS --max-time 6 http://lab5-mirror.ds-workshop-lab5.svc:8080/healthz
    if result=$(inside curl -fsS --max-time 6 --cacert /tmp/issuer.crt https://$BRIDGE:9444/order/DS-07);then
        test "$team" = a && test "$result" = "DS-07 130.01" || exit 2
        echo "Allowed $result"
    else
        rc=$?
        test "$team" = b && test "$rc" = 28 || exit 3
        echo 'B blocked, curl 28'
    fi
    if inside curl -fsS --max-time 5 http://negative-control.ds-workshop-lab5.svc:8080/healthz;then exit 4;else test "$?" = 28;fi
done
