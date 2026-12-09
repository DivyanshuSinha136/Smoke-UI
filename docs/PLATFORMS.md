# Platforms

## Linux — X11

`app/x11.kc` speaks the X11 protocol directly over the Unix socket (`/tmp/.X11-unix/X<n>`, filesystem and abstract namespace):

* authentication with `MIT-MAGIC-COOKIE-1` from `$XAUTHORITY` or `~/.Xauthority` (no cookie → empty auth, works with `Xvfb -ac`);
* `CreateWindow`, `CreateGC`, `MapWindow`, `PutImage` (ZPixmap, 24-bit depth, 32 bits per pixel, chunked to the server's maximum
  request size), `InternAtom`, `ChangeProperty` (`WM_NAME`, `_NET_WM_NAME`, `WM_CLASS`, `WM_PROTOCOLS`/`WM_DELETE_WINDOW`,
  `WM_NORMAL_HINTS` minimum size, `_NET_WM_ICON` with the Smoke UI icon), `GetKeyboardMapping`;
* events: key press (keysym → name / UTF-8 text, Shift and Caps Lock), button press / release, wheel (buttons 4 / 5), pointer
  motion, expose, configure (resize), `WM_DELETE_WINDOW`.

Requirements: a local X server (`$DISPLAY=:N`) — real X11, XWayland, or Xvfb for CI. Remote displays (`host:N`) and TCP are not supported.
Try it headless of a desktop: `Xvfb :99 -screen 0 1280x800x24 -ac & DISPLAY=:99 ./myapp`.

Verified here under Xvfb with input injected through the XTEST extension (clicks, typed text with Shift, Enter, slider clicks); see the README for exactly what was and was not exercised.

## Windows — Win32

`app/win32.kc` uses `user32.dll` / `gdi32.dll` via `extern fn`: `RegisterClassExA` with `DefWindowProcA` as the window procedure (so no
callback is needed), `CreateWindowExA`, a `PeekMessageA` loop translated into Smoke UI events (mouse, wheel, keys, `WM_CHAR` for text,
`SC_CLOSE`), client-area polling for resizes, `StretchDIBits` for presenting, `CreateIcon` for the window icon.

**Status: compile-checked (`kcs --target=windows`), not yet run on real Windows.** Everything above the backend — SVG engine, layout,
widgets, text, PNG export — is platform independent code that the tests exercise on Linux. If the Windows window misbehaves, the places
to look are `be_open` (class / style flags), `be_poll` (message handling) and `be_present` (DIB header).

## Frameless windows, translucency and window controls

| feature | Linux (X11) | Windows (Win32) |
|---|---|---|
| no OS decorations | `_MOTIF_WM_HINTS` (decorations = 0) | `WS_POPUP` window |
| move / resize | window manager does it (`_NET_WM_MOVERESIZE`); without a WM Smoke UI moves / resizes with `ConfigureWindow` | Smoke UI moves / resizes with `SetCapture` + `SetWindowPos` |
| minimize | `WM_CHANGE_STATE` (no WM: not possible) | `ShowWindow(SW_MINIMIZE)` |
| maximize / restore | `_NET_WM_STATE` maximized (no WM: fills the screen itself) | work-area fill with `SetWindowPos` (frameless) or `SW_MAXIMIZE` |
| rounded corners, opaque window | SHAPE extension | `SetWindowRgn` |
| translucent window | 32-bit ARGB visual (premultiplied) — shows through with a compositing manager | `WS_EX_LAYERED` + `UpdateLayeredWindow`, framebuffer is a DIB section |
| whole-window opacity | `_NET_WM_WINDOW_OPACITY` | layered-window constant alpha |
| cursors | cursor font (arrow, hand, I-beam, 8 resize cursors) | system cursors |

Tested on Linux against a bare X server (Xvfb: no window manager, no compositor): the manual path (drag, double-click maximize,
edge resize, buttons, close) and the SHAPE corners work. **Not tested:** a real window manager, a compositor (the ARGB window is
created and rendered but its see-through look was only verified in the headless alpha renderer), and everything on Windows
(compile-checked).

## GPU, vsync and smoothness

What runs where:

| stage | Linux | Windows |
|---|---|---|
| rasterization (paths, text, gradients, shadows) | CPU | CPU |
| presenting the frame | GPU (EGL / OpenGL) when a hardware driver exists, else **MIT-SHM** zero-copy, damaged rectangle only | **OpenGL texture + quad on the GPU** (vsync via `DwmFlush`) when a hardware driver exists, else GDI `StretchDIBits` |

**GPU on Linux.** Since 1.3 there is one: kcs 2.7 links dynamically, Smoke UI `dlopen`s `libEGL.so.1` and renders with OpenGL 3.3 / ES 3.0
(see [GPU.md](GPU.md)); without a hardware driver the MIT-SHM CPU path described above is used.

**Windows GPU presenter.** `wn_gl_init` creates an OpenGL context on the window, rejects Microsoft's software "GDI Generic" renderer
(so machines without a GPU driver keep using GDI) and uses `GL_TEXTURE_RECTANGLE` with integer coordinates only (no floats cross
the FFI boundary). `SMOKE_UI_GPU=0` disables it. It is compile-checked, **not run on real hardware**.

**Smoothness in the engine** (all platforms): 60 fps pacing, damage rectangles (the union of changed widgets and of where animations
ran in the previous frame), the cached background, and eased transitions for hover / press, toggles, values, the tab indicator and
scrolling. Diagnostics: `ui_present_path()`, `ui_gpu_name()`, `ui_frame_ms()`.

## Headless

`SMOKE_UI_HEADLESS=1` (or `ui_headless(true)`): no window is opened, `ui_run()` renders one frame and returns. Use `ui_screenshot`,
`ui_export_svg`, `ui_set_clock`, `ui_click`, `ui_type` for tests, documentation screenshots and CI.
