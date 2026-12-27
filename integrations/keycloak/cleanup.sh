#!/usr/bin/env bash
source "$(dirname "$0")/../context.sh"
test "${CONFIRM_CLUSTER_UID:-}" = "$cluster_uid"
test "$(podman pod inspect workshop-id --format '{{index .Labels "v9owner"}}')" = "$cluster_uid"
test "$(oc auth can-i patch oauth.config.openshift.io/cluster)" = yes
d="$STATE/keycloak"
oc get oauth cluster -o json | jq -e --slurpfile p "$d/append.json" '
  . as $o | .spec.identityProviders as $providers |
  ([$providers | to_entries[] | select(.value.name=="workshop") | .key]) as $idx |
  select(($idx|length)==1 and any($providers[];.type=="HTPasswd")) |
  ("/spec/identityProviders/"+($idx[0]|tostring)) as $path |
  select($providers[$idx[0]].openID.issuer==$p[0][1].value.openID.issuer and $providers[$idx[0]].openID.clientSecret.name=="ds07-oidc") |
  [{op:"test",path:"/metadata/resourceVersion",value:$o.metadata.resourceVersion},{op:"remove",path:$path}]' >"$d/remove.json"
oc patch oauth cluster --type=json --patch-file "$d/remove.json" -o name
oc -n openshift-config delete secret ds07-oidc
oc -n openshift-config delete configmap ds07-identity-ca
podman pod stop workshop-id
podman pod rm workshop-id
podman secret rm workshop-db workshop-key workshop-tls workshop-realm
echo 'Recheck the fallback login. Database volume and private input directory retained.'
