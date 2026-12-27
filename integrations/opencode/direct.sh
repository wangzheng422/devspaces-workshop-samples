#!/usr/bin/env bash
# Use only in an isolated account with an approved provider and synthetic project.
set -euo pipefail
umask 077
here=$(cd "$(dirname "$0")" && pwd)
test -s Order.java && test -s OrderTest.java || exit 1
test "$(stat -c %a "${WORKSHOP_KEY_FILE:?private raw key file}")" = 600
test -O "$WORKSHOP_KEY_FILE" && test ! -L "$WORKSHOP_KEY_FILE" || exit 1
export OPENCODE_CONFIG="$here/direct.json" OPENCODE_DISABLE_AUTOUPDATE=1 OPENCODE_DISABLE_MODELS_FETCH=1 OPENCODE_DISABLE_DEFAULT_PLUGINS=1
WORKSHOP_PROVIDER_KEY=$(cat "$WORKSHOP_KEY_FILE")
test -n "$WORKSHOP_PROVIDER_KEY"
export WORKSHOP_PROVIDER_KEY
exec "${OPENCODE_BIN:-opencode}" run --format json -m workshop/gpt-6-luna 'Use the read tool on Order.java and OrderTest.java. Explain which rounding rule causes the two failures. Do not edit or run anything.'
