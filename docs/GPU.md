# GPU rendering

Smoke UI draws with the GPU when it can and with its software rasterizer when it cannot.  Both renderers walk the same SVG scene
(`core/svgdoc.kc`); only the last step differs, so a window looks the same either way (within multisampling differences).

## How it works without C

kcs 2.7 turns an executable that keeps `extern fn` imports into a dynamically linked program.  Smoke UI imports exactly two
functions, `dlopen` and `dlsym` (`libdl.so.2`).  At run time:

1. `gpu/egl.kc` opens `libEGL.so.1`, resolves the EGL entry points with `dlsym`, creates a context for the X11 window (desktop OpenGL 3.3
   core first, OpenGL ES 3.0 second; the EGL config is chosen by `EGL_NATIVE_VISUAL_ID` so it matches the window's visual).
2. `gpu/glapi.kc` fills ~65 function-pointer variables through `eglGetProcAddress`.  Calls go through typed function pointers
   (`var gl_BlitFramebuffer: fn(int, ... ) -> int`), so any argument count and `f32` arguments follow the C ABI.
3. `gpu/glr.kc` builds one shader program and a multisampled framebuffer object, runs a self-test (draw, read back, compare), and only
   then sets `gpu_on = 1`.

On Windows `gpu/wgl.kc` reuses the WGL context of `app/win32.kc` and loads functions with `wglGetProcAddress` (compile-checked, not run).

## What goes to the GPU

| primitive | how |
|---|---|
| every filled path (shapes, icons, glyphs, stroke outlines) | stencil-then-cover: triangle fans increment / decrement the stencil (non-zero winding), then a quad covers the bounding box |
| rounded rectangles (fill, stroke) | one quad, signed-distance coverage in the fragment shader |
| drop shadows | one quad, the CPU's falloff curve in the fragment shader |
| gradients (linear / radial, up to 8 stops), hover tints | fragment shader |
| anti-aliasing | multisampled framebuffer, resolved into the window (8x, `SMOKE_UI_MSAA=n` overrides) |
| rounded corners of translucent windows | four corner quads that scale the destination by the circle coverage |
| clip rectangles | scissor box |
| damage rectangles | scissor box on a persistent framebuffer object |

## Choosing

* default `GPU_AUTO`: the GPU if a **hardware** OpenGL 3.3 driver is found, else the CPU;
* `SMOKE_UI_GPU=0` / `ui_gpu(GPU_OFF)`: CPU only;
* `SMOKE_UI_GPU=force` / `ui_gpu(GPU_FORCE)`: also accept software OpenGL (Mesa llvmpipe) -- slower than the CPU rasterizer, useful for testing;
* `SMOKE_UI_VSYNC=0`: swap interval 0; `SMOKE_UI_GPU_DEBUG=1`: print shader errors.

`ui_render_path()` / `ui_gpu_reason()` report the outcome.  Typical reasons: *libEGL not found*, *eglInitialize failed*, *only a software
OpenGL renderer is available*, *GPU self-test failed*, *the OpenGL context was lost* (the loop then continues on the CPU).

## Static builds

`-DSMOKE_UI_NO_GL` compiles the GPU path out; with no imports left kcs writes a fully static executable again.  Without that flag the
executable needs glibc's `libdl.so.2` (present on every glibc system; not on musl).

## Testing here

`tests/gpu.kc` opens a window, draws the same scene with both renderers and requires fewer than 0.1 % of the pixels to differ visibly.
Run it under a (virtual) X server: `SMOKE_UI_GPU=force xvfb-run kcs test tests/gpu.kc`.  On a machine with no display or GPU it skips.
