#!/usr/bin/env bash
# Dedicated workshop host. Run once after private bridge verification.
set -euo pipefail
umask 077
source "$(dirname "$0")/../context.sh"
bridge=${BRIDGE:?Set WORKSHOP_HELPER_IP}
apps=$APPS
here="$ROOT/integrations/keycloak"
test ! -e "$STATE/keycloak"
if podman pod exists workshop-id || podman volume exists workshop-id-db;then exit 2;fi
mkdir -m 700 "$STATE/keycloak"
cd "$STATE/keycloak"
python3 "$here/realm.py" seeds "https://oauth-openshift.$apps/oauth2callback/workshop"
openssl req -x509 -nodes -newkey rsa:3072 -keyout issuer.key -out issuer.crt -days 7 \
  -subj '/CN=Workshop private CA' -addext 'basicConstraints=critical,CA:true' 2>issuer.log
openssl req -nodes -newkey rsa:2048 -keyout server.key -out server.csr -subj "/CN=$bridge" 2>request.log
printf 'subjectAltName=IP:%s\nextendedKeyUsage=serverAuth\nbasicConstraints=CA:false\n' "$bridge" > ext
openssl x509 -req -in server.csr -CA issuer.crt -CAkey issuer.key -CAcreateserial -days 5 -extfile ext -out server.crt
openssl verify -CAfile issuer.crt -verify_ip "$bridge" server.crt
openssl rand -hex 32 | tr -d '\n' > pg-auth
podman secret create workshop-db pg-auth
podman secret create workshop-key server.key
podman secret create workshop-tls server.crt
podman secret create workshop-realm seeds/workshop-realm.json
podman pod create --label "v9owner=$cluster_uid" --name workshop-id -p "$bridge:9443:8443"
podman run -d --name workshop-id-db --pod workshop-id \
 --secret workshop-db -e POSTGRES_PASSWORD_FILE=/run/secrets/workshop-db \
 -e POSTGRES_DB=keycloak -e POSTGRES_USER=keycloak \
 -v workshop-id-db:/var/lib/postgresql/data:Z \
 docker.io/library/postgres@sha256:8c56a5f8982cf54400049fdfa1887ac6c3894f9a3c2e1c96646a69a7b9751084
for i in {1..60}; do
  if podman exec workshop-id-db pg_isready -U keycloak -d keycloak >/dev/null; then break; fi
  sleep 1
done
podman exec workshop-id-db pg_isready -U keycloak -d keycloak
podman run -d --name workshop-id-server --pod workshop-id \
 --secret workshop-db,type=env,target=KC_DB_PASSWORD \
 --secret workshop-key,uid=1000,mode=0400 --secret workshop-tls,uid=1000,mode=0400 \
 --secret workshop-realm,uid=1000,mode=0400,target=/opt/keycloak/data/import/workshop-realm.json \
 -e KC_DB=postgres -e KC_DB_URL=jdbc:postgresql://127.0.0.1:5432/keycloak -e KC_DB_USERNAME=keycloak \
 -e KC_HOSTNAME="https://$bridge:9443" -e KC_HTTPS_CERTIFICATE_FILE=/run/secrets/workshop-tls \
 -e KC_HTTPS_CERTIFICATE_KEY_FILE=/run/secrets/workshop-key \
 quay.io/keycloak/keycloak@sha256:d6fa62cdbf02f731d58ecc23d26dc90d3696a7bd839d6452189ad19b454bb165 \
 start --import-realm
for i in {1..60}; do
 if curl --cacert issuer.crt -fs --max-time 4 "https://$bridge:9443/realms/workshop/.well-known/openid-configuration" \
  | jq -e --arg url "https://$bridge:9443/realms/workshop" '.issuer==$url and (.authorization_endpoint|startswith($url))'; then exit 0; fi
 sleep 3
done
exit 1
