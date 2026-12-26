# Geometry & materials

[All systems](README.md) · [Workflows](workflows.md) · [Comparisons](comparisons.md)

| Project | What to try |
|---|---|
| [OpenUSD](https://github.com/PixarAnimationStudios/OpenUSD) · [Read](https://github.com/PixarAnimationStudios/OpenUSD/blob/dev/README.md) | Compose geometry, materials and cameras across applications. Load the visible set first and compare compatible Hydra render delegates. |
| [MaterialX](https://github.com/AcademySoftwareFoundation/MaterialX) · [Read](https://github.com/AcademySoftwareFoundation/MaterialX/blob/main/README.md) | Exchange material graphs. Verify the same look on a reference object and check which nodes survive export. |
| [OpenSubdiv](https://github.com/PixarAnimationStudios/OpenSubdiv) · [Read](https://github.com/PixarAnimationStudios/OpenSubdiv/blob/dev/README.md) | Evaluate subdivision surfaces. Compare edge sharpness and silhouette error at successive subdivision levels. |
| [Alembic](https://github.com/alembic/alembic) · [Read](https://github.com/alembic/alembic/blob/master/README.txt) | Cache time-varying geometry for interchange. Compare an imported mesh at the first, middle and last samples with the original simulation. |
| [glTF Validator](https://github.com/KhronosGroup/glTF-Validator) · [Read](https://github.com/KhronosGroup/glTF-Validator/blob/main/README.md) | Read the validation report before looking for shader defects. Check attribute types, animation channels and required extensions. |
| [Blender glTF I/O](https://github.com/KhronosGroup/glTF-Blender-IO) · [Read](https://github.com/KhronosGroup/glTF-Blender-IO/blob/main/README.md) | Inspect the importer and exporter together. Send a camera and one material through a round trip before exporting the full world. |
| [glTF Sample Viewer](https://github.com/KhronosGroup/glTF-Sample-Viewer) · [Read](https://github.com/KhronosGroup/glTF-Sample-Viewer/blob/main/README.md) | Open the same glTF in the Khronos viewer and the target application. Compare environment, exposure and material extensions. |
| [glTF Transform](https://github.com/donmccurdy/glTF-Transform) · [Read](https://github.com/donmccurdy/glTF-Transform/blob/main/README.md) | Edit and optimize a glTF asset in a script. Record node, primitive and material counts before and after deduplication. |
| [meshoptimizer](https://github.com/zeux/meshoptimizer) · [Read](https://github.com/zeux/meshoptimizer/blob/master/README.md) | Reduce processing of repeated vertices. Compare vertex-cache order, vertex count, screen-space error and render time. |
| [Draco](https://github.com/google/draco) · [Read](https://github.com/google/draco/blob/main/README.md) | Compress geometry for transfer. Include the decoder and decompression latency in any single-file size comparison. |
| [xatlas](https://github.com/jpcy/xatlas) · [Read](https://github.com/jpcy/xatlas/blob/master/README.md) | Generate non-overlapping UVs for lightmaps. Inspect chart seams and padding after reducing texture resolution. |
| [Assimp](https://github.com/assimp/assimp) · [Read](https://github.com/assimp/assimp/blob/master/Readme.md) | Load multiple source formats into a common representation. Validate units, hierarchy, tangents and joint transforms. |
| [TinyGLTF](https://github.com/syoyo/tinygltf) · [Read](https://github.com/syoyo/tinygltf/blob/release/README.md) | Inspect glTF from native code. Compare bounds before and after reading an interleaved vertex buffer. |
| [cgltf](https://github.com/jkuhlmann/cgltf) · [Read](https://github.com/jkuhlmann/cgltf/blob/master/README.md) | Load glTF from a small C codebase. Check binary data offsets, index types and the scene’s default camera. |
| [Hydra](https://openusd.org/release/api/hd_page_front.html) | Feed the same USD scene to different render delegates. Compare how each interprets the lighting and material network. |
