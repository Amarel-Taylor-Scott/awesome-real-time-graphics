# Camera recovery

[All systems](README.md) · [Workflows](workflows.md) · [Comparisons](comparisons.md)

| Project | What to try |
|---|---|
| [COLMAP](https://github.com/colmap/colmap) · [Read](https://github.com/colmap/colmap/blob/main/README.md) | Estimate camera positions and sparse structure from overlapping views. Inspect the tracks on stationary buildings separately from passing traffic. |
| [OpenSfM](https://github.com/OpenSfM/OpenSfM) · [Read](https://github.com/OpenSfM/OpenSfM/blob/master/README.md) | Study a maintained continuation of a structure-from-motion pipeline. Compare camera intrinsics and reprojection error along a continuous walk. |
| [OpenMVG](https://github.com/openMVG/openMVG) · [Read](https://github.com/openMVG/openMVG/blob/develop/README.md) | Compare explicit feature matching and camera reconstruction stages. Hold some landmarks out of the pose fit. |
| [AliceVision](https://github.com/alicevision/AliceVision) · [Read](https://github.com/alicevision/AliceVision/blob/develop/README.md) | Study camera tracking and photogrammetry. Check which views fail before running dense reconstruction. |
| [Meshroom](https://github.com/alicevision/Meshroom) · [Read](https://github.com/alicevision/Meshroom/blob/develop/README.md) | Inspect a node-based reconstruction graph. Cache source matching while varying meshing or texturing. |
| [OpenMVS](https://github.com/cdcseacave/openMVS) · [Read](https://github.com/cdcseacave/openMVS/blob/develop/README.md) | Take calibrated views into a multiview stereo pipeline. Compare surface completeness in textured stone and moving water. |
| [OpenCV](https://github.com/opencv/opencv) · [Read](https://github.com/opencv/opencv/blob/5.x/README.md) | Track stable image features on the CPU. Estimate poses and validate them with reprojections before importing a camera. |
| [OpenCV Contrib](https://github.com/opencv/opencv_contrib) · [Read](https://github.com/opencv/opencv_contrib/blob/5.x/README.md) | Find optional vision modules. Verify that a needed module exists in the actual runtime before designing a workflow around it. |
| [Gyroflow](https://github.com/gyroflow/gyroflow) · [Read](https://github.com/gyroflow/gyroflow/blob/master/README.md) | Use synchronized inertial data for stabilization. Keep the original walking motion if matching the shot is the objective. |
| [Lensfun](https://github.com/lensfun/lensfun) · [Read](https://github.com/lensfun/lensfun/blob/master/README.md) | Look up calibration data for a known lens. Check straight features at the frame edges after correction. |
| [Hierarchical Localization](https://github.com/cvg/Hierarchical-Localization) · [Read](https://github.com/cvg/Hierarchical-Localization/blob/master/README.md) | Study how a new frame is localized against a reference model. Keep evaluation views separate from the reference images. |
| [LightGlue](https://github.com/cvg/LightGlue) · [Read](https://github.com/cvg/LightGlue/blob/main/README.md) | A learned local-feature matcher. Compare correspondence quality with a conventional tracker on the same low-light frames using approved compute. |
| [Open3D](https://github.com/isl-org/Open3D) · [Read](https://github.com/isl-org/Open3D/blob/main/README.md) | Inspect, filter and align point clouds. Validate scale and axes against known objects before creating a mesh. |
| [OpenDroneMap](https://github.com/OpenDroneMap/ODM) · [Read](https://github.com/OpenDroneMap/ODM/blob/master/README.md) | Process overlapping aerial imagery into spatial products. Check control points and camera coverage before trusting distances. |
| [3D Gaussian Splatting](https://github.com/graphdeco-inria/gaussian-splatting) · [Read](https://github.com/graphdeco-inria/gaussian-splatting/blob/main/README.md) | Read the reference implementation for radiance fields represented by splats. Check project terms and view coverage before selecting a pipeline. |
| [GaussianSplats3D](https://github.com/mkkellogg/GaussianSplats3D) · [Read](https://github.com/mkkellogg/GaussianSplats3D/blob/main/README.md) | View splats in Three.js. Compare sort latency, memory and image holes during a lateral camera move. |
| [SuperSplat](https://github.com/playcanvas/supersplat) · [Read](https://github.com/playcanvas/supersplat/blob/main/README.md) | Inspect and trim a splat capture. Compare the same motion before and after removing outlying points. |
| [Spark](https://github.com/sparkjsdev/spark) · [Read](https://github.com/sparkjsdev/spark/blob/main/README.md) | Combine splats and ordinary Three.js objects. Test depth ordering and the interaction between an opaque foreground and the captured background. |
