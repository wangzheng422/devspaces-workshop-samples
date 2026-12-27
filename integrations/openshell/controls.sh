#!/usr/bin/env bash
source "$(dirname "$0")/../context.sh"
cd "$STATE/os"
case "$1" in
  sandbox-install)
    test -z "$(oc get ns openshell agent-sandbox-system --ignore-not-found -o name)"
    test -z "$(oc get crd sandboxes.agents.x-k8s.io --ignore-not-found -o name)"
    oc create -f live/sandbox.yaml
    oc create ns openshell
    oc get ns openshell -o jsonpath="{.metadata.uid}" >private/namespace.uid
    bash "$ROOT/integrations/openshell/os-db.sh"
    live/helm install openshell ./live/openshell-0.1.14.tgz -n openshell -f live/scc.yaml -f platform/openshell.yaml --set server.externalDbSecret=oslab-db --set workload.kind=deployment --wait --timeout 360s
    oc -n openshell get pods
    oc -n ds-workshop-lab5 create rolebinding workshop-sandbox-reader --role=ds07-read-udi --serviceaccount=openshell:openshell-sandbox
    live/openshell --version
    ;;
  sandbox-attach)
    export XDG_CONFIG_HOME=$STATE/os/private/client
    d="$XDG_CONFIG_HOME/openshell/gateways/ds07/mtls"
    mkdir -p -m 700 "$d"
    oc -n openshell extract secret/openshell-client-tls --keys=tls.crt,tls.key,ca.crt --to="$d" >private/mtls-init.log 2>&1
    chmod 600 "$d"/*
    nohup timeout 28800 oc -n openshell port-forward --address 127.0.0.1 svc/openshell 18080:8080 </dev/null >private/port.log 2>&1 &
    pf=$!
    sleep 3
    kill -0 "$pf"
    grep -q 'Forwarding from 127.0.0.1:18080' private/port.log
    live/openshell gateway add https://127.0.0.1:18080 --local --name ds07 >private/attach.log 2>&1
    live/openshell -g ds07 sandbox list
    service=$(oc -n ds-workshop-lab5 get svc lab5-mirror -o jsonpath='{.spec.clusterIP}')
    sed "s/@SERVICE_IP@/$service/g" platform/sandbox-policy.yaml.in >ds07-policy.yaml
    live/openshell policy lint ds07-policy.yaml
    ;;
  *) exit 2;;
esac
