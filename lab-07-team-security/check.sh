#!/usr/bin/env bash
set -eu
: "${ORDER_HOST:?approved synthetic HTTPS service host}"
[[ "$ORDER_HOST" =~ ^[a-zA-Z0-9.-]+$ ]]
curl -fsS --max-time 6 http://lab5-mirror.ds-workshop-lab5.svc.cluster.local:8080/healthz
curl -fsS --max-time 6 --cacert "${ORDER_CA:?public CA file}" "https://$ORDER_HOST:9444/order/DS-07"
