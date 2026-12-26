---
name: discover-project-trends
description: "Search for recent public projects, demos and releases across GitHub, festivals, game jams, Blender, Three.js and other creative communities. Use for a dated shortlist, a trend check or a repeat search that needs deduplication."
---

# Find recent projects and trace them to source

Decide what counts as relevant first. For a portable world, write down the effect, packaging constraint and input response you expect. For a tool, identify a real operation and the scene that could exercise it.

## Establish a window

1. Use the requested UTC interval. If no interval was supplied, start with 30 calendar days ending today. For a follow-up search, carry the time of the last successful pass and overlap by 48 hours. Leave failed intervals open.
2. Use the date of the actual post, release or material change. A crawl date, a recent synchronization or a model name in the repository is weak evidence of novelty.
3. Generate leads with Python 3.11 or later. Run the examples from the directory containing this file. The scripts write links or calculate dates locally. No accounts or network calls are required.

```sh
python3 scripts/window.py --end 2026-12-26T06:00:00Z
python3 scripts/explore.py "forest driving" --profile browser --start 2026-11-27 --end 2026-12-26 --alias "単一HTML" --symbol "MeshPhysicalMaterial" --out leads.csv
```

Choose a profile from references/queries.json. Keep the manual search interval precise even when an engine only accepts whole days. Rotate local phrases in references/locales.json and add local event names, universities or engine-specific terms. Use a model name only in an extra pass. Always keep an unbranded search.

## Verify the leads

- Open public sources. Read a project’s entry point, release notes and documentation. Trace social or jam announcements to the creator’s demo, repository and exact revision. Respect site rate limits and keep group posts or personal data out of public reports.
- Record the source URL, demo, downloadable artifact, owner handle where public, date, revision, file hash, format, measured size, declared license, implementation clue, and observations. Record unknowns explicitly. A code license alone cannot clear separate media.
- Keep evidence of popularity distinct. Record the count, platform and observation time. A cumulative star count does not measure recent growth. For growth compare snapshots of the same item and site. Prefer an older working build over an unverified viral clip when the goal is to learn.
- For forks, compare the merge base and patch. Only resurface a previously recorded project after a material change in behavior, visuals, portability, source or licensing.
- For browser worlds use A for a verified interactive offline file, B for a page with external requirements, C for a documented portable export, D for a multi-file project and E for a claim or footage. Scope each result to one exact artifact. Record actual checks and failures.

## Close a pass

Lead with the strongest usable projects and a direct link to each. Distinguish games, engines, simulations and scenes. Include one transferable technique per result, then weaker leads and what the search missed. If nothing new qualifies, say “no new verified finds”.

Save the exact UTC interval, attempted sources, blocked surfaces, terms that produced independent results, coverage gaps and next overlap. Reserve one search for a low-yield language or a new community to reduce selection bias. Keep publication and scheduling separate from research.
