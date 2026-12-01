"""Render the static Git and Devfile fixtures for Lab 5."""

import argparse
import base64
import gzip
import hashlib
import io
import json
import os
import re
import shutil
import subprocess
import tarfile
import tempfile
from pathlib import Path
from urllib.parse import urlsplit


SOURCE = Path(__file__).resolve().parent
NAMESPACE = "ds-workshop-lab5"
GIT_ENV = {
    **os.environ,
    "GIT_CONFIG_GLOBAL": os.devnull,
    "GIT_CONFIG_SYSTEM": os.devnull,
    "GIT_AUTHOR_NAME": "Dev Spaces Workshop",
    "GIT_AUTHOR_EMAIL": "workshop@example.invalid",
    "GIT_COMMITTER_NAME": "Dev Spaces Workshop",
    "GIT_COMMITTER_EMAIL": "workshop@example.invalid",
    "GIT_AUTHOR_DATE": "2026-11-30T00:00:00Z",
    "GIT_COMMITTER_DATE": "2026-11-30T00:00:00Z",
}


def git(directory, *args):
    return subprocess.check_output(
        ["git", "-c", "core.autocrlf=false", "-C", directory, *args],
        env=GIT_ENV,
        text=True,
    )


def publish_repo(work, site, name, files):
    source = work / name
    source.mkdir()
    git(source, "init", "--quiet", "--initial-branch=main", "--object-format=sha1", "--template=")
    for filename, content in files.items():
        (source / filename).write_text(content, encoding="utf-8")

    git(source, "add", "--", *files)
    git(source, "commit", "--quiet", "-m", f"Create Lab 5 {name} fixture")
    revision = git(source, "rev-parse", "HEAD").strip()
    git(source, "update-server-info")

    # A dumb HTTP clone only needs the refs and object store.
    git_dir = source / ".git"
    target = site / f"{name}.git"
    for relative in ("HEAD", "info", "objects", "refs"):
        entry = git_dir / relative
        destination = target / relative
        if entry.is_dir():
            shutil.copytree(entry, destination)
        else:
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(entry, destination)
    return revision


def archive_site(site):
    buffer = io.BytesIO()
    with tarfile.open(fileobj=buffer, mode="w") as archive:
        for path in sorted(site.rglob("*")):
            if path.is_file():
                content = path.read_bytes()
                entry = tarfile.TarInfo(path.relative_to(site).as_posix())
                entry.mode = 0o644
                entry.size = len(content)
                archive.addfile(entry, io.BytesIO(content))
    return gzip.compress(buffer.getvalue(), mtime=0)


def configmap(name, namespace, **fields):
    return json.dumps({
        "apiVersion": "v1",
        "kind": "ConfigMap",
        "metadata": {"name": name, "namespace": namespace},
        **fields,
    }, indent=2) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--git-base", required=True, help="Origin for project Git and Raw Devfile URLs")
    parser.add_argument("--image", help="Enterprise image pinned with @sha256; omit for A/B baseline")
    parser.add_argument("--route-host", help="Edge Route hostname; defaults to HTTPS Git origin")
    parser.add_argument("--output", type=Path, required=True, help="New output directory for this render")
    args = parser.parse_args()
    base = args.git_base.rstrip("/")
    url = urlsplit(base)
    if not re.fullmatch(r"https?://[a-zA-Z0-9.-]+(?::[0-9]+)?", base):
        parser.error("--git-base must be an HTTP(S) origin without credentials or a path")
    if args.image and not re.fullmatch(r"[a-zA-Z0-9._:/-]+@sha256:[a-f0-9]{64}", args.image):
        parser.error("--image must be pinned with @sha256 and 64 lowercase hex digits")
    route_host = args.route_host or (url.hostname if url.scheme == "https" else None)
    if route_host and not re.fullmatch(r"[a-z0-9.-]+", route_host):
        parser.error("--route-host must be a DNS hostname")

    if (args.output / "site").exists():
        parser.error("--output already contains a rendered site")
    args.output.mkdir(parents=True, exist_ok=True)
    instructions = (SOURCE / "instructions.md").read_text(encoding="utf-8")
    with tempfile.TemporaryDirectory(prefix="lab5-sources-") as temporary:
        work = Path(temporary)
        site = work / "site"
        revisions = {
            "a": publish_repo(work, site, "a", {
                "README.md": "# Lab 5 A\n\nSynthetic Git import with no Devfile.\n",
                "marker.txt": "LAB5_A_NO_DEVFILE\n",
            }),
            "b": publish_repo(work, site, "b", {
                "README.md": "# Lab 5 B\n\nSynthetic Git import with a team-owned Devfile.\n",
                "marker.txt": "LAB5_B_TEAM_DEVFILE\n",
                ".devfile.yaml": (SOURCE / "team.devfile.yaml").read_text(encoding="utf-8"),
            }),
            "instructions": publish_repo(work, site, "instructions", {"AGENTS.md": instructions}),
        }
        released_instructions = git(work / "instructions", "show", f"{revisions['instructions']}:AGENTS.md")
        if args.image:
            template = (SOURCE / "enterprise.devfile.yaml.in").read_text(encoding="utf-8")
            raw_devfile = (template.replace("@GIT_BASE@", base)
                           .replace("@A_REVISION@", revisions["a"])
                           .replace("@IMAGE@", args.image))
            (site / "enterprise.devfile.yaml").write_text(raw_devfile, encoding="utf-8")

        bundle = archive_site(site)
        shutil.copytree(site, args.output / "site")

    urls = {name: f"{base}/{name}.git" for name in revisions}
    if args.image:
        urls["enterpriseDevfile"] = f"{base}/enterprise.devfile.yaml"
    pins = {"revisions": revisions, "urls": urls}
    (args.output / "pins.json").write_text(json.dumps(pins, indent=2) + "\n", encoding="utf-8")
    (args.output / "release-agent.yaml").write_text(configmap(
        "lab5-agent-release", "openshift-devspaces", immutable=True,
        data={"AGENTS.md": released_instructions, "REVISION": revisions["instructions"] + "\n"},
    ), encoding="utf-8")
    bundle_manifest = configmap(
        "lab5-sources", NAMESPACE, binaryData={"fixture.tgz": base64.b64encode(bundle).decode("ascii")},
    )
    route = (SOURCE / "server.yaml.in").read_text(encoding="utf-8")
    route = (route.replace("@BUNDLE_SHA256@", hashlib.sha256(bundle).hexdigest())
             .replace("@ROUTE_HOST@", f"  host: {route_host}\n" if route_host else ""))
    (args.output / "sources.yaml").write_text(bundle_manifest + "---\n" + route, encoding="utf-8")
    print(json.dumps(pins, indent=2))


if __name__ == "__main__":
    main()
