#!/usr/bin/env bash
set -eu
test -s Order.java
git rev-parse HEAD
java -version
command -v copilot || echo 'No Copilot CLI in this baseline'
