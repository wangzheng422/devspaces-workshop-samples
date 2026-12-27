# Instructor guide

[Workshop](../README.md) · [Preflight](../environment/README.md)

For 300+ online viewers share one screen. Send the static lesson link and downloadable notes. Do not share the administrator session, grant a shared login or assume 300 simultaneous workspaces. Use one instructor, a moderator collecting questions and a separate environment owner.

| Minutes | 60-minute demo | 120-minute extended session |
|---|---|---|
| 0–6 | Show the incorrect refund | Show the incorrect refund |
| 6–18 | Import Git and inspect tools | Browser import and identity |
| 18–30 | Fix and preview | Factory links |
| 30–42 | Save and reopen | Build, image and settings |
| 42–50 | Launch variations and review | Repair and tests |
| 50–60 | Questions and next project | Preview and restart |
| 60–90 | — | Python, policy, AI review |
| 90–110 | — | Replay a selected task and review capacity |
| 110–120 | — | Questions and ownership |

Pre-create two separate browser identities. Keep a clean Git A and a second user with the tools image. Check DNS, WebSockets, Git, terminal input, preview and application results before screen sharing. Open the persistent entry early. Keep sign-in private. Keep the sample repository and a verified local copy of the exercise if a dependency is unavailable. Explain every fallback. Students can later fork the release and replace the example host in the builder. Before offering hands-on seats, verify actual peak users, project stack, storage delays and support ownership.

## Private classroom

From the dedicated checkout enter the private DNS suffix issued by the platform team. Only the exact Dev Spaces and Git hosts are enabled for this private suffix. Rebuild with make site before publishing.

```bash
read -r CLASS_DOMAIN
python3 website/build.py --classroom-domain "$CLASS_DOMAIN"
```

**Example output**

```text
113 pages + 2 builders, local links OK
```

## Plan for the wait

Show both totals first and choose a tooling path. At Starting, switch to another account for the notebook and permissions. Check the original entry after about five minutes. If it is still starting inspect the mount events and explain any use of reference images.
