#!/usr/bin/env bash
source "$(dirname "$0")/../integrations/context.sh"
case "${1:?choose inspect, urls, roles, snapshot or replay}" in
 inspect)
    oc get dw -A -o json |jq -c '.items[]|[.metadata.namespace,.metadata.name,.metadata.uid,.status.phase,.spec.template.attributes["controller.devfile.io/storage-type"],[.spec.template.components[].container.env[]?|select(.name=="WORKSHOP_STACK").value],[.spec.template.commands[]?.exec.commandLine]]'
    oc get pods -A -l controller.devfile.io/devworkspace_id -o json | jq -c '.items[] | {ns:.metadata.namespace,pod:.metadata.uid,images:[.status.containerStatuses[]?|{name,imageID,ready}],requests:[.spec.containers[]|{name,resources}]}'
    ;;
 urls)
    n=${2:?1 or 10}
    [[ "$n" == 1 || "$n" == 10 ]]
    oc get dw -A -o json|jq -e --argjson n "$n" '[.items[]|select(.status.phase=="Running" and (.metadata.namespace|test("^lab[0-9][0-9]-devspaces$")))|{key:(.metadata.namespace|split("-")[0]),value:.status.message}]|from_entries|select(length==$n)'
    ;;
 roles)
    ns=lab06-devspaces
    test -z "$(oc get ns "$ns" -o jsonpath='{.metadata.labels.workshop-scope}')"
    oc label ns "$ns" workshop-scope=exercise
    trap 'oc label ns "$ns" workshop-scope-' EXIT
    USER_A=lab07 TEAM_B="$ns" API_SERVER="$EXPECTED_API" bash lab-07-team-security/permissions.sh
    ;;
 snapshot)
    oc -n openshift-devspaces get checluster devspaces -o json |jq '{version:.status.cheVersion,phase:.status.chePhase,devEnvironments:.spec.devEnvironments}'
    oc -n openshift-devspaces get cm lab5-client-files lab5-client-env lab5-agent-release -o json |jq -c '.items[]|{kind,apiVersion,metadata:{name:.metadata.name,namespace:.metadata.namespace,labels:.metadata.labels,annotations:(.metadata.annotations|with_entries(select(.key|startswith("controller.devfile.io/"))))},data}'
    ;;
 replay)
    oc get dw -A -o json|jq -r '.items[]|select((.metadata.namespace|test("^lab[0-9][0-9]-devspaces$")) and .status.phase=="Failed" and (.status.message|contains("ImagePullBackOff")) and .spec.started==false)|[.metadata.namespace,.metadata.name,.metadata.uid,.status.devworkspaceId]|@tsv' | while read ns name uid id;do
      test "$(oc -n ds-workshop-lab5 get rolebinding read-$id -o jsonpath='{.subjects[0].name}')" = "$id-sa"
      test "$(oc -n ds-workshop-lab5 auth can-i get imagestreams.image.openshift.io/enterprise-udi --subresource=layers --as="system:serviceaccount:$ns:$id-sa")" = yes
      oc -n "$ns" patch dw "$name" --type=json -p "$(jq -nc --arg u "$uid" '[{op:"test",path:"/metadata/uid",value:$u},{op:"test",path:"/spec/started",value:false},{op:"replace",path:"/spec/started",value:true}]')"
    done
    ;;
 *) exit 2;;
esac
