# Parallel computing

[All systems](README.md) · [Workflows](workflows.md) · [Comparisons](comparisons.md)

| Project | What to try |
|---|---|
| [ISPC](https://github.com/ispc/ispc) · [Read](https://github.com/ispc/ispc/blob/main/README.md) | Map repeated CPU work to SIMD lanes. Compare a particle update against a scalar implementation on identical inputs. |
| [oneTBB](https://github.com/uxlfoundation/oneTBB) · [Read](https://github.com/uxlfoundation/oneTBB/blob/master/README.md) | Partition independent tasks across CPU workers. Measure throughput and latency as the task grain size changes. |
| [PoCL](https://github.com/pocl/pocl) · [Read](https://github.com/pocl/pocl/blob/main/README.md) | Use an OpenCL implementation with a CPU device. Validate each kernel’s numeric output before comparing throughput. |
| [Halide](https://github.com/halide/Halide) · [Read](https://github.com/halide/Halide/blob/main/README.md) | Separate an image operation from its execution schedule. Test tiled, parallel and vectorized versions of the same blur. |
| [Highway](https://github.com/google/highway) · [Read](https://github.com/google/highway/blob/master/README.md) | Write portable C++ SIMD operations. Time pixel conversions separately from the disk read and video encoding. |
| [Taskflow](https://github.com/taskflow/taskflow) · [Read](https://github.com/taskflow/taskflow/blob/master/README.md) | Express dependencies between CPU tasks. Overlap decoding, rendering and compression with bounded queues. |
| [Concurrency Kit](https://github.com/concurrencykit/ck) · [Read](https://github.com/concurrencykit/ck/blob/master/README.md) | Low-level C concurrency primitives. Check how a producer and a consumer behave when the encoder falls behind. |
| [Emscripten](https://github.com/emscripten-core/emscripten) · [Read](https://github.com/emscripten-core/emscripten/blob/main/README.md) | Compile a C or C++ simulation to WebAssembly. Test the generated page with the network disabled and log every resource request. |
| [Binaryen](https://github.com/WebAssembly/binaryen) · [Read](https://github.com/WebAssembly/binaryen/blob/main/README.md) | Analyze and optimize WebAssembly. Compare binary size and startup against an unoptimized build. |
| [WASI SDK](https://github.com/WebAssembly/wasi-sdk) · [Read](https://github.com/WebAssembly/wasi-sdk/blob/main/README.md) | Build portable command-line WebAssembly modules. Check the target runtime’s file and graphics interfaces separately. |
| [Numba](https://github.com/numba/numba) · [Read](https://github.com/numba/numba/blob/main/README.rst) | Compile numeric Python loops. Report first-call compilation and repeated geometry updates as separate timings. |
| [Kokkos](https://github.com/kokkos/kokkos) · [Read](https://github.com/kokkos/kokkos/blob/develop/README.md) | Study performance portability in C++. Choose execution and memory spaces explicitly for simulation buffers. |
| [AdaptiveCpp](https://github.com/AdaptiveCpp/AdaptiveCpp) · [Read](https://github.com/AdaptiveCpp/AdaptiveCpp/blob/develop/README.md) | Compare heterogeneous C++ and SYCL execution targets. Budget for data movement as well as kernel time. |
| [Intel LLVM](https://github.com/intel/llvm) · [Read](https://github.com/intel/llvm/blob/sycl/README.md) | Explore the DPC++ and OpenMP offload toolchains. Validate device selection with a small reduction first. |
| [WebAssembly threads](https://emscripten.org/docs/porting/pthreads.html) | Configure isolation headers for shared browser memory. Keep a separately built single-threaded fallback for sites without that support. |
| [WebAssembly SIMD](https://emscripten.org/docs/porting/simd.html) | Vectorize image filters or particle updates with 128-bit SIMD. Compare a scalar baseline and inspect output differences. |
