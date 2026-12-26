---
name: compare-project-forks
description: "Audit a public project fork against its upstream. Use for meaningful forks, variants, release comparisons, changed scene code and deciding whether an update deserves to appear in a discovery ledger."
---

# Compare the contribution of a fork

## Compare like with like

Use canonical owner and repository identifiers. Resolve both tips to full commit IDs close together in UTC. A fork’s creation date or latest push is only a lead. Gather its description, release notes and playable URL if present. Keep unavailable and renamed forks in the ledger.

For a local Git mirror with both histories present, run from this skill’s directory with Python 3.11+ and a recent Git version.

```sh
python3 scripts/compare.py "$MIRROR" "$UPSTREAM_COMMIT" "$FORK_COMMIT" --out fork.json
```

This reads Git objects without checking out code, following submodules or contacting a remote. A partial or shallow clone may need an authorized history fetch first. Use a separate read-only mirror for untrusted material and verify the host before acquiring missing objects.

## Inspect two differences

- **Common base to fork.** Identify files and decisions introduced on the fork’s line. Trace one change through the relevant renderer, interaction, packaging, documentation or asset pipeline. Include source links pinned to the fork commit.
- **Upstream tip to fork tip.** Identify upstream work that is still absent. Separate stale behavior from deliberate edits. If there is more than one common base, inspect each. Check whether equivalent work has already landed via another commit.

Ignore stars, a new owner name, a rewritten history or a synced branch as proof of a new feature. Mark pure hosting, build output, generated lockfiles and metadata changes accurately. A hosting fix can matter if it restores a playable release. Check that outcome in a clean environment.

## Deliver

Record both commit IDs, the base, divergence, changed paths, source links, released artifact and the test that establishes the visible difference. If there is no common ancestor or the history is incomplete, say so and leave novelty unresolved. Never claim a speedup from code review alone.
