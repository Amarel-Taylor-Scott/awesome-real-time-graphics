# A renderer that reported success while losing the road

**An error-free frame still needs a visual check.** A 640 × 360 render of an original rainy street lost the storefront, road surface and most of the foreground. The sky, mist and lamp glow kept moving. Automated checks for a nonempty image or a changing frame would both have missed the failure.

| Mesa Softpipe, original | Mesa Softpipe, ordered indices |
|---|---|
| ![The road and shop did not appear](images/soft.png) | ![The street and lit kitchen appear](images/fallback-check.png) |

[Open the native GPU reference at 640 × 360](images/small-gpu.png)

## What changed

The original vertex shader derived its position from the sequence of submitted vertices. The alternative looked up a shared vertex for each corner and preserved the triangle order. Both paths submitted 458,802 triangles. Neither draw reported an OpenGL error. The test identifies a successful workaround. It leaves the internal reason for the failure unresolved.

| Test on 26 December 2026 UTC | Mean absolute RGB error | Largest channel error | Median time per frame |
|---|---:|---:|---:|
| Softpipe, 640 × 360, original | 38.587 | 188 | 10.20 s |
| Softpipe, 640 × 360, ordered | 0.677 | 99 | 25.01 s |
| Softpipe, 1920 × 1080, ordered | 0.621 | 108 | 232.99 s |

Each timing summarizes two measured draws after warm-up. Errors use frame 168 against a native RTX 3060 reference at the same resolution, with each RGB channel in the range 0 to 255. All measurements came from the same shared workstation. The quick incorrect result must be excluded from speed comparisons.

## Use on another project

Choose a frame with thin lines, a near object, sky and a large occlusion. Compare more than average brightness. Check at least one region in each depth layer. Here, the large orange sign on the right is a better diagnostic than the full-frame average.

[Measurements and image digests](../data/softpipe.json) · [Shared-vertex test](mesh.md) · [Study index](README.md)
