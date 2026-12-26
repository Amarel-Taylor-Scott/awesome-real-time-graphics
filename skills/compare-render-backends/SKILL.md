---
name: compare-render-backends
description: "Compare CPU and GPU rendering, native and translated graphics paths, virtualization or storage tradeoffs. Use for a software fallback, visual parity test, quality budget or reproducible render timing."
---

# Choose a renderer by measuring a real shot

Begin with a working frame. Name the requested quality and required features. On a machine without usable acceleration, try the native CPU path or a compatible software driver. A complex path-traced frame and a rasterized replay of its textures perform different work. Keep them in separate tables.

## Choose the comparison

| If the bottleneck is | Try | Check |
| --- | --- | --- |
| Ray tracing | Cycles CPU, Embree, Open Image Denoise | Sample cap, actual denoising device, noise around motion |
| WebGL 2 or OpenGL | ANGLE, LLVMpipe, Zink over a Vulkan driver | Real backend string, readback, missing depth or blank frames |
| Vulkan | A native driver and Lavapipe | Extensions, shader features, transfer time and format support |
| Memory pressure | Smaller tiles, compressed textures, indexed meshes | Peak memory, seams, vertex order and decoding cost |
| Slow storage | Read-ahead, a bounded tile cache or a proxy | Requested bytes, device reads and cold starts separately |
| Remote display | A virtual GPU or streamed frames | Hardware allocation, encode time, latency and reset recovery |

Use only authorized resources. Keep untrusted projects inside an isolated, disposable environment with no credentials or host mounts. Avoid weakening protections in a normal browser. Requesting a device does not establish which device ran. Record the renderer, adapter, driver, browser and feature limits from the running application.

## Measure one change

1. Lock the camera, scene, assets, simulation step, frame numbers, geometry, color transform, output dimensions and sample count. Use warm-up frames before timing. Include completed work and readback for a delivery pipeline. For a live application also time the end-to-end interactive path independently.
2. Repeat independent launches, alternating order. Record exact frame times and whether initialization, transfers, PNG, video encoding and IO were included. Sample the whole process tree when possible. RSS can double count shared pages. PSS shares these pages between processes. Neither measures dedicated VRAM.
3. Save a matched full-size RGB PNG before lossy encoding. Compare first, last, high-motion and wrap frames. Check both the driver log and the displayed result. Test a real input. A blank canvas or loading poster fails even with an error-free log.

## Recheck evidence

From this skill directory run Python 3.11+ with NumPy and Pillow. Set the allowed per-channel difference in 8-bit code values. The optional timing file is a JSON list, one object for each launch. Put measured frame durations in an array named frame_ms, and peak proportional memory in peak_pss_mib. Exclude warm-up runs.

```sh
python3 scripts/compare_frames.py reference.png candidate.png \
  --tolerance "$TOLERANCE" --timing launches.json --out report.json
```

The mean and 99th percentile use all channel errors. A pixel counts once if any channel exceeds tolerance. The median gives each launch one vote. The 95th percentile pools frames. These statistics describe the samples. Inspect fine edges and temporal stability even if the mean is low. Report resolution, trial counts, spread, CPU settings, memory and what changed on screen. Save failed paths with their exact symptoms.
