# Blender

Use a full render as the image reference. Export a lighter version with the same cameras to find which parts of the scene have to remain dynamic.

| Source | What to study |
|---|---|
| [Infinigen](https://github.com/princeton-vl/infinigen) | Separate placement rules from individual assets. Look for independent controls over the environment and the generated objects. |
| [BlenderProc](https://github.com/DLR-RM/BlenderProc) | Generate matched scene outputs for several camera poses. Check how depth and normals line up with the rendered pixels. |
| [Cycles](https://github.com/blender/cycles) | Track sampling, light transport and image buffers. Time one complete frame with a fixed upper sample limit. |
| [glTF I/O](https://github.com/KhronosGroup/glTF-Blender-IO) | Track a material and a camera through export. Inspect UVs, units, axes, normal maps and instancing. |
| [BlenderGIS](https://github.com/domlysz/BlenderGIS) | Relate elevation and map data to a usable local origin. Check distance between two known points. |
| [Flamenco](https://flamenco.blender.org/) | Study job distribution and shared storage. Check whether different workers resolve the same external assets. |

## Small experiment

Model a shallow stream with stones crossing the waterline. Render the same frame with and without a foreground rock. Use the depth passes to reveal what a moving camera would expose behind it. If the waterline splits when the camera shifts, add geometry or an extra view where the split occurs.

[CPU still measurement](../studies/cycles.md) · [Geometry and materials](../systems/geometry-materials.md) · [Video tools](../systems/render-farms-video.md) · [Home](../README.md)
