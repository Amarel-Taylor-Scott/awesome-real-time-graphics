# Godot

Start with a small project and choose the renderer for the actual target. Check the Godot version and any native extension requirements before assuming that a desktop example can run in a browser.

| Source | What to study |
|---|---|
| [Demo projects](https://github.com/godotengine/godot-demo-projects) | Isolate one rendering or input behavior in a minimal scene. Match the example branch to your engine. |
| [Third-person demo](https://github.com/godotengine/tps-demo) | Follow character motion, lighting and the response of a camera near walls. |
| [Terrain3D](https://github.com/TokisanGames/Terrain3D) | Compare terrain material blending, collision and changes in detail between patches. |
| [Godot Voxel](https://github.com/Zylann/godot_voxel) | Inspect terrain with caves and overhangs. Watch rebuilds at chunk boundaries. |
| [HeightMap terrain](https://github.com/Zylann/godot_heightmap_plugin) | Study a height field for open hills with one elevation per horizontal location. |
| [Renderer comparison](https://github.com/godotengine/godot-docs/blob/a272665d44635ec24da0d73835198b3273c58053/tutorials/rendering/renderers.rst) | Check target platforms and rendering features against the selected version. |

## Small experiment

Take one winding camera route across a patch boundary. Record the terrain silhouette, the instant a shadow splits and the contact point under a wheel. Repeat with a simplified mesh. A small difference in an image can cover a very visible change in suspension movement.

[Terrain tools](../systems/terrain-maps.md) · [Graphics APIs](../systems/graphics-apis.md) · [Home](../README.md)
