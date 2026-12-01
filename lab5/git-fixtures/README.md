# Lab 5 synthetic Git and Raw Devfile fixtures

The source service hosts three single-commit Git repositories. It also serves the
enterprise Raw Devfile after the tools image is available. Everything it serves
is synthetic.

| Entry | Content | Check |
| --- | --- | --- |
| `/a.git` | README and marker, with no Devfile | Standard Git import for the original startup and the change to the cluster default |
| `/b.git` | Project Devfile with its own tools image | The team image, `LAB5_TOOLCHAIN=team-owned`, and the workspace-level configuration mounts |
| `/instructions.git` | `AGENTS.md` for the lab | The mounted bytes and revision match the file at the recorded Git commit |
| `/enterprise.devfile.yaml` | Raw Devfile with an enterprise tools image and a project pinned to A | Run `verify-template` in the editor and check for `LAB5_TEMPLATE_VERIFIED` |

## Render and serve

Set `lab5_git_base` to the HTTPS origin of the edge Route. Use the host agreed
for the `lab5-sources` Route in `ds-workshop-lab5`. If this Route already exists,
look up the exact host with:

```sh
oc -n ds-workshop-lab5 get route lab5-sources -o jsonpath='{.spec.host}{"\n"}'
```

For the original startup and Git import tests, render A and B first.

```sh
python3 render.py --git-base "$lab5_git_base" --output "$lab5_baseline_output"
oc apply -f "$lab5_baseline_output/sources.yaml"
oc -n ds-workshop-lab5 rollout status deployment/lab5-sources
```

Use separate output directories under the lab's local work directory.
Set `lab5_tools_image` to the pull reference with the SHA-256 reported by
the image registry. Render again to publish C and leave the Git commits fixed.

```sh
python3 render.py --git-base "$lab5_git_base" --image "$lab5_tools_image" --output "$lab5_final_output"
oc apply -f "$lab5_final_output/sources.yaml"
oc -n ds-workshop-lab5 rollout status deployment/lab5-sources
```

The renderer writes a source manifest and a release manifest. The source
manifest expects the lab namespace to exist. For a separate in-cluster Git
origin in the Raw Devfile, pass the service origin
`http://lab5-sources.ds-workshop-lab5.svc:8080` to `--git-base` and the edge Route
DNS name to `--route-host`. The browser can still use the edge Route URLs.

The release manifest contains the read-only source data for the shared
instructions mount. The workshop's workspace configuration uses the bytes from
`AGENTS.md` and the commit in `REVISION` at `/.agent`, an absolute path inside the
tools container. `pins.json` records the source Git URLs and exact commits used
for the release. The C task checks A's project marker and commit, runs
`copilot --version` and writes a result marker to the cloned project.
