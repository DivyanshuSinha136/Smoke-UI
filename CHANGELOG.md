# Changelog

## 1.3.0 -- GPU rendering, text editing, more scripts, more SVG

Needs **kcs 2.7** (dynamically linked executables).

- **GPU renderer (OpenGL 3.3 / ES 3.0), written in KingCobra**: stencil-then-cover path fills, signed-distance rounded rectangles /
  strokes / shadows, gradients and hover tints in a fragment shader, 8x MSAA, EGL on Linux (libEGL loaded with `dlopen`, no link-time
  dependency on a driver), WGL on Windows.  Automatic **CPU fallback**: no libEGL / driver / OpenGL 3.3, a software-only renderer
  (llvmpipe, GDI Generic ...), a failed self-test or a lost context all leave the CPU rasterizer in charge.  `ui_gpu()`,
  `SMOKE_UI_GPU`, `ui_render_path()`, `ui_gpu_reason()`, `ui_gl_renderer()`; `-DSMOKE_UI_NO_GL` builds a static executable.
- **Text editing**: selection (Shift + arrows / Home / End, mouse drag, double-click word), Ctrl+A / C / X / V with the real system
  clipboard (X11 CLIPBOARD selection, Windows CF_UNICODETEXT), Ctrl+arrows / Backspace / Delete by word, **`ui_textarea`**
  (soft wrap, vertical scrolling, Up / Down / PageUp / PageDown, mouse wheel).  `ui_clipboard_set` / `ui_clipboard_text`.
- **Text**: Latin-1, Latin Extended-A, Vietnamese, Greek, Cyrillic, more punctuation / currency / arrows in Inter and DejaVu Sans Mono
  (binary-searched glyph table).
- **SVG**: `<use>` + `<symbol>` (viewBox scaling, nested use), gradients on `<path>`.
- **Remote X11**: `DISPLAY=host:N` / `tcp` over TCP (host names via `/etc/hosts`), MIT-SHM only locally.
- Fixed: `text_hit` returned a pixel width instead of a byte offset when rounding a click down; `ui_set_text` on an input left a stale caret.
- New: `examples/gpu_probe.kc`, `examples/live_probe.kc`, `SMOKE_UI_SHOT=file.png` (render one settled frame and exit), `ui_open()` / `ui_close()`;
  tests `tests/edit.kc`, `tests/gpu.kc` (skips without a display / GPU; `SMOKE_UI_GPU=force` runs it on llvmpipe).

## 1.2.0 -- frameless and translucent windows, custom window controls

- **Frameless windows** (`ui_frameless`): no OS title bar or border; the window can still be moved, resized from its edges,
  minimized, maximized and closed -- through your own controls.
- **Customizable title bar** (`ui_titlebar`): minimize (-), maximize / restore-down (rectangle, switches to the two-window glyph
  while maximized) and close (X). Five styles (`WS_SQUARE`, `WS_ROUND`, `WS_CIRCLE`, `WS_MAC` traffic lights, `WS_MINIMAL`), choose
  which controls appear (`WC_*`), colours, button size and radius, bar height, icon, title, centred title, transparent bar, a close
  callback that can veto closing. Dragging the bar moves the window, double click maximizes / restores, hover fills ease in.
- **Translucent windows** (`ui_transparent`, `ui_window_radius`, `ui_background_opacity`, `ui_window_opacity`): the rasterizer
  gained a premultiplied-ARGB mode (anti-aliased rounded corners, translucent background, RGBA PNG screenshots).
- **Cursors**: arrow / hand / text / eight resize cursors; resize edges on frameless windows.
- X11: `_MOTIF_WM_HINTS`, EWMH messages (`_NET_WM_MOVERESIZE`, `_NET_WM_STATE`, `WM_CHANGE_STATE`), a manual move / resize /
  maximize fallback when no window manager runs, SHAPE-cut rounded corners for opaque windows, a 32-bit ARGB visual for real
  translucency, `_NET_WM_WINDOW_OPACITY`. Windows: popup windows, layered windows (`UpdateLayeredWindow`), manual move / resize,
  work-area maximize, `SetWindowRgn` -- compile-checked only.
- Fixed: X11 startup could mis-read a reply when an event arrived first.
- 53 new checks (`tests/window.kc`); `examples/frameless.kc`.

## 1.1.0 -- smoother graphics, GPU presentation where the platform allows it

- **60 fps pacing** (was 30): `ui_max_fps` to change it.
- **Damage-rectangle rendering**: animation and transition frames redraw only the rectangles that changed (the cached
  background is blitted per rectangle); a busy window went from ~25 ms to ~5 ms per frame in measurements here.
- **Eased transitions**: hover / press shading, checkbox, radio and switch toggles, progress bars and rings, the tab indicator
  and mouse-wheel scrolling now animate instead of jumping.
- **Zero-copy presentation on Linux**: the framebuffer lives in System V shared memory and is shown with MIT-SHM
  (`ShmPutImage`) for just the damaged rectangle; automatic fallback to `PutImage`.
- **GPU presenter on Windows**: when a hardware OpenGL driver is present, frames are uploaded as a rectangle texture and drawn by
  the GPU, vsync'd with `DwmFlush` (`SMOKE_UI_GPU=0` forces GDI). Compile-checked only -- not run on Windows yet.
- `ui_present_path()`, `ui_gpu_name()`, `ui_frame_ms()` for diagnostics; stronger tests (transitions, damage, clipping).
- Rasterization itself is still on the CPU on every platform (see docs/PLATFORMS.md for why Linux cannot use a GPU API).

## 1.0.0

First release.

- **SVG engine**: parser, style resolution (presentation attributes, `style=""`, theme classes), SMIL (`animate`,
  `animateTransform`, easing splines, keyTimes, repeat, freeze) and a software rasterizer (anti-aliased fills and
  strokes, dashes, gradients, clipping, group opacity, drop shadows) -- all in KingCobra, no libc, no browser.
- **Native windows**: Linux over the X11 wire protocol (no Xlib), Windows through user32/gdi32. Headless mode
  (`SMOKE_UI_HEADLESS=1`) renders without any window; PNG screenshots and standalone animated SVG export.
- **Widgets**: vstack / hstack / zstack / grid / scroll / card / accordion / modal / toast, label (7 styles),
  icon, button (5 variants), icon button, checkbox, radio, switch, slider, progress (determinate + indeterminate),
  ring, spinner, text input, password input, tabs, select, badge, chip, avatar, bar / line / donut charts and a raw
  `ui_svg` widget for your own drawing.
- **Layout**: flex-style stacks with grow, align, justify, gap, padding, wrapped text, equal-column grids, scrolling.
- **Themes**: smoke (default), ash, midnight, ember; `ui_accent` recolours any of them.
- **Animation baseline**: 8 entrance presets with automatic stagger, 5 ambient loops, 5 replayable one-shots,
  animated charts, caret blink, indeterminate progress.
- **153 built-in icons** (24 grid, stroke style) and an embedded Inter / DejaVu Sans Mono font.
- Keyboard focus (Tab / Shift+Tab, Enter, Space, arrows), text editing (caret, UTF-8, Home / End / Delete), mouse
  wheel scrolling, drag sliders, timers, toasts.
- 214 automated checks (`kcs test`).
