# Lab 5 synthetic package mirror

A private ClusterIP serves fixed Maven, npm and PyPI test artifacts over HTTP. The fixture uses the native package formats and read paths. It contains no credentials, does not forward requests upstream, and does not exercise JFrog Artifactory authentication, repository administration or availability. Use the approved HTTPS package endpoints and separately managed developer or team credentials for a real deployment.

## Deploy the fixture

From the repository’s `lab5/` directory, with the lab namespace already created:

```sh
oc -n ds-workshop-lab5 create configmap lab5-mirror-source \
  --from-file=server.py=mirror/server.py
oc -n ds-workshop-lab5 apply \
  -f mirror/service.yaml
oc -n ds-workshop-lab5 rollout status deployment/lab5-mirror --timeout=120s
```

The service has no Route. Its in-cluster address is `lab5-mirror.ds-workshop-lab5.svc.cluster.local:8080`. The address in the npm package metadata must match the address used by the client.

## Package configuration

Use the following configuration as the shared, credential-free workspace settings.

**Maven `settings.xml`**

```xml
<settings xmlns="http://maven.apache.org/SETTINGS/1.2.0">
  <mirrors>
    <mirror>
      <id>lab5-mirror</id>
      <mirrorOf>*</mirrorOf>
      <url>http://lab5-mirror.ds-workshop-lab5.svc.cluster.local:8080/maven/</url>
    </mirror>
  </mirrors>
</settings>
```

**npm `.npmrc`**

```ini
registry=http://lab5-mirror.ds-workshop-lab5.svc.cluster.local:8080/npm/
```

**pip `pip.conf`**

```ini
[global]
index-url = http://lab5-mirror.ds-workshop-lab5.svc.cluster.local:8080/pypi/simple/
trusted-host = lab5-mirror.ds-workshop-lab5.svc.cluster.local
```

The pip `trusted-host` setting is limited to the lab's HTTP service. The Maven mirror directs all repository lookups to the fixture, which serves only the one pinned artifact.

## Verify from a workspace

Set `mounted_settings`, `mounted_npmrc` and `mounted_pip_config` to the actual mounted paths in that workspace. Copy `probe-pom.xml` alongside the project, then run from its directory.

```sh
probe_dir="$(mktemp -d)"
mvn --batch-mode --settings "$mounted_settings" \
  -Dmaven.repo.local="$probe_dir/maven-repository" --file probe-pom.xml validate
npm --userconfig "$mounted_npmrc" --cache "$probe_dir/npm-cache" \
  --no-update-notifier --ignore-scripts pack lab5-workspace-baseline@1.0.0 \
  --pack-destination "$probe_dir"
env -u PIP_INDEX_URL -u PIP_EXTRA_INDEX_URL -u PIP_TRUSTED_HOST \
  PIP_CONFIG_FILE="$mounted_pip_config" \
  pip --disable-pip-version-check --no-cache-dir \
  download --no-deps --dest "$probe_dir" 'lab5-workspace-baseline==1.0.0'
```

The Maven probe declares the fixture as a build extension so Maven resolves the POM and JAR during `validate`, without requiring a separate dependency plugin or remote Internet access. npm saves the tarball and pip saves the wheel. Each run creates a fresh Maven and npm cache and disables pip caching. The pip command clears the environment overrides for these settings so the request uses the mounted configuration.

From an admin terminal, compare the workspace output with the server's package requests:

```sh
oc -n ds-workshop-lab5 logs deployment/lab5-mirror
```
