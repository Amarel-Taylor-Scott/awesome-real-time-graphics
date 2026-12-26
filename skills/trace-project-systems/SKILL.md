---
name: trace-project-systems
description: "Trace how a graphics demo, Three.js game, Blender scene or rendering engine implements a visible feature. Use for source study, technical comparisons, physics and material breakdowns or an independent design brief."
---

# Read a project from input to frame

Start with one observable event, such as a wet road changing under a headlight. Record the source, revision and whether you saw a running build. Describe what a deliberately broken version would look like.

## Find a place to read

Work in a narrow, read-only snapshot. Python 3.11+ is sufficient. This example runs from the skill directory.

```sh
python3 scripts/trace.py "$SNAPSHOT" --out locations.json
```

The default list in references/signals.json looks for literal terms, including shader and engine calls. The report gives relative paths, hashes and line numbers. It omits the source lines. Adjust a private copy with --config to look for your own symbols. Check the exclusions, scan limits and skipped files first. Bundles and code generated during builds may require separate review. Comments and unreachable code produce hits too.

## Follow the feature

1. Start with input, seed, update frequency and units. Locate the actual scene or game loop and any alternative backends. Follow the path active at the tested quality level.
2. Trace state changes through the physics step, geometry, normals, material, lighting, camera, compositing and export. For each stage record only the files that matter. Link each source observation to a stable revision and line range. Draw an arrow when a later pass consumes an earlier output.
3. Record what the implementation trades away. Look for work moved to a bake, lower resolutions, shared buffers, repeated geometry, culling, streaming, fallbacks and approximations. Include the effect on occlusions, reflections, disocclusion and motion.
4. Separate verified behavior, source evidence and inference. For example, an import of a physics engine says little about an individual wheel. Find the force calculation or write down what remains unknown.
5. Propose a small original implementation. Reuse the idea within the applicable license. Keep third-party artwork, names, scenes, sound and code out of an independent reproduction unless the necessary rights are clear.

Deliver a short diagram, pinned links, one hypothesis, one measurement that could disprove it and a fallback for the least capable target device.
