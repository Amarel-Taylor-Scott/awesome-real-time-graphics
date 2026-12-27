---
name: video-reference-to-threejs
description: "Analyze an authorized clip to estimate a moving camera, export a sparse relative reconstruction as glTF, inspect it offline in Three.js and use it as reference for an original scene. Use when a real shot should guide camera motion, composition or scale."
---

# Recover a camera move for an original Three.js scene

Start with an authorized local copy of one shot. Record its credit, source URL or private identifier, license or permission, exact offset and restrictions on output. Work locally with picture only. Do not publish the reference frames or audio. The output includes sparse sampled colors and provenance, so review before sharing it too.

## Measure

Use Python 3.11+, NumPy, OpenCV and FFmpeg with ffprobe on PATH. Choose an uncut, sharp, rectilinear shot with translation across stable features at several depths. Trim to a few seconds first. Correct lens distortion or rotation upstream. Estimate **horizontal** field of view in degrees and log the assumption. Use a private directory and run from this skill folder.

```sh
python3 scripts/measure.py "$VIDEO" motion --start "$IN_SECONDS" --seconds "$LENGTH" \
  --fov "$HFOV" --source "$REFERENCE" --credit "$CREDIT" --basis "$PERMISSION"
```

Supply a fresh output directory for each pass. Add --exclude mask.json to remove initial features on spray, trains, overlays, people or reflective glass. The mask is a JSON list of polygons, each a list of at least three [x,y] pairs from 0 to 1 with the origin at top left. This mask governs feature selection in the first image. Keep the assumptions and thresholds in the record. A copy of references/thresholds.json can be supplied with --config.

## Decide if this shot supports depth

Read measurement.json. Tracking uses optical flow in both directions. The solver checks planar motion, triangulated parallax and reprojection. It withholds part of the tracks for testing interior camera poses. Both endpoint images contribute to triangulation, so this check is specific to the sampled path.

- **tracking-lost** signals a break in the usable correspondences. Try a shorter continuous segment.
- **image-motion-only** preserves 2D motion. A locked shot, pure pan or moving water can be enough for motion study while yielding no useful depth.
- **pose-not-validated** means the interior path failed the checks. Look for cuts, zoom, poor masks and repeated geometry.
- **relative-3d** permits export. Report parallax, the number of landmarks, the withheld median and 90th percentile in pixels. Check sensitivity to focal length before assuming a surface is flat.

## Export and inspect

```sh
python3 scripts/export.py motion study --title "$TITLE" --three "$VENDOR"
```

Omit `--three` to write only camera.glb and projection.json. For the self-contained viewer, use files from one trusted [Three.js release](https://github.com/mrdoob/three.js/releases). Put these files together in the folder supplied to `--three`.

- Use `build/three.module.js` and `build/three.core.js` from the r188 npm package, or the matching `three.module.min.js` and `three.core.min.js` pair from an earlier build such as r180. Keep the original file names. The minified pair takes precedence when both pairs are present.
- Copy `examples/jsm/controls/OrbitControls.js` and the package's `LICENSE` into the same folder.

Open index.html in a WebGL 2 browser, play the camera, seek, inspect holes in orbit view and verify the orientation of a near and a far landmark. Run `python3 -m unittest discover -s tests` from this skill folder to check the import map with local fixtures. No npm install or network request is needed for the unit tests.

projection.json stores seconds, x, y, z and quaternion x, y, z, w in each camera row. The rig uses positive Y up and looks down negative Z at identity. Its scale is one camera baseline. Establish scale using a separately measured distance or state an explicit assumption. Place original surfaces, vegetation, light, water and objects in 3D. Compare camera height, visible horizon, occlusions, travel and time on unused frames. Keep estimated geometry separate from anything hand-modeled.
