#!/usr/bin/env bash
set -euo pipefail

fixture_dir=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
build_dir=$(mktemp -d /tmp/ds331-workshop-fixture.XXXXXXXX)
repo=$build_dir/work
site=$build_dir/site

# Prevent host Git configuration from adding identity, hooks, or signing.
export GIT_CONFIG_NOSYSTEM=1 GIT_CONFIG_GLOBAL=/dev/null
unset GIT_DIR GIT_WORK_TREE GIT_INDEX_FILE GIT_OBJECT_DIRECTORY GIT_ALTERNATE_OBJECT_DIRECTORIES
unset GIT_CONFIG_COUNT GIT_CONFIG_PARAMETERS
git init -q --template= --initial-branch=main "$repo"
mkdir -p "$repo/scripts" "$repo/devfiles" "$site/devfiles"
cp "$fixture_dir/README.sample.md" "$repo/README.md"
if [[ ${REPLAY_FACTORY_BASELINE:-false} == true ]]; then
  cp "$fixture_dir/base.yaml" "$repo/devfile.yaml"
else
  cp "$fixture_dir/../lab2/devfile.yaml" "$repo/devfile.yaml"
fi
cp "$fixture_dir/../lab2/poststart.sh" "$repo/scripts/poststart.sh"
cp "$fixture_dir/base.yaml" "$repo/devfiles/base.yaml"
cp "$fixture_dir/devfiles/python-ai.yaml" "$repo/devfiles/python-ai.yaml"
git -C "$repo" add README.md devfile.yaml scripts/poststart.sh devfiles/base.yaml devfiles/python-ai.yaml
git -C "$repo" -c user.name='Workshop Fixture' -c user.email='workshop@example.invalid' \
  commit -q --no-gpg-sign -m 'Add synthetic workshop sample'

git clone -q --bare --no-hardlinks --template= "$repo" "$site/sample.git"
git -C "$site/sample.git" update-server-info
cp "$fixture_dir/base.yaml" "$site/devfile.yaml"
cp "$fixture_dir/base.yaml" "$site/devfiles/base.yaml"
cp "$fixture_dir/devfiles/python-ai.yaml" "$site/devfiles/python-ai.yaml"
cp "$fixture_dir/../lab2/devfile.yaml" "$site/devfiles/hook-demo.yaml"
python3 -c 'import sys,yaml; print(yaml.safe_load(sys.stdin)["data"]["ops-cockpit-devfile.yaml"],end="")' \
  < "$fixture_dir/../lab3/ops-cockpit-editor.yaml" > "$site/devfiles/editor.yaml"
# Dumb HTTP requires only these Git paths; do not serve configuration.
tar -C "$site" -czf "$build_dir/fixture.tgz" \
  devfile.yaml devfiles/base.yaml devfiles/python-ai.yaml devfiles/hook-demo.yaml devfiles/editor.yaml \
  sample.git/HEAD sample.git/info/refs sample.git/objects sample.git/refs
printf '%s\n' "$build_dir/fixture.tgz"
