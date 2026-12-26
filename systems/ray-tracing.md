# Ray tracing

[All systems](README.md) · [Workflows](workflows.md) · [Comparisons](comparisons.md)

| Project | What to try |
|---|---|
| [Embree](https://github.com/RenderKit/embree) · [Read](https://github.com/RenderKit/embree/blob/master/README.md) | Accelerate ray intersections. Compare a rebuilt acceleration structure with a refit after modest changes to the geometry. |
| [OSPRay](https://github.com/RenderKit/ospray) · [Read](https://github.com/RenderKit/ospray/blob/devel/README.md) | Render large scientific surfaces and volumes with ray tracing. Compare interactive preview with a converged still. |
| [Open Image Denoise](https://github.com/RenderKit/oidn) · [Read](https://github.com/RenderKit/oidn/blob/master/README.md) | Denoise ray-traced images. Inspect fine wires, dim reflections and successive frames for softened edges or shimmer. The local Cycles test ran on the CPU. |
| [Open VKL](https://github.com/RenderKit/openvkl) · [Read](https://github.com/RenderKit/openvkl/blob/devel/README.md) | Sample volumetric fields. Compare the cost of integrating a dense mist layer and an empty portion of the grid. |
| [OpenPGL](https://github.com/OpenPathGuidingLibrary/openpgl) · [Read](https://github.com/OpenPathGuidingLibrary/openpgl/blob/devel/README.md) | Study path guiding for difficult indirect light. Include training time when comparing how quickly a dark room clears. |
| [rkcommon](https://github.com/RenderKit/rkcommon) · [Read](https://github.com/RenderKit/rkcommon/blob/master/README.md) | C++ infrastructure used by Intel rendering projects. Check utility and build dependencies before integrating a renderer. |
| [pbrt-v4](https://github.com/mmp/pbrt-v4) · [Read](https://github.com/mmp/pbrt-v4/blob/master/README.md) | Use a reference physically based renderer to inspect an integrator, a camera model or the appearance of glass. |
| [Mitsuba 3](https://github.com/mitsuba-renderer/mitsuba3) · [Read](https://github.com/mitsuba-renderer/mitsuba3/blob/master/README.md) | Use differentiable rendering to fit selected material or light parameters. Hold a second view out of the fit. |
| [LuxCoreRender](https://github.com/LuxCoreRender/LuxCore) · [Read](https://github.com/LuxCoreRender/LuxCore/blob/main/README.md) | Check a caustic or glossy reflection with a physically based offline renderer. Compare convergence at equal wall time. |
| [appleseed](https://github.com/appleseedhq/appleseed) · [Read](https://github.com/appleseedhq/appleseed/blob/master/README.md) | Study offline image synthesis and material setup. Keep the camera fixed while changing the light transport method. |
| [Ray Tracing in One Weekend](https://github.com/RayTracing/raytracing.github.io) · [Read](https://github.com/RayTracing/raytracing.github.io/blob/release/README.md) | Build a minimal offline ray tracer. Isolate depth of field, reflection and sampling in separate exercises. |
| [Scratchapixel](https://github.com/scratchapixel/scratchapixel-code) · [Read](https://github.com/scratchapixel/scratchapixel-code/blob/main/README.md) | Reference implementations accompany graphics lessons. Trace a single camera ray from its pixel to the first intersection. |
| [Cycles](https://github.com/blender/cycles) · [Read](https://github.com/blender/cycles/blob/main/README.md) | Blender’s path tracer is also developed as an independent renderer. Compare elapsed time and noise on a small crop before committing to a sequence. |
| [Blender](https://github.com/blender/blender) · [Read](https://github.com/blender/blender/blob/main/README.md) | Build a textured environment and export its camera, color and depth. Test silhouettes against the result in the browser. |
| [NanoRT](https://github.com/lighttransport/nanort) · [Read](https://github.com/lighttransport/nanort/blob/release/README.md) | A compact, single-header ray tracing kernel. Try CPU ambient-occlusion baking on the same static mesh at two sample counts. |
| [OptiX applications](https://github.com/NVIDIA/OptiX_Apps) · [Read](https://github.com/NVIDIA/OptiX_Apps/blob/master/README.md) | Native NVIDIA ray tracing examples. Read the separation between scene construction, ray programs and output buffers. |
| [RTXGI](https://github.com/NVIDIA-RTX/RTXGI) · [Read](https://github.com/NVIDIA-RTX/RTXGI/blob/main/Readme.md) | Study NVIDIA’s techniques for indirect lighting. Inspect where lighting approximations fail around thin walls and moving objects. |
| [Cycles performance](https://github.com/blender/blender/blob/322b32c6356a3eb85a78b3a3d7151f6478610f55/source/blender/makesrna/intern/rna_scene.cc#L8183-L8189) | Try Persistent Data on a multi-frame Blender shot. Record both the second frame time and peak memory. Retained state trades memory for repeated work. |
