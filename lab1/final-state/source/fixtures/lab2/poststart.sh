#!/usr/bin/env bash
set -euo pipefail

mkdir -p .workshop/lab2
printf 'LAB2_POSTSTART_OK: project=%s\n' "$PWD" | tee .workshop/lab2/poststart.txt
