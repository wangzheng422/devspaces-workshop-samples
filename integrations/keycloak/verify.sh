#!/usr/bin/env bash
source "$(dirname "$0")/../context.sh"
url="https://${BRIDGE:?}:9443/realms/workshop"
curl --max-time 10 -fsS --cacert "$STATE/keycloak/issuer.crt" "$url/.well-known/openid-configuration" |jq -e --arg u "$url" '.issuer==$u'
oc get oauth cluster -o json|jq -e --arg u "$url" 'any(.spec.identityProviders[];.name=="workshop" and .openID.issuer==$u and .openID.clientID=="ocp-workshop") and any(.spec.identityProviders[];.type=="HTPasswd")'
oc wait co/authentication --for=condition=Available=True --timeout=420s
oc wait co/openshift-apiserver --for=condition=Available=True --timeout=420s
echo 'Validate lab01 MFA and separate administrator sign-in using two clean browser sessions.'
