# Awesome Real-Time Graphics

A field guide to playable browser worlds and the systems that draw them. Find a working example, inspect the source, then test one idea on your own scene.

[**Play a game**](worlds/games.md) · [**Explore a scene**](worlds/scenes.md) · [**Try a simulation**](worlds/simulations.md) · [**Choose a renderer**](systems/workflows.md) · [**Run a small test**](skills/README.md)

![A rainy mountain road and a lit kitchen in the corrected software render](studies/images/fallback-check.png)

*This frame ran on a CPU. An earlier draw lost almost the entire storefront even though OpenGL reported success. [See both frames and the fix.](studies/softpipe.md)*

## Five places to start

| World | What to look for | Open |
|---|---|---|
| KOMOREBI | Paint reflections as the car moves under the trees | [HTML release](https://github.com/Leonxlnx/komorebi/releases/download/v1.1.0/KOMOREBI.html) · [Source](https://github.com/Leonxlnx/komorebi) |
| Afterglow City | Change the weather and move between dusk, night and dawn | [Play](https://j-o-h-n-m.github.io/afterglow-city/) · [Source](https://github.com/J-o-h-n-M/afterglow-city) |
| Bottle Sea | Follow a camera past a rainbow and a waterfall | [Play](https://starknightt.github.io/bottle-sea/) · [Source](https://github.com/StarKnightt/bottle-sea) |
| Clearwater | Move the surface and follow the light on the seabed | [Play](https://aureliengmz.github.io/clearwater/) · [Source](https://github.com/Aureliengmz/clearwater) |
| The Golden Line | Compare the apparent speed from different train cameras | [Play](https://starknightt.github.io/golden-line/) · [Source](https://github.com/StarKnightt/golden-line) |

The [single-file directory](worlds/README.md) records 42 distinct offline tests conducted on 26 December 2026 UTC. The [file ledger](data/interactive.csv) identifies the exact bytes, hash, source revision, browser and interaction. The published URLs can change. Two entries describe local exports. Check the edition before relying on a download. Some sites require WebGPU and some scenes include flashing lights. Treat downloaded HTML as executable code and use an isolated environment.

## Choose an engine

[Three.js](engines/threejs.md) · [Blender](engines/blender.md) · [Unity](engines/unity.md) · [Unreal Engine](engines/unreal.md) · [Godot](engines/godot.md)

These pages pair example projects with specific experiments. The engine reading lists and system directory include source reviews. Only the [single-file entries](worlds/README.md) carry the offline test designation.

## Choose a technique

- **Run on available hardware.** [CPU rendering](systems/cpu-2d-drawing.md), [ray tracing](systems/ray-tracing.md), [graphics translation](systems/graphics-apis.md), [virtual machines](systems/virtual-machines.md) and [parallel work](systems/parallel-computing.md).
- **Make a larger scene fit.** [Texture streaming](systems/textures-storage.md), [geometry and materials](systems/geometry-materials.md), [terrain](systems/terrain-maps.md) and [browser rendering](systems/browser-rendering.md).
- **Make the scene move.** [Camera recovery](systems/camera-recovery.md), [physics](systems/physics-navigation.md), [water and sky](systems/water-sky.md), [sound and controls](systems/sound-controls.md).
- **Deliver the result.** [Quality and profiling](systems/quality-profiling.md) and [render farms and video](systems/render-farms-video.md).

Explore [226 repositories and 33 technical references](systems/README.md), [12 workflows](systems/workflows.md) or [87 paired comparisons](systems/comparisons.md). Archived projects are marked. [Download the directory as CSV.](data/systems.csv)

## Check a claim

[Seven measured examples](studies/README.md) cover a native GPU, software backends, Chromium, indexed geometry, tiled storage, a Blender still, a waterfall and a segmented video. These are observations on one shared machine. Run `python3 verify.py` to recheck the recorded figures without installing packages or accessing the network.

[Seven skills](skills/README.md) include search tools, source tracing, a visual comparison, bounded tuning and a workflow for recovering a camera from an authorized clip. The [research guide](research/README.md) shows how to search in more languages and how to [read a fork](research/forks.md).

See [contribution guidelines](CONTRIBUTING.md) for evidence, rights and corrections.
