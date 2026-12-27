#!/usr/bin/env bash
set -euo pipefail
case "${1:-}" in
 write) ( set -C; printf '%s\n' "Refund exercise: $(git rev-parse HEAD)" > .workshop-marker ) ;;
 check) test -f .workshop-marker ;;
 *) exit 2 ;;
esac
sha256sum .workshop-marker
