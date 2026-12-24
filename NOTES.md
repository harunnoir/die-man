# First error we got.
1. Getting this error is because of a missing library it's not because of the project itself cause mlx is in need for 
```sh
$ make run
uv run python pac-man.py config.json
Mlx - Vk: fffffffd - vkEnumPhysDevices
Mlx init: Can't initialize gpu
error: cannot start MLX (display or Vulkan driver)
make: *** [Makefile:16: run] Error 1 
 
 ``` 


## More explanation
> That error isn't coming from your code or from make — it's MLX itself failing to find a usable Vulkan GPU.
> What's happening, step by step:
> 1. make run starts pac-man.py, which calls Canvas() → mlx_init().
> 2. mlx_init() in the bundled libmlx.so (MLX 2.2, the Vulkan-based version) calls vkEnumeratePhysicalDevices.
> 3. That returns fffffffd = -3 = VK_ERROR_INITIALIZATION_FAILED, so MLX prints Mlx init: Can't initialize gpu and returns NULL.
> 4. Your Canvas.__init__ then raises RuntimeError("cannot start MLX (display or Vulkan driver)"), which pac-man.py prints.
> Why vkEnumeratePhysicalDevices fails:
> Your machine has an Intel i915 GPU, but the only Vulkan driver (ICD) installed is virtio:
> $ ls /usr/share/vulkan/icd.d/
> virtio_icd.i686.json  virtio_icd.x86_64.json
> Running with VK_LOADER_DEBUG=all confirms it:
> Loading ICD /usr/lib64/libvulkan_virtio.so
> ERROR: setup_loader_term_phys_devs: Failed to detect any valid GPUs in the current config
> The virtio driver only works with a virtio-gpu device (QEMU/VM), so it finds no GPU here. You have Mesa's OpenGL drivers (mesa-dri / iris_dri.so), but no Vulkan ICD for Intel — on Void Linux the Vulkan drivers are separate packages (mesa-vulkan-intel, mesa-vulkan-lavapipe, etc., while mesa ships the OpenGL/DRI part).
> Fix (install an Intel Vulkan driver):
> sudo xbps-install -S mesa-vulkan-intel
> Or, if you want a CPU/software fallback that works on any machine (slower, but good e.g. over SSH or on machines without a supported GPU):
> sudo xbps-install -S mesa-vulkan-lavapipe
> After installing, /usr/share/vulkan/icd.d/ will contain intel_icd.x86_64.json (or lvp_icd.x86_64.json), vkEnumeratePhysicalDevices will find a device, and make run should open the window. You can verify independently with vulkaninfo --summary if you install Vulkan-Tools.
> Note that MLX 2.2 creates its window via XCB (vkCreateXcbSurfaceKHR, libxcb.so.1 is linked), so it goes through X11/XWayland — your DISPLAY=:0 is already set, which is why you got past the display check to the Vulkan failure.
