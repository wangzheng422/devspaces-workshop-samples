# Dev Spaces Workshop samples

Small synthetic projects for OpenShift Dev Spaces. Start with the root Devfile.
Use `devfiles/python.yaml` and `devfiles/nodejs.yaml` to compare the toolchains.
The `full-ide` and `shared-contracts` branches contain the two independent
checkouts for the custom IDE exercise. The `ci-fail` branch intentionally fails
the check in `ci/check.py`; main contains the repair.

The Raw editor in `ops/editor.yaml` serves an original static training page.
The examples require your own Dev Spaces instance and do not use project
credentials or private network addresses.
