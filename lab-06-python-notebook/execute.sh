#!/usr/bin/env bash
source "$(dirname "$0")/../integrations/context.sh"
n=${1:-lab06-devspaces}
[[ "$n" =~ ^lab[0-9]{2}-devspaces$ ]]
pod=$(oc -n "$n" get po -l controller.devfile.io/devworkspace_id -o json |jq -er '.items|select(length==1)|.[0].metadata.name')
inside(){ oc -n "$n" exec -i "$pod" -c tools -- "$@"; }
inside bash -ec 'umask 077;test -d /projects/b;python3.11 -m venv /tmp/nb-env;PIP_CONFIG_FILE=/dev/null /tmp/nb-env/bin/python -m pip install --disable-pip-version-check -q --only-binary=:all: --index-url "$1" nbclient==0.11.0 ipykernel==7.4.0' bash "${WORKSHOP_PYPI:-https://pypi.org/simple}" </dev/null
for file in orders.ipynb orders.csv reconcile.py;do
 inside sh -ec 'test ! -e "/projects/b/$1";cat >"/projects/b/$1"' sh "$file" <"lab-06-python-notebook/$file"
done
inside bash -ec 'source /tmp/nb-env/bin/activate;cd /projects/b;python -B -' <<'PY'
import nbformat as nb, json
from nbclient import NotebookClient
from traitlets.config import Config
import tempfile
private = tempfile.TemporaryDirectory(dir="/tmp")
config = Config({"KernelManager": {"transport": "ipc", "ip": private.name + "/kernel"}})
doc=nb.read('orders.ipynb',as_version=4)
NotebookClient(doc,config=config,kernel_name='python3',timeout=60).execute()
text=''.join(doc.cells[1].outputs[0].text)
assert json.loads(text)=={'DS-07':'130.01','DS-07-R':'-130.01'}
print(text)
nb.write(doc,'orders-executed.ipynb')
PY
