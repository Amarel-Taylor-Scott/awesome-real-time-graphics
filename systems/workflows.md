# Start with a question

[Systems](README.md) · [Measured examples](../studies/README.md) · [Home](../README.md)

Choose an experiment small enough to repeat. The linked tools are alternatives or complementary stages. Test compatibility on your own target.

## Render with CPU cores

A software driver can be enough for an export. Confirm the active renderer and the picture before budgeting a film.

1. For existing OpenGL, start with LLVMpipe. For a Vulkan application, check Lavapipe. On Windows, a Direct3D application can request WARP.
1. For browser work, test the actual camera and its controls. Software WebGL support varies. Never lower browser protections for general browsing.
1. For a final still, try Cycles on CPU with a fixed sample cap. Compare render time, peak memory and noise on one representative frame.

[LLVMpipe](https://docs.mesa3d.org/drivers/llvmpipe.html) · [Lavapipe](https://docs.mesa3d.org/sourcetree.html) · [Windows WARP](https://learn.microsoft.com/en-us/windows/win32/direct3darticles/directx-warp) · [SwiftShader](https://github.com/google/swiftshader) · [Chromium software rendering](https://chromium.googlesource.com/chromium/src/+/main/docs/gpu/swiftshader.md) · [Cycles](https://github.com/blender/cycles) · [Open Image Denoise](https://github.com/RenderKit/oidn) · [FLIP](https://github.com/NVlabs/flip)

## Keep a three-dimensional viewer responsive

Separate interface work, simulation, texture upload and video encoding. Measure the slowest stage during a real interaction.

1. Check a WebGPU adapter and then a WebGL 2 path with the same camera. Feature coverage can differ even when both show a picture.
1. Move an independent canvas or simulation into a worker. A threaded WebAssembly build also needs suitable hosting and a fallback build.
1. During export, feed a bounded number of frames into the encoder. Check the finished container for timestamp gaps and missing sound.

[Three.js](https://github.com/mrdoob/three.js) · [WebGPURenderer](https://threejs.org/docs/pages/WebGPURenderer.html) · [OffscreenCanvas](https://developer.mozilla.org/en-US/docs/Web/API/OffscreenCanvas) · [WebAssembly threads](https://emscripten.org/docs/porting/pthreads.html) · [WebAssembly SIMD](https://emscripten.org/docs/porting/simd.html) · [WebCodecs](https://developer.mozilla.org/en-US/docs/Web/API/WebCodecs_API) · [Mediabunny](https://github.com/Vanilagy/mediabunny) · [Spector.js](https://github.com/BabylonJS/Spector.js) · [WebGPU Inspector](https://github.com/brendan-duncan/webgpu_inspector)

## Change graphics APIs

Start with the API the application calls and end with what the machine can run. Each translation has its own requirements.

1. For OpenGL ES on another graphics backend, examine ANGLE. For desktop OpenGL on Vulkan, check Zink and the required device extensions.
1. For Direct3D software on Linux, identify the version. DXVK targets versions 8 through 11. The Proton project uses vkd3d-proton for version 12.
1. On Apple hardware, distinguish Vulkan translation through KosmicKrisp from conversion of compiled shader code to a Metal library.

[ANGLE](https://github.com/google/angle) · [Zink](https://docs.mesa3d.org/drivers/zink.html) · [Mesa D3D12](https://docs.mesa3d.org/drivers/d3d12.html) · [DXVK](https://github.com/doitsujin/dxvk) · [vkd3d-proton](https://github.com/HansKristian-Work/vkd3d-proton) · [KosmicKrisp](https://docs.mesa3d.org/drivers/kosmickrisp.html) · [Metal shader converter](https://developer.apple.com/metal/shader-converter/) · [MoltenVK](https://github.com/KhronosGroup/MoltenVK) · [SPIRV-Cross](https://github.com/KhronosGroup/SPIRV-Cross) · [Dawn](https://github.com/google/dawn)

## Render on another machine

A guest display, direct device access and streaming a finished image solve different problems. Choose where the scene actually runs.

1. Check whether the guest needs OpenGL or Vulkan. Inspect VirGL and Venus separately. Record which device the guest can actually use.
1. Direct assignment needs a suitable host, device and isolation group. A container uses the host driver stack and has different requirements.
1. For an interactive client review, try server-side rendering and a streamed display. Compare latency with image quality on the receiving device.

[VirtIO GPU](https://www.qemu.org/docs/master/system/devices/virtio/virtio-gpu.html) · [VirGL](https://docs.mesa3d.org/drivers/virgl.html) · [Venus](https://docs.mesa3d.org/drivers/venus.html) · [VFIO](https://www.kernel.org/doc/html/latest/driver-api/vfio.html) · [libnvidia-container](https://github.com/NVIDIA/libnvidia-container) · [VirtualGL](https://github.com/VirtualGL/virtualgl) · [TurboVNC](https://github.com/TurboVNC/turbovnc) · [Selkies](https://github.com/selkies-project/selkies)

## Fit a scene into memory

Keep detailed source data on disk. Decode a small working set into RAM and upload the textures needed for the next view.

1. Make a multiresolution tile pyramid. Start at low detail, then replace tiles near the subject. Check seams at every change in detail.
1. Use a bounded memory cache and prefetch along the camera path. Log cold and warm reads separately and verify which bytes came from the drive.
1. Transcode to a supported GPU format before upload. Include mip levels in the memory budget and test legibility at the most distant view.

[OpenEXR](https://github.com/AcademySoftwareFoundation/openexr) · [OpenEXR tiled images](https://openexr.com/en/latest/TechnicalIntroduction.html) · [OpenImageIO](https://github.com/AcademySoftwareFoundation/OpenImageIO) · [OpenImageIO ImageCache](https://openimageio.readthedocs.io/en/latest/imagecache.html) · [KTX Software](https://github.com/KhronosGroup/KTX-Software) · [KTX2Loader](https://threejs.org/docs/pages/KTX2Loader.html) · [Basis Universal](https://github.com/BinomialLLC/basis_universal) · [Unreal virtual texturing](https://dev.epicgames.com/documentation/en-us/unreal-engine/virtual-texturing-in-unreal-engine) · [Unity Addressables](https://docs.unity3d.com/Manual/com.unity.addressables.html) · [Zstandard](https://github.com/meta/zstd)

## Stream geometry and simulation data

Storage increases the size of the working library. Transfer bandwidth and frame deadlines still determine what a viewer can show.

1. Group data by access pattern. A camera passing through mist needs a different shape of chunk from an editor that repeatedly scrubs a single frame.
1. On Windows, examine DirectStorage. A compatible NVIDIA storage stack can also use GPUDirect Storage. Measure time to first visible detail.
1. For a hosted browser editor, check the storage estimate and keep a replaceable working cache per origin. Preserve final work separately.

[Zarr](https://github.com/zarr-developers/zarr-python) · [OpenVDB](https://github.com/AcademySoftwareFoundation/openvdb) · [PMTiles](https://github.com/protomaps/PMTiles) · [DirectStorage](https://github.com/microsoft/DirectStorage) · [GPUDirect Storage](https://docs.nvidia.com/gpudirect-storage/overview-guide/index.html) · [Origin private file system](https://developer.mozilla.org/en-US/docs/Web/API/File_System_API/Origin_private_file_system) · [Browser storage estimates](https://developer.mozilla.org/en-US/docs/Web/API/StorageManager/estimate) · [Vulkan Memory Allocator](https://github.com/GPUOpen-LibrariesAndSDKs/VulkanMemoryAllocator) · [D3D12 Memory Allocator](https://github.com/GPUOpen-LibrariesAndSDKs/D3D12MemoryAllocator)

## Build a convincing road or valley

Start with camera-scale details near the ground and use progressively simpler meshes toward the horizon.

1. Verify units and elevation data first. Use a height field for the land and add separate geometry for overhangs, bridges and near rocks.
1. Measure the skyline error of each simplification. Reuse repeated meshes and watch for visible changes when a new tile arrives.
1. Use separate road contact geometry. Keep simulation steps fixed when rendering speed changes. Compare tire position and suspension on a known bump.

[geotiff.js](https://github.com/geotiffjs/geotiff.js) · [Martini](https://github.com/mapbox/martini) · [3D Tiles Renderer JS](https://github.com/NASA-AMMOS/3DTilesRendererJS) · [Potree](https://github.com/potree/potree) · [glTF Transform](https://github.com/donmccurdy/glTF-Transform) · [meshoptimizer](https://github.com/zeux/meshoptimizer) · [Three Mesh BVH](https://github.com/gkjohnson/three-mesh-bvh) · [Project Chrono](https://github.com/projectchrono/chrono) · [Rapier](https://github.com/dimforge/rapier) · [EZ-Tree](https://github.com/dgreenheck/ez-tree)

## Simulate a stream and its light

Spend physical simulation on collisions near the camera. Simpler flow fields can move distant spray at much lower cost.

1. Watch one rock in the stream. Compare moving particles with the reconstructed surface so simulation errors and shading errors stay separate.
1. For a shallow pool, animate the normal field and look for focused light on the bottom. For distant mist, test a two-dimensional flow field.
1. For the ocean horizon, split long waves from tiny ripples and check for visible repeating patterns during a moving shot.

[Waterfall](https://github.com/nikolai3d/waterfall) · [Three Fluid FX](https://github.com/artcodev/three-fluid-fx) · [WebGPU Fluid Sim](https://github.com/jeroenwjb/webgpu-fluid-sim) · [Caustic Volume](https://github.com/ScottieFox/caustic-volume) · [WebGPU Ocean • iodiot](https://github.com/iodiot/webgpu-ocean) · [Fluid WebGPU](https://github.com/dr-chunshui/fluid-webgpu) · [Sky Atmosphere](https://github.com/sebh/UnrealEngineSkyAtmosphere) · [Crest](https://github.com/wave-harmonic/crest) · [Precomputed Atmospheric Scattering](https://github.com/ebruneton/precomputed_atmospheric_scattering)

## Recover a camera from footage

Start with an authorized continuous shot and a fixed lens. Moving water, smoke and reflections are poor landmarks.

1. Use stationary buildings, boulders or railings. Reject cuts and solve camera motion with tracks spread across the frame.
1. A single view does not fix depth or absolute scale. Review parallax and reprojection error before turning a path into camera animation.
1. Rebuild original materials and geometry. Hold back different frames and compare those views after tuning the model.

[OpenCV](https://github.com/opencv/opencv) · [COLMAP](https://github.com/colmap/colmap) · [OpenMVG](https://github.com/openMVG/openMVG) · [Meshroom](https://github.com/alicevision/Meshroom) · [Gyroflow](https://github.com/gyroflow/gyroflow) · [Lensfun](https://github.com/lensfun/lensfun) · [Open3D](https://github.com/isl-org/Open3D) · [GaussianSplats3D](https://github.com/mkkellogg/GaussianSplats3D) · [Spark](https://github.com/sparkjsdev/spark)

## Render a long sequence in parts

Keep frame numbers, time, source revisions and random seeds deterministic so interrupted work can resume exactly.

1. Render a few short sections with overlaps. Check motion, exposure and effects on both sides of every join. Simulations may need prior state or cache files.
1. For independent frames, share work across available machines. Cap threads per job and leave memory for encoding. Compare the time for the full export.
1. Check frame count, cadence, peak sound level and the final edit. Inspect a moving section containing dim gradients or rain at delivery bitrate.

[OpenCue](https://github.com/AcademySoftwareFoundation/OpenCue) · [Flamenco](https://flamenco.blender.org/) · [Unreal Movie Render Pipeline](https://dev.epicgames.com/documentation/en-us/unreal-engine/movie-render-pipeline-in-unreal-engine) · [Cycles performance](https://github.com/blender/blender/blob/322b32c6356a3eb85a78b3a3d7151f6478610f55/source/blender/makesrna/intern/rna_scene.cc#L8183-L8189) · [OpenTimelineIO](https://github.com/AcademySoftwareFoundation/OpenTimelineIO) · [FFmpeg](https://github.com/FFmpeg/FFmpeg) · [VMAF](https://github.com/Netflix/vmaf) · [Open RV](https://github.com/AcademySoftwareFoundation/OpenRV)

## Improve a scene without hiding errors

Hold camera, lighting, sample count and seed constant while changing one decision. Compare a separate camera path before accepting a gain.

1. Time startup and warmed frames separately. Compare frame-time distributions, memory peaks and actual driver names across independent launches.
1. Inspect a difference image and depth coverage. A visually empty frame can appear to be a speedup. Keep a record of failed attempts.
1. Tune detail against independent reference crops. Reject a faster configuration if it produces missing geometry, shimmer or unstable physics.

[RenderDoc](https://github.com/baldurk/renderdoc) · [Spector.js](https://github.com/BabylonJS/Spector.js) · [WebGPU Inspector](https://github.com/brendan-duncan/webgpu_inspector) · [Tracy](https://github.com/wolfpld/tracy) · [Perfetto](https://github.com/google/perfetto) · [FLIP](https://github.com/NVlabs/flip) · [pixelmatch](https://github.com/mapbox/pixelmatch) · [DSSIM](https://github.com/kornelski/dssim) · [ISPC](https://github.com/ispc/ispc) · [oneTBB](https://github.com/uxlfoundation/oneTBB)

## Make audio follow the world

Keep sound tied to simulation time. Treat the listener position and the transition between indoor and outdoor acoustics as parts of the scene.

1. Start with original or authorized recordings. Place the listener on the camera and test a static source while crossing a doorway.
1. For a waterfall, balance the near splash against the distant roar. Keep the indoor and exterior layers continuous as the camera moves.
1. Test a recording at the intended frame rate. Confirm that pauses, loops and camera changes stay in sync with the exported sound.

[Tone.js](https://github.com/Tonejs/Tone.js) · [howler.js](https://github.com/goldfire/howler.js) · [Steam Audio](https://github.com/ValveSoftware/steam-audio) · [OpenAL Soft](https://github.com/kcat/openal-soft) · [Web Audio samples](https://github.com/GoogleChromeLabs/web-audio-samples) · [Web Audio API](https://github.com/WebAudio/web-audio-api) · [Camera Controls](https://github.com/yomotsu/camera-controls) · [Ecctrl](https://github.com/pmndrs/ecctrl)
