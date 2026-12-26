# Render the same triangles with fewer repeated vertices

A shared index buffer made this CPU render faster and used more memory. On a shared Core i7-11700 running Mesa LLVMpipe, the original full grid took 1,399 to 1,588 ms per frame across two launch medians. One ordered-index run took 778 ms per frame. Its peak proportional memory rose to 550 MiB from a high of 455 MiB. Treat that single optimized launch as a reason to test the idea on another shot.

## The change

The image was 1920 × 1080 on 26 December 2026 UTC. A vertex grid of the same size connects each neighboring group of four samples with two triangles. The original shader worked out the corner again for every submitted vertex. The revised draw used 12,423,606 unsigned 32-bit indices, requiring 49,694,424 bytes, and reused vertices. Both draws used 4,141,202 triangles in the same order.

For a cell whose first vertex is `i` and whose row width is `w`, the ordered triangles are

```text
i, i + 1, i + w + 1
i, i + w + 1, i + w
```

## Why retain the order?

A strip version had a mean absolute error of only 0.015 levels per 8-bit RGB channel at frame 168. A single channel at an edge differed by 96. Changing the traversal can matter where overlapping fragments compete. The ordered version matched the full grid exactly on the first and last captured test frames.

A separate parity check compared uncompressed RGB hashes for the original, an ordered prototype and the integrated implementation. All nine sampled indices matched, including negative times and the end of a 720-frame loop. Frame 720 is the same phase as frame zero. This leaves unsampled frames untested. The strip result illustrates why a low mean error can be insufficient for strict parity.

[Measurements](../data/summary.csv) · [Nine sampled hashes per variant](../data/parity.json) · [Study index](README.md)
