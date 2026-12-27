#!/usr/bin/env bash
set -euo pipefail
probe=$(mktemp -d)
base=/opt/workshop-baseline
test "$NPM_CONFIG_USERCONFIG" = "$base/.npmrc"
test "$PIP_CONFIG_FILE" = "$base/pip.conf"
mvn -q -B --settings "$base/settings.xml" -Dmaven.repo.local="$probe/maven" -f /tmp/ds07-probe.xml validate
test -s "$probe/maven/com/example/lab5/workspace-baseline/1.0.0/workspace-baseline-1.0.0.jar"
echo 'Maven  OK  workspace-baseline-1.0.0.jar'
npm --no-update-notifier --cache "$probe/cache" pack --ignore-scripts --silent --pack-destination "$probe" lab5-workspace-baseline@1.0.0
test -s "$probe/lab5-workspace-baseline-1.0.0.tgz"
echo 'npm    OK  lab5-workspace-baseline-1.0.0.tgz'
env -u PIP_INDEX_URL -u PIP_EXTRA_INDEX_URL -u PIP_TRUSTED_HOST pip --disable-pip-version-check --no-cache-dir download -q --no-deps --dest "$probe" lab5-workspace-baseline==1.0.0
test -s "$probe/lab5_workspace_baseline-1.0.0-py3-none-any.whl"
echo 'pip    OK  lab5_workspace_baseline-1.0.0-py3-none-any.whl'
