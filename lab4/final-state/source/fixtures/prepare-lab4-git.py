import base64
from html import escape
import json
import os
from pathlib import Path
import subprocess
import sys
import tarfile
import tempfile
from urllib.parse import urlencode, urlparse

output = Path(sys.argv[1]).resolve()
devspaces = sys.argv[2].rstrip("/")
origin = sys.argv[3].rstrip("/")
for value in (devspaces, origin):
    assert urlparse(value).scheme in {"http", "https"} and not urlparse(value).username
output.mkdir(parents=True, exist_ok=True)

with tempfile.TemporaryDirectory(prefix="workshop-git-") as temp:
    temp = Path(temp)
    source = temp / "worktree"
    source.mkdir()
    env = {**os.environ, "GIT_AUTHOR_DATE": "2026-11-26T00:00:00Z", "GIT_COMMITTER_DATE": "2026-11-26T00:00:00Z"}

    def git(*args):
        return subprocess.check_output(
            ["git", "-c", "user.name=Workshop", "-c", "user.email=workshop@example.invalid", *args],
            cwd=source, env=env, text=True,
        ).strip()

    git("init", "-q", "--initial-branch=main")
    (source / "README.md").write_text("# Dev Spaces Workshop\n\nThis repository contains three synthetic, private practice revisions.\n")
    (source / "marker.txt").write_text("README_BASELINE\n")
    (source / "check.py").write_text('print("Workshop check passed")\n')
    git("add", "README.md", "marker.txt", "check.py")
    git("commit", "-qm", "Create workshop baseline")
    git("switch", "-qc", "review-lab4")
    (source / "marker.txt").write_text("PR_REVIEW_BRANCH\n")
    git("commit", "-qam", "Add review branch marker")
    review_sha = git("rev-parse", "HEAD")
    git("switch", "-qc", "ci-lab4", "main")
    (source / "marker.txt").write_text("CI_FAILURE_REVISION\n")
    (source / "check.py").write_text('raise SystemExit("Workshop CI check failed: expected value 4, got 5")\n')
    git("commit", "-qam", "Reproduce CI failure")
    failed_sha = git("rev-parse", "HEAD")
    (source / "check.py").write_text('print("Workshop check passed")\n')
    git("commit", "-qam", "Fix workshop CI check")

    def factory(revision, storage_type):
        params = {"remotes": "{{origin," + origin + "/workshop.git}}", "revision": revision,
                  "storageType": storage_type, "policies.create": "perclick"}
        if storage_type == "ephemeral":
            params["new"] = ""
        return devspaces + "/dashboard/#/load-factory?" + urlencode(params)

    cases = [
        ("README", "main", "per-workspace"),
        ("Review branch", "review-lab4", "ephemeral"),
        ("Failed CI revision", failed_sha, "ephemeral"),
    ]
    urls = {label: factory(revision, storage) for label, revision, storage in cases}
    git("switch", "-q", "main")
    with (source / "README.md").open("a") as readme:
        for label, _, _ in cases:
            readme.write(f"\n- [{label}]({urls[label]})\n")
    git("commit", "-qam", "Add private Factory links")
    main_sha = git("rev-parse", "HEAD")
    root = temp / "http"
    root.mkdir()
    bare = root / "workshop.git"
    git("clone", "-q", "--bare", str(source), str(bare))
    git("--git-dir", str(bare), "update-server-info")
    links = "\n".join(f'<li><a href="{escape(urls[label], quote=True)}">{label}</a> <code>{escape(revision)}</code></li>'
                      for label, revision, _ in cases)
    (root / "index.html").write_text(
        '<!doctype html><html><meta charset="utf-8"><title>Workshop Git and CI</title>'
        '<style>body{font:20px/1.5 system-ui;max-width:900px;margin:48px}a{color:#064fa0}</style>'
        '<h1>Workshop Git and CI</h1><p>Private synthetic repository. Open each revision in its own Dev Spaces workspace.</p>'
        f'<ul>{links}</ul></html>'
    )
    archive = output / "fixture.tgz"
    with tarfile.open(archive, "w:gz") as tar:
        tar.add(root, arcname=".")
    (output / "fixture-configmap.json").write_text(json.dumps({
        "apiVersion": "v1", "kind": "ConfigMap", "metadata": {"name": "workshop-git-fixture"},
        "binaryData": {"fixture.tgz": base64.b64encode(archive.read_bytes()).decode()},
    }))
    (output / "revisions.json").write_text(json.dumps({
        "main": main_sha, "review": review_sha, "failed": failed_sha,
        "urls": urls,
    }, indent=2) + "\n")
    print(f"Git fixture: {archive.stat().st_size} bytes")
    print(f"main={main_sha}\nreview={review_sha}\nfailed={failed_sha}")
