#!/usr/bin/env bash
source "$(dirname "$0")/../context.sh"
cd "$STATE/os"
python3 - <<'PY'
from pathlib import Path
import secrets
p=Path('private')
s=secrets.token_urlsafe(32)
(p/'dbpass').write_text(s)
(p/'uri').write_text('postgresql://oslab:'+s+'@ds07-metadata.openshell.svc:5432/sandboxdb')
PY
oc -n openshell create secret generic oslab-db --from-file=private/dbpass --from-file=private/uri
oc create -f platform/os-db.yaml
oc -n openshell rollout status deployment/ds07-metadata --timeout=180s
