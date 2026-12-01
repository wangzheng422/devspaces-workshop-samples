"""Serve three fixed, synthetic package fixtures from an in-cluster HTTP service."""

import base64
import csv
from gzip import compress
from hashlib import sha1, sha256, sha512
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from io import BytesIO, StringIO
import json
import os
from tarfile import TarFile, TarInfo
from urllib.parse import urlsplit
from zipfile import ZipFile, ZipInfo


VERSION = "1.0.0"
PACKAGE = "lab5-workspace-baseline"
MODULE = "lab5_workspace_baseline"
MAVEN_PATH = f"/maven/com/example/lab5/workspace-baseline/{VERSION}/workspace-baseline-{VERSION}"
NPM_TARBALL = f"/npm/{PACKAGE}/-/{PACKAGE}-{VERSION}.tgz"
WHEEL = f"{MODULE}-{VERSION}-py3-none-any.whl"
DIST = f"{MODULE}-{VERSION}.dist-info"
PYPI_WHEEL = f"/pypi/packages/{WHEEL}"


def zip_bytes(files):
    buffer = BytesIO()
    with ZipFile(buffer, "w") as archive:
        for name, data in files.items():
            archive.writestr(ZipInfo(name), data)
    return buffer.getvalue()


maven_pom = b"""<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>com.example.lab5</groupId>
  <artifactId>workspace-baseline</artifactId>
  <version>1.0.0</version>
</project>
"""
maven_jar = zip_bytes({
    "META-INF/MANIFEST.MF": b"Manifest-Version: 1.0\r\n\r\n",
    "lab5-workspace-baseline.properties": b"version=1.0.0\n",
})

npm_manifest = {"name": PACKAGE, "version": VERSION, "main": "index.js"}
npm_buffer = BytesIO()
with TarFile(fileobj=npm_buffer, mode="w") as npm_archive:
    for name, data in {
        "package/package.json": json.dumps(npm_manifest).encode(),
        "package/index.js": f"module.exports = '{PACKAGE}@{VERSION}';\n".encode(),
    }.items():
        entry = TarInfo(name)
        entry.size = len(data)
        entry.mode = 0o644
        npm_archive.addfile(entry, BytesIO(data))
npm_tarball = compress(npm_buffer.getvalue(), mtime=0)
npm_packument = json.dumps(
    {
        "name": PACKAGE,
        "dist-tags": {"latest": VERSION},
        "versions": {
            VERSION: {
                **npm_manifest,
                "dist": {
                    "tarball": f"{os.environ.get('MIRROR_PUBLIC_BASE', 'http://127.0.0.1:8080')}{NPM_TARBALL}",
                    "integrity": f"sha512-{base64.b64encode(sha512(npm_tarball).digest()).decode()}",
                    "shasum": sha1(npm_tarball).hexdigest(),
                },
            }
        },
    }
).encode()

wheel_files = {
    f"{MODULE}/__init__.py": f"__version__ = '{VERSION}'\n".encode(),
    f"{DIST}/METADATA": f"Metadata-Version: 2.1\nName: {PACKAGE}\nVersion: {VERSION}\n\n".encode(),
    f"{DIST}/WHEEL": b"Wheel-Version: 1.0\nGenerator: lab5-fixture\nRoot-Is-Purelib: true\nTag: py3-none-any\n",
}
record = StringIO(newline="")
record_csv = csv.writer(record)
for name, data in wheel_files.items():
    digest = base64.urlsafe_b64encode(sha256(data).digest()).decode().rstrip("=")
    record_csv.writerow((name, f"sha256={digest}", len(data)))
record_csv.writerow((f"{DIST}/RECORD", "", ""))
wheel_files[f"{DIST}/RECORD"] = record.getvalue().encode()
wheel = zip_bytes(wheel_files)

routes = {
    "/healthz": ("text/plain", b"ok\n"),
    f"{MAVEN_PATH}.pom": ("application/xml", maven_pom),
    f"{MAVEN_PATH}.jar": ("application/java-archive", maven_jar),
    f"/npm/{PACKAGE}": ("application/json", npm_packument),
    NPM_TARBALL: ("application/octet-stream", npm_tarball),
    "/pypi/simple/": (
        "text/html",
        f"<!doctype html><a href='{PACKAGE}/'>{PACKAGE}</a>\n".encode(),
    ),
    f"/pypi/simple/{PACKAGE}/": (
        "text/html",
        f"<!doctype html><a href='{PYPI_WHEEL}#sha256={sha256(wheel).hexdigest()}'>{WHEEL}</a>\n".encode(),
    ),
    PYPI_WHEEL: ("application/octet-stream", wheel),
}
for extension, contents in {"pom": maven_pom, "jar": maven_jar}.items():
    routes[f"{MAVEN_PATH}.{extension}.sha1"] = ("text/plain", sha1(contents).hexdigest().encode())
    routes[f"{MAVEN_PATH}.{extension}.sha256"] = ("text/plain", sha256(contents).hexdigest().encode())


class MirrorHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_fixture(include_body=True)

    def do_HEAD(self):
        self.send_fixture(include_body=False)

    def send_fixture(self, include_body):
        location = urlsplit(self.path).path
        fixture = routes.get(location)
        if fixture is None:
            self.send_error(404)
            return

        content_type, body = fixture
        self.send_response(200)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        if include_body:
            self.wfile.write(body)

    def log_request(self, code="-", size="-"):
        self.log_message("%s %s %s", self.command, urlsplit(self.path).path, code)


if __name__ == "__main__":
    ThreadingHTTPServer(("0.0.0.0", 8080), MirrorHandler).serve_forever()
