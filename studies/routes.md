# Seven ways to render the same 1080p camera move

For a small studio estimating a delivery time, the backend that actually runs matters. The three RTX 3060 paths on this machine produced very different times. The range on Zink was wide enough to make a budget based on one run unreliable.

## Conditions

26 December 2026 UTC. One shared Linux workstation with a Core i7-11700 and RTX 3060. The same scene used six prepared textures, a 1920 × 1080 depth grid, 4,141,202 triangles and one temporal sample. The animation advanced by 1/24 second per draw from frame 168. This tests a rasterized replay with animated shading. A separate [Cycles test](cycles.md) measures the work needed for a full path-traced still.

Each path had three independent launches. We selected the median of the three launch medians. The range is the lowest to highest launch median. The CPU paths measured a total of 17 frames each, the hardware paths 90 each. The Mesa software worker setting was five where supported.

| Path | Median per frame | Launch median range | Peak process tree PSS | Mean RGB error |
|---|---:|---:|---:|---:|
| Native OpenGL on RTX 3060 | 6.46 ms | 6.37–6.49 ms | 196 MiB | Reference |
| Three.js through Chromium, ANGLE and NVIDIA Vulkan | 22.45 ms | 16.25–76.30 ms | 1,183 MiB | 0.731 |
| OpenGL through Zink and NVIDIA Vulkan | 75.69 ms | 73.62–507.21 ms | 301 MiB | 0.529 |
| OpenGL through Zink and CPU Lavapipe | 1,670.51 ms | 1,472.88–1,877.73 ms | 684 MiB | 0.679 |
| OpenGL through CPU LLVMpipe | 1,795.48 ms | 1,732.63–1,842.62 ms | 460 MiB | 0.679 |
| Chromium through ANGLE and CPU Lavapipe | 2,223.60 ms | 1,963.20–2,290.30 ms | 1,331 MiB | 0.679 |
| Chromium through ANGLE and CPU SwiftShader | 2,586.80 ms | 2,328.85–2,700.50 ms | 1,246 MiB | 0.622 |

## What the timer includes

All timings include frame readback. The native path reads RGB. The browser path also updates the interface and reads RGBA. Startup, texture upload, shader warm-up, PNG compression and video encoding are excluded. The timing differences therefore include more than graphics API translation. Background load varied. Peak proportional set size (PSS) is sampled across the process tree. It excludes a separate measurement of graphics memory.

The last column compares RGB values on frame 168 against the native OpenGL hardware image. The mean is under one 8-bit code value per channel for every path. Individual edges differed by as much as 174 values on SwiftShader. Inspect the moving image before accepting a small mean error.

[Raw timings by launch](../data/launches.json) · [Full summary](../data/summary.csv) · [Study index](README.md)
