#!/usr/bin/env bash
source "$(dirname "$0")/../context.sh"
test -s "$STATE/keycloak/issuer.crt"
oc get oauth cluster -o json > "$STATE/keycloak"/initial-oauth.json
jq -e 'any(.spec.identityProviders[];.type=="HTPasswd") and all(.spec.identityProviders[];.name!="workshop")' "$STATE/keycloak"/initial-oauth.json
oc -n openshift-config create secret generic ds07-oidc --from-file=clientSecret="$STATE/keycloak"/seeds/clientSecret
oc -n openshift-config create configmap ds07-identity-ca --from-file=ca.crt="$STATE/keycloak"/issuer.crt
jq --arg issuer "https://${BRIDGE:?}:9443/realms/workshop" '[{op:"test",path:"/metadata/resourceVersion",value:.metadata.resourceVersion},
 {op:"add",path:"/spec/identityProviders/-",value:{type:"OpenID",name:"workshop",mappingMethod:"claim",
 openID:{clientID:"ocp-workshop",clientSecret:{name:"ds07-oidc"},ca:{name:"ds07-identity-ca"},
 issuer:$issuer,extraScopes:["email","profile"],
 claims:{preferredUsername:["preferred_username"],name:["name"],email:["email"]}}}}]' \
 "$STATE/keycloak"/initial-oauth.json > "$STATE/keycloak"/append.json
oc patch oauth cluster --type=json --patch-file "$STATE/keycloak"/append.json --dry-run=server -o name
oc patch oauth cluster --type=json --patch-file "$STATE/keycloak"/append.json -o name
oc get oauth cluster -o json |jq -c '[.spec.identityProviders[]|{name,type}]'
