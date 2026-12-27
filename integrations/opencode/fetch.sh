#!/usr/bin/env bash
set -euo pipefail
umask 077
cd "$(dirname "$0")/../.."
mkdir -p .workshop/bin
cd .workshop/bin
if [ ! -f code.tgz ];then
    curl -fsSL --retry 2 --max-time 180 https://registry.npmjs.org/@opencode/cli-linux-x64/-/cli-linux-x64-2.6.7.tgz -o code.tgz.part
    mv code.tgz.part code.tgz
fi
echo 'fdde270813c51927d3b1344f91465c253b92141c476639b72048be7a4448a1ab  code.tgz'|sha256sum -c -
tar xOf code.tgz package/bin/opencode >opencode
chmod 700 opencode
mkdir -p probe-home
HOME="$PWD/probe-home" OPENCODE_DISABLE_AUTOUPDATE=1 OPENCODE_DISABLE_MODELS_FETCH=1 ./opencode --version
