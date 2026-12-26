---
name: archive-project-evidence
description: "Create a reproducible, read-only inventory of game demos, tools, release archives, local HTML and source revisions. Use when a project claims to be a portable single file or when a downloaded artifact may differ from its source."
---

# Keep evidence for the exact artifact

## Preserve the chain

1. Identify the official project, demo, release, exact file and license separately. Keep release tags and resolved commit IDs. If a source is private or needs an account, record the restriction and omit personal material from shared outputs.
2. Keep a copy only when authorized. Never fetch soundtracks or redistribute assets by default. Treat source as data. Disable checkout hooks and smudge filters. Avoid opening untrusted project formats in a desktop app. Keep archives intact and check paths, expansion sizes, links and nesting before any extraction.
3. Fingerprint a local file using Python 3.11+. Use a different output directory for each observation. Do not put a credential or a signed query string in the public source field.

```sh
python3 scripts/inspect_file.py scene.html --source "$PUBLIC_SOURCE" --out receipt.json
```

Pass an optional full Git commit with `--revision`. The script computes a streaming digest and byte count. Its bounded HTML scan records dependency hints without accessing external URLs or running page scripts. Inline data, dynamic imports, declared preload links and conditional code can mislead a static check. Inspect the actual runtime.

## Test the claim

- Use a disposable machine with networking disabled, no user data, a read-only copy of only the file and an empty browser profile. Keep download handling and service workers disabled. Block requests other than the exact entry and its embedded resources. Do not weaken protections in an ordinary browsing session.
- Record the digest, browser, observed renderer, viewport, timestamps, failed requests, errors and inputs. Wait for actual scene motion. Pause it or drive it into a different state. Inspect at least two decoded frames plus a visible reaction such as orbiting, accelerating or a mode change. A splash screen, timer or animated loader alone is insufficient.
- A applies only to the exact responsive file in this test. Use B for one HTML requiring another file or a CDN, C for an available portable export path, D for a multi-file project and E for unsupported claims. A separately bundled edition needs a distinct record linked to its origin.
- Keep the original receipt after a correction. Record failure details and what changed in the retest. Distinguish a blocked test from a failure of the project.

## Deliver

Give a link to the original, a playable route if confirmed, the precise build hash, the classification, the packaging limitation and one observation. Publish only source-backed statements the audience can verify. Keep local paths, screenshots of protected material and personal data out of a shared ledger.
