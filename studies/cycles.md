# Budget a complete still on a CPU

A 1920 × 1080 roadside scene took **116.47 seconds of process wall time** to produce a multilayer OpenEXR file with Blender Cycles on a Core i7-11700. Peak resident memory was 4,468,408 KiB, about 4.26 GiB. This was one observed run on a shared workstation on 26 December 2026 UTC.

## Conditions

| Setting | Observed value |
|---|---|
| Blender | 5.2.6 LTS |
| Engine | Cycles, five CPU threads |
| Scene | 3,495 objects and 418 mesh data blocks |
| Adaptive sampling | At most 12 samples, threshold 0.03 |
| Denoising | Open Image Denoise on the CPU |
| Open project | 2.22 seconds |
| Render and save | 113.86 seconds |
| Output file | 47,067,947 bytes |

The process clock includes startup and shutdown. Object count includes instances and says little about scene cost on its own. Keep resolution, sample count, light paths, visible geometry, output passes and denoising choices with any timing.

## Use the result

Before quoting a delivery time, measure a representative still with the intended passes and quality. Follow it with several difficult frames. Reusing color and depth for a small camera move is an alternative when newly exposed surfaces can be covered by extra views. [The replay timings](routes.md) exclude the cost of building those views.

[Measured settings, duration and file digest](../data/cycles.json) · [Study index](README.md)
