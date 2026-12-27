#!/usr/bin/env bash
set -euo pipefail
umask 077
source "$(dirname "$0")/../context.sh"
cd "$STATE/keycloak"
test -n "$BRIDGE"
openssl req -nodes -newkey rsa:2048 -keyout order.key -out order.csr -subj "/CN=$BRIDGE" 2>order-request.log
openssl x509 -req -in order.csr -CA issuer.crt -CAkey issuer.key -CAcreateserial -days 5 -extfile ext -out order.crt
openssl verify -CAfile issuer.crt -verify_ip $BRIDGE order.crt
install -d -m 0700 -o 1001 order-pki
install -m 0400 -o 1001 order.key order-pki/server.key
install -m 0400 -o 1001 order.crt order-pki/server.crt
chmod 0644 "$ROOT/integrations/orders/office-db.py"
podman run -d --name ds07-query --label "v9owner=$cluster_uid" --user 1001 --cap-drop all --security-opt no-new-privileges \
  -p $BRIDGE:9444:9444 --read-only --tmpfs /work:rw,nosuid,nodev,noexec,mode=1777 \
  -e RUNTIME_DIRECTORY=/work -e CREDENTIALS_DIRECTORY=/opt/order-pki \
  -v "$STATE/keycloak/order-pki":/opt/order-pki:ro,Z \
  -v "$ROOT/integrations/orders/office-db.py":/opt/office-db.py:ro,Z \
  registry.access.redhat.com/ubi9/python-312@sha256:808aa8b97c56ff055beafc58f3bb37557ec422f97dcb78740434c04586d829a7 \
  python3 -B /opt/office-db.py 0.0.0.0
curl -fsS --retry 4 --retry-connrefused --cacert issuer.crt https://$BRIDGE:9444/order/DS-07
