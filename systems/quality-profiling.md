# Quality & profiling

[All systems](README.md) · [Workflows](workflows.md) · [Comparisons](comparisons.md)

| Project | What to try |
|---|---|
| [RenderDoc](https://github.com/baldurk/renderdoc) · [Read](https://github.com/baldurk/renderdoc/blob/v1.x/README.md) | Capture a frame from your own renderer. Inspect the draw that first loses the puddle reflection and its depth attachments. |
| [Vulkan Validation Layers](https://github.com/KhronosGroup/Vulkan-ValidationLayers) · [Read](https://github.com/KhronosGroup/Vulkan-ValidationLayers/blob/main/README.md) | Enable API checks during development. Fix synchronization and image layout errors before comparing driver performance. |
| [Vulkan Tools](https://github.com/KhronosGroup/Vulkan-Tools) · [Read](https://github.com/KhronosGroup/Vulkan-Tools/blob/main/README.md) | Check vulkaninfo for the selected device and supported features. Compare its name with the device your app actually opens. |
| [Spector.js](https://github.com/BabylonJS/Spector.js) · [Read](https://github.com/BabylonJS/Spector.js/blob/master/readme.md) | Inspect a WebGL frame in the browser. Count the passes, texture uploads and draws used by the reflected storefronts. |
| [WebGPU Inspector](https://github.com/brendan-duncan/webgpu_inspector) · [Read](https://github.com/brendan-duncan/webgpu_inspector/blob/main/README.md) | Review WebGPU command buffers, bind groups and shader resources. Check which texture the mist pass samples. |
| [webgl-lint](https://github.com/greggman/webgl-lint) · [Read](https://github.com/greggman/webgl-lint/blob/master/README.md) | Check invalid WebGL calls and unset uniforms during development. Remove the instrumentation before timing. |
| [stats.js](https://github.com/mrdoob/stats.js) · [Read](https://github.com/mrdoob/stats.js/blob/master/README.md) | Track frame time during a short camera move. Record a separate trace if a hitch occurs at the same bend. |
| [Tracy](https://github.com/wolfpld/tracy) · [Read](https://github.com/wolfpld/tracy/blob/master/README.md) | Mark terrain generation, command submission and readback. Compare CPU and GPU timelines to locate waits. |
| [Perfetto](https://github.com/google/perfetto) · [Read](https://github.com/google/perfetto/blob/main/README.md) | Correlate a frame hitch with decoding, scheduling and I/O. Query repeated gaps around the same street corner. |
| [FLIP](https://github.com/NVlabs/flip) · [Read](https://github.com/NVlabs/flip/blob/main/README.md) | Compare two aligned renders under fixed viewing conditions. Inspect perceptual differences on leaves, wires and bright reflections. |
| [VMAF](https://github.com/Netflix/vmaf) · [Read](https://github.com/Netflix/vmaf/blob/master/README.md) | Score the delivery encode against aligned, uncompressed frames. Inspect the lowest scoring sections for mist banding and lost rain. |
| [pixelmatch](https://github.com/mapbox/pixelmatch) · [Read](https://github.com/mapbox/pixelmatch/blob/main/README.md) | Compare two fixed browser frames. Mask the animated clock and mark changed pixels around the horizon. |
| [DSSIM](https://github.com/kornelski/dssim) · [Read](https://github.com/kornelski/dssim/blob/main/README.md) | Measure structural changes in matched images. Review the worst crops when tuning compressed normal maps. |
| [Lighthouse](https://github.com/GoogleChrome/lighthouse) · [Read](https://github.com/GoogleChrome/lighthouse/blob/main/readme.md) | Audit the delivery page for slow resources and accessibility problems. Measure the running scene separately. |
| [Mesa configuration](https://docs.mesa3d.org/envvars.html) | Review driver selection and diagnostic settings. Capture the renderer that actually opened and keep those settings local to the test process. |
