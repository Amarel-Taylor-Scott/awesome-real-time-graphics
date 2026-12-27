# Does the camera rush through a turn?

On the example route, stepping uniformly through the curve parameter made the longest movement **7.825 times** the shortest. Sampling by approximate arc length reduced that ratio to **1.004** without moving either endpoint. The comparison measures map-plane travel between consecutive positions. It does not measure frame rate, screen-space speed under a zoom, or viewer preference.

## Try it

Download [index.html](index.html) as a file, then open it locally. Select **Two clocks** and scrub to frame 60. The gold marker follows the length table. The blue one takes equal parameter steps. Both reach the same destination. Change to **Follow** to see why the camera's position can diverge from a marker near an edge.

The seven views share one synthetic height field and one route. No account, installation, audio or network asset is needed for the viewer.

| View | What changes | What to check |
|---|---|---|
| Route | Length of the visible path | Is the destination clear before arrival? |
| Follow | Camera center and magnification | Does the overview retain context at the edge? |
| Relief | Vertex elevation and camera angle | The path is a visible overlay, including behind ridges. |
| Contours | Height of an isoline | Separate land area from the volume of the hill. |
| Light | Directional light | The field stays fixed as the shading changes. |
| Waterline | An elevation threshold | Low cells can be isolated. This is not a flood simulation. |
| Two clocks | How the route is sampled | Compare marker positions and exported coordinates. |

## Reproduce the numbers

The two schedules use the same cubic Bézier control points in map units. There are 240 positions, including both endpoints, and 239 straight-line steps. The length-based schedule locates each requested distance on a table with 4,096 divisions, then interpolates between neighboring parameters. The ratio is the largest step divided by the smallest. The coefficient of variation is the population standard deviation divided by the mean step.

Run the following from this directory with Python 3.11 or newer. The check uses the standard library. It verifies the viewer digest, repeats the calculations, and tests endpoint and straight-line controls.

```sh
python3 verify_motion.py
```

[Python reference](pace.py) · [Measurements](stats.csv) · [Browser evidence](evidence.json)

The straight-line control remains uniform under both rules. The curved route retains a small variation with the length table. Equal arc lengths need not have equal chord lengths, and a finite table also introduces approximation. This is a local numerical example, not a benchmark of a third-party renderer. The [Three.js Curve documentation](https://threejs.org/docs/pages/Curve.html) describes a related choice between ordinary and spaced points.

## Evidence A · 2026-12-27

The original demonstration in this directory was tested in a fresh headless Google Chrome 159.0.8154.113 profile using Canvas 2D with GPU acceleration disabled. The context was offline, service workers were blocked, caching was disabled, and requests other than the local HTML document were blocked. No extra request or script error was recorded.

- Size in bytes was 20,022. SHA-256 was `7bede605ece66b77b5be58c03cace49bd123a268af520a0ce124c56f61b3d76d`.
- For each mode, zero-based frames 0, 121 and 239 changed the drawing, with at least two distinct images. Seeking back to 121 returned the same canvas image.
- The play, pause, restart, 1,440 × 840 PNG download and 240-row CSV export were exercised. The maximum coordinate difference between the browser and Python for this run was below 0.0000001 map units.
- Checked at 1220 × 900 and 390 × 850. The small viewport fit without horizontal page scrolling. The browser run is a recorded observation. The Python check does not repeat it.

This example contains original geometry and code. It does not include downloaded maps, game assets, fonts or third-party video. No separate asset license is assumed. Keep the exact file and revision with any results.
