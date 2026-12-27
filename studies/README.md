# Measured examples

These are observations from one shared Linux workstation on 26 December 2026 UTC. Its processor was an Intel Core i7-11700 and its graphics card was an NVIDIA GeForce RTX 3060. Load varied between runs. The examples illustrate how to check an approach and spot misleading results.

| Decision | Evidence |
| --- | --- |
| [Could a software renderer silently miss half the scene?](softpipe.md) | Inspect a failed frame, its repair and a hardware reference. |
| [Which path can finish the shot?](routes.md) | Compare seven graphics paths, including two translated CPU routes. |
| [Can shared vertices keep the picture intact?](mesh.md) | Check nine image hashes and the memory cost of an index buffer. |
| [When is a tile cache big enough?](tiles.md) | Track requested bytes, decompressions, OS reads and decoded pixels. |
| [What does a full CPU still cost?](cycles.md) | Separate loading, path tracing, denoising and file output from playback. |
| [Can a waterfall run from one file?](waterfall.md) | Look at two local exports, particle counts and browser controls. |
| [Can an interrupted render resume?](sequence.md) | Review the time and memory for ten independently encoded sections. |

## Separate browser studies

[Map motion and path timing](map-motion/README.md) compares 240 positions on one route and includes a single-file viewer with seven ways to present the terrain. It was checked on December 27 in a separate browser environment. It is outside the seven workstation examples and has its own evidence and verification command.

[Five rooms and a missing exit](panorama/README.md) tests an original gallery in two browser rendering paths. One missing link strands visitors in a room while leaving all five destinations reachable. Includes a C++ panorama generator, a viewer template, offline evidence and a graph check.

## Recheck the figures

Run `python3 verify.py` from the repository root with Python 3.11 or later. It reads only the included tables and the small diagnostic images. The verification covers the arithmetic, links between observations, known file hashes and consistency of the reports. It does not rerun the original applications. The original large scene, textures, machine logs, videos and soundtracks remain outside this repository.

The two small images below show the same camera at the same time in the same software renderer.

| Original vertex order generated in the shader | Shared vertices in an ordered index buffer |
|---|---|
| ![Road and kitchen missing](images/soft.png) | ![Road and kitchen restored](images/fallback-check.png) |

The roadside kitchen is an original Blender scene with procedural geometry and materials. Lighting, surface and plant inputs include [Poly Haven assets](https://polyhaven.com/license), including [Kloppenheim 01](https://polyhaven.com/a/kloppenheim_01_puresky) and [Small Tree 02](https://polyhaven.com/a/tree_small_02). The lettering uses Noto Serif CJK. Only the finished diagnostic renders are included.

[Home](../README.md) · [Source directory](../systems/README.md) · [Skills](../skills/README.md)
