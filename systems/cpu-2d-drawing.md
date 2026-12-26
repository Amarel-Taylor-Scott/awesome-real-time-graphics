# CPU & 2D drawing

[All systems](README.md) · [Workflows](workflows.md) · [Comparisons](comparisons.md)

| Project | What to try |
|---|---|
| [TinyRenderer](https://github.com/ssloy/tinyrenderer) · [Read](https://github.com/ssloy/tinyrenderer/blob/master/README.md) | Study how triangles become pixels in C++. Draw a tilted checkerboard and inspect the depth edge where two faces meet. |
| [SoftGLRender](https://github.com/keith2018/SoftGLRender) · [Read](https://github.com/keith2018/SoftGLRender/blob/main/README.md) | Compare software rasterization with a modern graphics pipeline. Use one moving light to spot changes in interpolation and shading. |
| [Software Rasterizer](https://github.com/nikolausrauch/software-rasterizer) · [Read](https://github.com/nikolausrauch/software-rasterizer/blob/master/README.md) | Follow a CPU implementation of an OpenGL-style pipeline. Inspect where perspective division and the depth test occur. |
| [stb](https://github.com/nothings/stb) · [Read](https://github.com/nothings/stb/blob/master/README.md) | Small C and C++ building blocks for images and fonts. Measure peak memory when decoding one atlas at a time. |
| [Graphics Gems](https://github.com/erich666/GraphicsGems) · [Read](https://github.com/erich666/GraphicsGems/blob/master/README.md) | A reference collection of geometry and imaging algorithms. Validate a ray intersection routine on grazing and parallel cases. |
| [SwiftShader](https://github.com/google/swiftshader) · [Read](https://github.com/google/swiftshader/blob/master/README.md) | A software implementation of Vulkan. For a trusted, isolated browser test, record the driver and inspect real motion. Read Chromium’s security warning before considering its explicit fallback. |
| [ANGLE](https://github.com/google/angle) · [Read](https://github.com/google/angle/blob/main/README.md) | Translate OpenGL ES calls to a supported backend. Compare Chromium’s Vulkan and SwiftShader output with a fixed browser version. |
| [Filament](https://github.com/google/filament) · [Read](https://github.com/google/filament/blob/main/README.md) | Real-time physically based rendering across several platforms. Compare rough metal and diffuse paint under the same environment. |
| [tiny-skia](https://github.com/linebender/tiny-skia) · [Read](https://github.com/linebender/tiny-skia/blob/main/README.md) | Rasterize vector paths on the CPU with Rust. Use it as a quiet fallback for title cards and masks. |
| [Vello](https://github.com/linebender/vello) · [Read](https://github.com/linebender/vello/blob/main/README.md) | Explore high-throughput vector drawing in Rust. Check whether many animated street signs cost more to tessellate or shade. |
| [Kurbo](https://github.com/linebender/kurbo) · [Read](https://github.com/linebender/kurbo/blob/main/README.md) | Work with Bézier curves and paths. Resample a drawn road at equal arc lengths to avoid camera speed changes. |
| [Blend2D](https://github.com/blend2d/blend2d) · [Read](https://github.com/blend2d/blend2d/blob/master/README.md) | JIT-compiled 2D vector drawing. Benchmark dynamic labels and route maps on an otherwise CPU-only video worker. |
| [ThorVG](https://github.com/thorvg/thorvg) · [Read](https://github.com/thorvg/thorvg/blob/main/README.md) | Draw scalable vector artwork and animation. Test a logo on transparent and dark backgrounds before compositing. |
| [SDL](https://github.com/libsdl-org/SDL) · [Read](https://github.com/libsdl-org/SDL/blob/main/README.md) | Cross-platform windows, audio and controller input. Separate simulation updates from the rate at which the display presents frames. |
| [LLVMpipe](https://docs.mesa3d.org/drivers/llvmpipe.html) | Use Mesa’s multithreaded OpenGL CPU driver. Check thread count and renderer identity. Compare a full frame, including depth, with a trusted reference. |
| [Lavapipe](https://docs.mesa3d.org/sourcetree.html) | Mesa’s software Vulkan implementation uses LLVMpipe. A Vulkan device string can mention LLVMpipe even when the application is using Vulkan through Lavapipe. |
| [Windows WARP](https://learn.microsoft.com/en-us/windows/win32/direct3darticles/directx-warp) | Microsoft’s software Direct3D renderer. Compare a Windows preview with a hardware run on the same scene. |
| [Softpipe](https://docs.mesa3d.org/systems.html) | A software reference driver worth checking for compatibility. In one test, a valid program returned an incomplete picture. Check geometry coverage before timing. |
| [Skia](https://skia.org/docs/) | Draw the same 2D paths and text on raster and GPU surfaces. Inspect transparent edges at delivery size. |
| [Chromium software rendering](https://chromium.googlesource.com/chromium/src/+/main/docs/gpu/swiftshader.md) | Check Chromium’s current SwiftShader policy. The explicit unsafe software fallback weakens security. Keep it confined to isolated tests of trusted local work. |
