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

    # Publish only the Git objects and refs required for a read-only checkout.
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
