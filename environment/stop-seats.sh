#!/usr/bin/env bash
source "$(dirname "$0")/../integrations/context.sh"
for who in "$@";do
    [[ $who =~ ^lab(0[1-9]|1[0-9]|2[0-4])$ ]]
    ns=$who-devspaces
    oc -n "$ns" get dw -o json | jq -r '.items[]|select(.spec.started==true)|[.metadata.name,.metadata.uid]|@tsv' |
    while read -r name uid;do
        oc -n "$ns" patch dw "$name" --type=json -p "$(jq -nc --arg uid "$uid" '[{op:"test",path:"/metadata/uid",value:$uid},{op:"replace",path:"/spec/started",value:false}]')"
    done
done
