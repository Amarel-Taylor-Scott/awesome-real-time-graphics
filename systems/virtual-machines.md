# Virtual machines

[All systems](README.md) · [Workflows](workflows.md) · [Comparisons](comparisons.md)

| Project | What to try |
|---|---|
| [QEMU](https://github.com/qemu/qemu) · [Read](https://github.com/qemu/qemu/blob/master/README.rst) | Compare a software guest with an accelerated guest. Check the renderer reported inside each VM before trusting a performance result. |
| [virt-manager](https://github.com/virt-manager/virt-manager) · [Read](https://github.com/virt-manager/virt-manager/blob/main/README.md) | Inspect a libvirt guest’s display and graphics configuration. Record guest driver and host capability together. |
| [UTM](https://github.com/utmapp/UTM) · [Read](https://github.com/utmapp/UTM/blob/main/README.md) | Explore emulation and virtualization on Apple systems. Check the actual guest graphics features before selecting a workload. |
| [Multipass](https://github.com/canonical/multipass) · [Read](https://github.com/canonical/multipass/blob/main/README.md) | Use an isolated Ubuntu environment for a reproducible CPU job. Verify renderer availability inside the guest. |
| [libnvidia-container](https://github.com/NVIDIA/libnvidia-container) · [Read](https://github.com/NVIDIA/libnvidia-container/blob/main/README.md) | Expose the host’s NVIDIA facilities to a compatible Linux container. Test a small graphics context and inspect its renderer identity. |
| [VirtualGL](https://github.com/VirtualGL/virtualgl) · [Read](https://virtualgl.org/About/Introduction) | Render OpenGL on a graphics server and transport the image to a remote session. Measure drawing, encoding and network latency separately. |
| [TurboVNC](https://github.com/TurboVNC/turbovnc) · [Read](https://github.com/TurboVNC/turbovnc/blob/main/README.md) | Compare interactive inspection over a remote desktop with a locally saved, lossless proof frame. |
| [Selkies](https://github.com/selkies-project/selkies) · [Read](https://github.com/selkies-project/selkies/blob/main/README.md) | View a Linux desktop through a browser. Measure streaming delay independently from the time spent rendering the scene. |
| [VirGL](https://docs.mesa3d.org/drivers/virgl.html) | Use OpenGL acceleration in a virtual guest. Record the driver seen by the guest and the renderer on the host. |
| [Venus](https://docs.mesa3d.org/drivers/venus.html) | Transport Vulkan commands between a guest and a host renderer. Check guest kernel and host driver requirements together. |
| [VirtIO GPU](https://www.qemu.org/docs/master/system/devices/virtio/virtio-gpu.html) | Distinguish basic virtual display output from acceleration for OpenGL or Vulkan. Test the API the guest application will open. |
| [VFIO](https://www.kernel.org/doc/html/latest/driver-api/vfio.html) | Study hardware assignment under Linux. Device groups and isolation can limit which devices can be assigned independently. |
