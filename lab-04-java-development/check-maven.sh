#!/usr/bin/env bash
set -euo pipefail
source "$(dirname "$0")/../integrations/context.sh"
ns=lab06-devspaces
pod=$(oc -n "$ns" get pod -l controller.devfile.io/devworkspace_id -o json|jq -er '.items|select(length==1)|.[0].metadata.name')
inside(){ oc -n "$ns" exec -i "$pod" -c tools -- "$@"; }
tar -C lab-04-java-development/maven -czf - src pom.xml |inside bash -ec 'mkdir /tmp/orders-maven;tar -xzf - -C /tmp/orders-maven'
inside bash -ec 'cd /tmp/orders-maven;mvn -v;cp src/main/java/Order.java /tmp/order-start.java
if mvn -B -ntp -Dmaven.repo.local=/tmp/order-cache test >/tmp/initial.log;then exit 2;fi
grep -E "Tests run|BUILD |ERROR" /tmp/initial.log |head -12
grep -q "Failures: 2" /tmp/initial.log
sed -i "s/RoundingMode.DOWN/RoundingMode.HALF_UP/" src/main/java/Order.java
mvn -B -ntp -Dmaven.repo.local=/tmp/order-cache test >/tmp/final.log
grep -E "Tests run|BUILD " /tmp/final.log' </dev/null
