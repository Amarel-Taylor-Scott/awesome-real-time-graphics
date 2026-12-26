# One waterfall, two local browser exports

The [upstream waterfall project at the reviewed revision](https://github.com/nikolai3d/waterfall/tree/187e996c021483efb3128025a2107c3e93643668) is a multi-file reference. This study packaged a local copy into standalone HTML and made a separate reduced edition. The results apply to those two local builds.

On 26 December 2026 UTC each file was opened separately in an isolated instance of Chromium 151.0.7922.34. The cache was disabled and other requests were blocked. Both tests recorded zero extra requests and zero script errors. The file hashes and reported driver strings are in the [test record](../data/waterfall.json).

| Build | File size | Canvas | Particles | Observed interaction |
| --- | ---: | ---: | ---: | --- |
| WebGPU | 290,545 bytes | 1280 × 720 | 147,456 | Water moved through a rocky basin. Pause, camera drag, particle view and resume worked. |
| Reduced WebGL 2 | 293,000 bytes | 896 × 504 | 16,384 | Pause, settings and particle view worked with Mesa software Vulkan through ANGLE. Motion was slow. |

The second test hid hardware graphics devices and used CPU rendering. A lower particle count can make a simulation easier to run even while the HTML is slightly larger. Both the workload and the graphics path changed. The rendering speed difference cannot be attributed to one factor. The WebGL driver also reported readback stalls during the CPU test.

A sensible fallback should show its resolution, active renderer and simulation budget. For a workshop, test the controls in advance. A machine that can display the scene may still be too slow for a live demonstration.

[More single-file worlds](../worlds/README.md) · [Study index](README.md)
