# OpenShift Dev Spaces Workshop

[中文](README.zh-CN.md)

**V9 · Workshop. Historical observations are explicitly labelled.** Follow a synthetic order from a Git URL to a reviewed fix. Join the live demonstration with a browser. Run it later in a dedicated lab using your own identity, storage and approved services.

[Platform preparation](environment/README.md) · [Instructor guide](instructor/README.md) · [Factory links](lab-02-factory-url/README.md)

[Keycloak](integrations/keycloak/README.md) · [OpenCode](integrations/opencode/README.md) · [OpenShell](integrations/openshell/README.md) · [Synthetic API](integrations/orders/README.md) · [Profiles](environment/profiles.md) · [Versions](integrations/versions.md)

## Start with your role

**Viewer** · Use the website or read Lab 01, 02 and 04. No cluster is needed to follow the talk.

**Developer** · With a provisioned workspace service, ask for approved Git A and B URLs. Begin with Lab 01.

**Administrator** · Read Lab 00 first. The dedicated installer refuses existing installations. Verify the release before broader use.

## Lab guide

- [Lab 00 · Prepare an isolated classroom](lab-00-preparation/README.md) · Platform administrator

- [Lab 01 · Open your first workspace](lab-01-first-workspace/README.md) · Developer

- [Lab 02 · Build a launch link](lab-02-factory-url/README.md) · Developer and instructor

- [Lab 03 · Share enterprise tools](lab-03-enterprise-environment/README.md) · Platform administrator and developer

- [Lab 04 · Fix the one-cent error](lab-04-java-development/README.md) · Developer

- [Lab 05 · Resume your work](lab-05-storage-lifecycle/README.md) · Developer and storage owner

- [Lab 06 · Reconcile in Python](lab-06-python-notebook/README.md) · Developer and storage owner

- [Lab 07 · Control team access](lab-07-team-security/README.md) · Administrator and two users

- [Lab 08 · Review AI changes](lab-08-ai-assisted-development/README.md) · Developer and independent reviewer

- [Lab 09 · Size a pilot](lab-09-capacity-planning/README.md) · Instructor and platform owner

## Local checks and site

```bash
python3 -m venv .workshop/venv
source .workshop/venv/bin/activate
python3 -m pip install -r website/requirements.txt
make test
make site
```

**Example output · illustrative excerpt**

```text
Invalid input rejected and class sizes constrained. Live installation pending.
2 failures -> 5 passes, altered tests rejected
Offline checks complete. Cluster acceptance remains separate.
113 pages + 2 builders, local links OK
```

Open dist/index.html. These checks require Python 3.9+, Git, Java 17, Node.js, Bash and a local loopback connection. They do not establish that an OpenShift install works. Never commit workshop.env, auth state, private keys, cluster exports or real source.

## Online and offline

[Workshop](https://wangzheng422.github.io/devspaces-workshop-samples/) · [Factory URL](https://wangzheng422.github.io/devspaces-workshop-samples/classroom/factory-en.html) · [Release](https://github.com/wangzheng422/devspaces-workshop-samples/releases)

Find the previous lab0 through lab5 paths in the [archived revision](https://github.com/wangzheng422/devspaces-workshop-samples/tree/f2686eb3fd2a7e59c9b6967bfc401cc5f068f971). Keep the instructions and source at the same revision.
