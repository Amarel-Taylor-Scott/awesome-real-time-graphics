# Compare two approaches

[Systems](README.md) · [Workflows](workflows.md) · [Home](../README.md)

Each comparison suggests an experiment. A translator can change which driver runs the work. A cache can change which bytes are requested. Record the actual driver and requested bytes to tell these effects apart.

## CPU & 2D drawing

| Start here | Pair with | Experiment |
|---|---|---|
| [Software Rasterizer](https://github.com/nikolausrauch/software-rasterizer) | [Scratchapixel](https://github.com/scratchapixel/scratchapixel-code) | Use an independent camera-ray example to check the same triangle in a CPU rasterizer. |
| [Graphics Gems](https://github.com/erich666/GraphicsGems) | [Imath](https://github.com/AcademySoftwareFoundation/Imath) | Use reference geometry algorithms to validate a coordinate transform. |
| [tiny-skia](https://github.com/linebender/tiny-skia) | [Skia](https://skia.org/docs/) | Compare a minimal Rust CPU drawing library with a larger graphics API. |
| [Kurbo](https://github.com/linebender/kurbo) | [Blend2D](https://github.com/blend2d/blend2d) | Compare sampled curve geometry with the final filled vector path. |
| [SDL](https://github.com/libsdl-org/SDL) | [OpenAL Soft](https://github.com/kcat/openal-soft) | Test a moving sound source separately from the window and controller input. |
| [LLVMpipe](https://docs.mesa3d.org/drivers/llvmpipe.html) | [Lavapipe](https://docs.mesa3d.org/sourcetree.html) | Identify CPU rendering through OpenGL or Vulkan even when both diagnostics mention LLVMpipe. |
| [LLVMpipe](https://docs.mesa3d.org/drivers/llvmpipe.html) | [Softpipe](https://docs.mesa3d.org/systems.html) | Compare multithreaded compilation and a reference shader interpreter on the same geometry. |
| [LLVMpipe](https://docs.mesa3d.org/drivers/llvmpipe.html) | [Windows WARP](https://learn.microsoft.com/en-us/windows/win32/direct3darticles/directx-warp) | Check a CPU-rendered preview under Linux OpenGL and Windows Direct3D. |
| [LLVMpipe](https://docs.mesa3d.org/drivers/llvmpipe.html) | [Mesa configuration](https://docs.mesa3d.org/envvars.html) | Verify the actual software renderer after selecting a Mesa driver. |
| [Lavapipe](https://docs.mesa3d.org/sourcetree.html) | [Zink](https://docs.mesa3d.org/drivers/zink.html) | Check the two layers when a desktop OpenGL application runs over software Vulkan. |
| [Lavapipe](https://docs.mesa3d.org/sourcetree.html) | [Chromium software rendering](https://chromium.googlesource.com/chromium/src/+/main/docs/gpu/swiftshader.md) | Compare software rendering choices for a trusted browser test and verify renderer identity. |

## Ray tracing

| Start here | Pair with | Experiment |
|---|---|---|
| [OpenPGL](https://github.com/OpenPathGuidingLibrary/openpgl) | [Ray Tracing in One Weekend](https://github.com/RayTracing/raytracing.github.io) | Compare basic path tracing with a method that guides the sampling process. |
| [rkcommon](https://github.com/RenderKit/rkcommon) | [oneTBB](https://github.com/uxlfoundation/oneTBB) | Record the threading library when comparing two builds of a rendering component. |
| [OptiX applications](https://github.com/NVIDIA/OptiX_Apps) | [RTXGI](https://github.com/NVIDIA-RTX/RTXGI) | Study separate techniques for ray tracing and cached indirect illumination. |
| [Cycles performance](https://github.com/blender/blender/blob/322b32c6356a3eb85a78b3a3d7151f6478610f55/source/blender/makesrna/intern/rna_scene.cc#L8183-L8189) | [Flamenco](https://flamenco.blender.org/) | Estimate per-worker memory before enabling retained scene data on a Blender farm. |

## Graphics APIs

| Start here | Pair with | Experiment |
|---|---|---|
| [MoltenVK](https://github.com/KhronosGroup/MoltenVK) | [KosmicKrisp](https://docs.mesa3d.org/drivers/kosmickrisp.html) | Check the current recommendation and target devices before choosing a Vulkan implementation over Metal. |
| [DXVK](https://github.com/doitsujin/dxvk) | [vkd3d-proton](https://github.com/HansKristian-Work/vkd3d-proton) | Identify the Direct3D version before choosing a Vulkan translation path. |
| [D3D12 Memory Allocator](https://github.com/GPUOpen-LibrariesAndSDKs/D3D12MemoryAllocator) | [DirectXTex](https://github.com/microsoft/DirectXTex) | Compare the stored texture size with the resources allocated in graphics memory. |
| [Vulkan Loader](https://github.com/KhronosGroup/Vulkan-Loader) | [Vulkan Tools](https://github.com/KhronosGroup/Vulkan-Tools) | Check the system’s Vulkan devices against the device the application selects. |
| [Vulkan Samples](https://github.com/KhronosGroup/Vulkan-Samples) | [Vulkan Validation Layers](https://github.com/KhronosGroup/Vulkan-ValidationLayers) | Run validation on a minimal Vulkan feature example before moving to a larger scene. |
| [Zink](https://docs.mesa3d.org/drivers/zink.html) | [Mesa D3D12](https://docs.mesa3d.org/drivers/d3d12.html) | Choose a translation route based on whether the host offers Vulkan or Direct3D 12. |
| [KosmicKrisp](https://docs.mesa3d.org/drivers/kosmickrisp.html) | [Metal shader converter](https://developer.apple.com/metal/shader-converter/) | Distinguish translating the graphics API from converting compiled shaders to Metal libraries. |
| [Godot renderers](https://github.com/godotengine/godot-docs/blob/a272665d44635ec24da0d73835198b3273c58053/tutorials/rendering/renderers.rst) | [Godot Heightmap](https://github.com/Zylann/godot_heightmap_plugin) | Check terrain rendering in the intended Godot backend. |

## Parallel computing

| Start here | Pair with | Experiment |
|---|---|---|
| [oneTBB](https://github.com/uxlfoundation/oneTBB) | [Taskflow](https://github.com/taskflow/taskflow) | Compare independent CPU work with an explicit graph of dependent tasks. |
| [Taskflow](https://github.com/taskflow/taskflow) | [Concurrency Kit](https://github.com/concurrencykit/ck) | Check queue pressure at the handoff between frame preparation and encoding. |
| [WASI SDK](https://github.com/WebAssembly/wasi-sdk) | [WebAssembly SIMD](https://emscripten.org/docs/porting/simd.html) | Check a compiled image operation in a browser and in a standalone WebAssembly runtime. |
| [WebAssembly threads](https://emscripten.org/docs/porting/pthreads.html) | [OffscreenCanvas](https://developer.mozilla.org/en-US/docs/Web/API/OffscreenCanvas) | Check when a canvas worker is enough and when the simulation also needs shared memory. |
| [WebAssembly threads](https://emscripten.org/docs/porting/pthreads.html) | [WebAssembly SIMD](https://emscripten.org/docs/porting/simd.html) | Test multicore threading and vector operations independently in a WebAssembly workload. |

## Virtual machines

| Start here | Pair with | Experiment |
|---|---|---|
| [QEMU](https://github.com/qemu/qemu) | [UTM](https://github.com/utmapp/UTM) | Check QEMU-based emulation requirements on an Apple host. |
| [QEMU](https://github.com/qemu/qemu) | [virt-manager](https://github.com/virt-manager/virt-manager) | Pair a guest configuration with the emulator used to run it. |
| [virt-manager](https://github.com/virt-manager/virt-manager) | [VirGL](https://docs.mesa3d.org/drivers/virgl.html) | Record the guest display configuration and the active accelerated driver. |
| [Multipass](https://github.com/canonical/multipass) | [libnvidia-container](https://github.com/NVIDIA/libnvidia-container) | Compare dependency isolation in a guest operating system and a container using the host driver. |
| [libnvidia-container](https://github.com/NVIDIA/libnvidia-container) | [VFIO](https://www.kernel.org/doc/html/latest/driver-api/vfio.html) | Contrast a guest device assignment with container access to host graphics hardware. |
| [VirtualGL](https://github.com/VirtualGL/virtualgl) | [TurboVNC](https://github.com/TurboVNC/turbovnc) | Combine server OpenGL rendering with a remote display. |
| [VirtualGL](https://github.com/VirtualGL/virtualgl) | [Selkies](https://github.com/selkies-project/selkies) | Compare server rendering time with the time needed to deliver a remote desktop to a browser. |
| [VirGL](https://docs.mesa3d.org/drivers/virgl.html) | [Venus](https://docs.mesa3d.org/drivers/venus.html) | Check guest support for OpenGL and Vulkan independently. |
| [Venus](https://docs.mesa3d.org/drivers/venus.html) | [VFIO](https://www.kernel.org/doc/html/latest/driver-api/vfio.html) | Compare forwarding guest commands with assigning a device to a guest. |

## Textures & storage

| Start here | Pair with | Experiment |
|---|---|---|
| [OpenEXR](https://github.com/AcademySoftwareFoundation/openexr) | [OpenEXR tiled images](https://openexr.com/en/latest/TechnicalIntroduction.html) | Read the OpenEXR implementation alongside the tiled image specification. |
| [Open Shading Language](https://github.com/AcademySoftwareFoundation/OpenShadingLanguage) | [MaterialX](https://github.com/AcademySoftwareFoundation/MaterialX) | Compare a procedural shader with the material description exported to another application. |
| [LibRaw](https://github.com/LibRaw/LibRaw) | [Lensfun](https://github.com/lensfun/lensfun) | Check original camera image settings and lens correction before tracing a shot. |
| [OME-Zarr](https://github.com/ome-zarr-py/ome-zarr-py) | [Zarr](https://github.com/zarr-developers/zarr-python) | Match a multiresolution image layout with the chunking of its stored arrays. |
| [KTX Software](https://github.com/KhronosGroup/KTX-Software) | [KTX2Loader](https://threejs.org/docs/pages/KTX2Loader.html) | Inspect the compressed texture container before loading it in Three.js. |
| [ASTC Encoder](https://github.com/ARM-software/astc-encoder) | [KTX2Loader](https://threejs.org/docs/pages/KTX2Loader.html) | Check whether the target device supports a suitable compressed texture format. |
| [ASTC Encoder](https://github.com/ARM-software/astc-encoder) | [Compressonator](https://github.com/GPUOpen-Tools/compressonator) | Compare texture compression settings on the same fine lettering. |
| [DirectStorage](https://github.com/microsoft/DirectStorage) | [GPUDirect Storage](https://docs.nvidia.com/gpudirect-storage/overview-guide/index.html) | Compare the storage stack required for each fast asset transfer path. |
| [Origin private file system](https://developer.mozilla.org/en-US/docs/Web/API/File_System_API/Origin_private_file_system) | [Browser storage estimates](https://developer.mozilla.org/en-US/docs/Web/API/StorageManager/estimate) | Estimate the quota before filling a browser cache with rendered tiles. |
| [Unreal virtual texturing](https://dev.epicgames.com/documentation/en-us/unreal-engine/virtual-texturing-in-unreal-engine) | [OpenImageIO ImageCache](https://openimageio.readthedocs.io/en/latest/imagecache.html) | Compare virtual texture residency on screen with a bounded tile cache in an image library. |
| [Unreal virtual texturing](https://dev.epicgames.com/documentation/en-us/unreal-engine/virtual-texturing-in-unreal-engine) | [Unreal Movie Render Pipeline](https://dev.epicgames.com/documentation/en-us/unreal-engine/movie-render-pipeline-in-unreal-engine) | Check the first high-resolution output frame for virtual textures that have not yet streamed in. |
| [Unity Addressables](https://docs.unity3d.com/Manual/com.unity.addressables.html) | [Crest](https://github.com/wave-harmonic/crest) | Check that a streamed Unity water asset matches the target render pipeline. |
| [OpenImageIO ImageCache](https://openimageio.readthedocs.io/en/latest/imagecache.html) | [OpenEXR tiled images](https://openexr.com/en/latest/TechnicalIntroduction.html) | Match image tile sizes and resolution levels with the cache budget. |

## Geometry & materials

| Start here | Pair with | Experiment |
|---|---|---|
| [MaterialX](https://github.com/AcademySoftwareFoundation/MaterialX) | [Hydra](https://openusd.org/release/api/hd_page_front.html) | Check how separate rendering delegates interpret a shared material description. |
| [Alembic](https://github.com/alembic/alembic) | [Open RV](https://github.com/AcademySoftwareFoundation/OpenRV) | Inspect the rendered frames around the boundary of an animated geometry cache. |
| [TinyGLTF](https://github.com/syoyo/tinygltf) | [cgltf](https://github.com/jkuhlmann/cgltf) | Compare two native glTF readers on a single asset with several materials. |

## Browser rendering

| Start here | Pair with | Experiment |
|---|---|---|
| [Three.js Ray Tracing](https://github.com/ehtick/threejs-RayTracing) | [FLIP](https://github.com/NVlabs/flip) | Inspect visual changes as a browser ray tracer accumulates light samples. |
| [OffscreenCanvas](https://developer.mozilla.org/en-US/docs/Web/API/OffscreenCanvas) | [WebCodecs](https://developer.mozilla.org/en-US/docs/Web/API/WebCodecs_API) | Separate worker-side drawing from timestamped video encoding. |
| [WebGPURenderer](https://threejs.org/docs/pages/WebGPURenderer.html) | [Three Fluid FX](https://github.com/artcodev/three-fluid-fx) | Check a Three.js fluid effect in its WebGPU and WebGL paths. |
| [WebGPURenderer](https://threejs.org/docs/pages/WebGPURenderer.html) | [Waterfall](https://github.com/nikolai3d/waterfall) | Compare automatic graphics API selection with two separate fluid implementations. |
| [WebGPURenderer](https://threejs.org/docs/pages/WebGPURenderer.html) | [WebGPU Native Examples](https://github.com/samdauwe/webgpu-native-examples) | Compare native and browser access to WebGPU features. |

## Camera recovery

| Start here | Pair with | Experiment |
|---|---|---|
| [OpenSfM](https://github.com/OpenSfM/OpenSfM) | [OpenMVG](https://github.com/openMVG/openMVG) | Compare camera estimates from two reconstruction pipelines on the same images. |
| [OpenMVG](https://github.com/openMVG/openMVG) | [AliceVision](https://github.com/alicevision/AliceVision) | Check recovered cameras against an independent tracking method. |
| [OpenCV Contrib](https://github.com/opencv/opencv_contrib) | [Lensfun](https://github.com/lensfun/lensfun) | Test a tracking module before and after correcting lens distortion. |

## Terrain & maps

| Start here | Pair with | Experiment |
|---|---|---|
| [3D Tiles Tools](https://github.com/CesiumGS/3d-tiles-tools) | [PMTiles](https://github.com/protomaps/PMTiles) | Distinguish processing a 3D tileset from distributing a map archive. |
| [geotiff.js](https://github.com/geotiffjs/geotiff.js) | [Martini](https://github.com/mapbox/martini) | Use a window of elevation samples to build a terrain mesh at different resolutions. |
| [Potree](https://github.com/potree/potree) | [PotreeConverter](https://github.com/potree/PotreeConverter) | Compare converted point cloud detail with what the browser actually draws. |
| [DEM.Net](https://github.com/dem-net/DEM.Net) | [Martini](https://github.com/mapbox/martini) | Check a route’s elevation before choosing the error allowed in a simplified terrain mesh. |

## Physics & navigation

| Start here | Pair with | Experiment |
|---|---|---|
| [Jolt Physics JS](https://github.com/jrouwe/JoltPhysics.js) | [Ecctrl](https://github.com/pmndrs/ecctrl) | Compare browser physics packaging with controller behavior in a different physics library. |
| [Jolt Physics JS](https://github.com/jrouwe/JoltPhysics.js) | [Position Based Dynamics](https://github.com/InteractiveComputerGraphics/PositionBasedDynamics) | Compare deformable constraints with solid-body interactions in a browser scene. |
| [SPlisHSPlasH](https://github.com/InteractiveComputerGraphics/SPlisHSPlasH) | [Fluid WebGPU](https://github.com/dr-chunshui/fluid-webgpu) | Compare a particle fluid library with a WebGPU implementation. |
| [RVO2](https://github.com/snape/RVO2) | [Koota](https://github.com/pmndrs/koota) | Separate updates to crowd state from the work of avoiding contacts. |

## Water & sky

| Start here | Pair with | Experiment |
|---|---|---|
| [WebGPU Ocean • pratikv](https://github.com/pratikv/webgpu-ocean) | [Waterfall](https://github.com/nikolai3d/waterfall) | Study two material point water simulations with different presentations. |
| [Three Fluid FX](https://github.com/artcodev/three-fluid-fx) | [WebGPU Fluid Sim](https://github.com/jeroenwjb/webgpu-fluid-sim) | Compare two browser flow solvers with the same input motion. |
| [Fluid WebGPU](https://github.com/dr-chunshui/fluid-webgpu) | [Fluid • dli](https://github.com/dli/fluid) | Compare two implementations of particle and grid fluid simulation. |
| [Waterfall](https://github.com/nikolai3d/waterfall) | [Caustic Volume](https://github.com/ScottieFox/caustic-volume) | Separate the simulation of falling water from the light focused by a moving surface. |
| [Fluid Sim](https://github.com/SebLague/Fluid-Sim) | [Fluid • dli](https://github.com/dli/fluid) | Trace particle motion before evaluating the final water image. |
| [Sky Atmosphere](https://github.com/sebh/UnrealEngineSkyAtmosphere) | [Crest](https://github.com/wave-harmonic/crest) | Check the sky and water horizon together while the sun changes elevation. |

## Render farms & video

| Start here | Pair with | Experiment |
|---|---|---|
| [Open RV](https://github.com/AcademySoftwareFoundation/OpenRV) | [DSSIM](https://github.com/kornelski/dssim) | Use a visual frame review alongside a structural image comparison. |
| [Rez](https://github.com/AcademySoftwareFoundation/rez) | [Deadline Cloud Worker Agent](https://github.com/aws-deadline/deadline-cloud-worker-agent) | Record software versions when comparing the same render on different workers. |
| [Deadline Cloud for Blender](https://github.com/aws-deadline/deadline-cloud-for-blender) | [Flamenco](https://flamenco.blender.org/) | Compare a local Blender queue with the workflow for submitting a cloud job. |
| [Deadline Cloud for Blender](https://github.com/aws-deadline/deadline-cloud-for-blender) | [Deadline Cloud Worker Agent](https://github.com/aws-deadline/deadline-cloud-worker-agent) | Follow a Blender submission from a job description to a worker. |
| [PyFarm Agent](https://github.com/pyfarm/pyfarm-agent) | [Flamenco](https://flamenco.blender.org/) | Compare an older worker design with a current Blender queue. |
| [WebGL2Video](https://github.com/Avi130805/webgl2video) | [WebCodecs](https://developer.mozilla.org/en-US/docs/Web/API/WebCodecs_API) | Compare a frame-level encoder API with a browser animation export tool. |

## Quality & profiling

| Start here | Pair with | Experiment |
|---|---|---|
| [Vulkan Validation Layers](https://github.com/KhronosGroup/Vulkan-ValidationLayers) | [Vulkan Tools](https://github.com/KhronosGroup/Vulkan-Tools) | Check device capabilities and application errors as two different diagnostics. |
| [webgl-lint](https://github.com/greggman/webgl-lint) | [Tracy](https://github.com/wolfpld/tracy) | Resolve invalid calls before interpreting a performance trace. |
| [FLIP](https://github.com/NVlabs/flip) | [DSSIM](https://github.com/kornelski/dssim) | Compare a perceptual error image with a structural dissimilarity score. |

## Sound & controls

| Start here | Pair with | Experiment |
|---|---|---|
| [Steam Audio](https://github.com/ValveSoftware/steam-audio) | [OpenAL Soft](https://github.com/kcat/openal-soft) | Compare engine-integrated spatial audio with a lower-level moving source. |
| [Web Audio samples](https://github.com/GoogleChromeLabs/web-audio-samples) | [Web Audio API](https://github.com/WebAudio/web-audio-api) | Check an implemented browser audio example against the intended API behavior. |
| [Koota](https://github.com/pmndrs/koota) | [Ecctrl](https://github.com/pmndrs/ecctrl) | Measure controller updates independently from scene state and drawing. |
