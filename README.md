<div align="center">

<img src="docs/assets/banner.svg" alt="Smoke UI — modern GUI applications in KingCobra" width="100%">

<br>

<img src="icon.png" width="96" alt="Smoke UI icon">

**Widgets become SVG. SVG becomes pixels. Everything animates.**

[<img src="docs/assets/i-rocket.svg" width="18" align="center"> Quick start](#quick-start) &nbsp;·&nbsp;
[<img src="docs/assets/i-widgets.svg" width="18" align="center"> Widgets](#widgets) &nbsp;·&nbsp;
[<img src="docs/assets/i-gpu.svg" width="18" align="center"> GPU](#gpu-rendering) &nbsp;·&nbsp;
[<img src="docs/assets/i-book.svg" width="18" align="center"> Docs](#documentation) &nbsp;·&nbsp;
[<img src="docs/assets/i-test.svg" width="18" align="center"> Tests](#tests)

<img src="docs/assets/divider.svg" width="100%" alt="">

</div>

Smoke UI is a complete GUI toolkit written in pure **KingCobra**. You build a tree of widgets with a small builder API; Smoke UI lays it out, turns it into **SVG** (every widget is SVG: shapes, text, icons, charts), animates it with **SMIL**, and draws it in a **real native window**, on the GPU when one is available and with its own software rasterizer otherwise.

No browser. No web server. No C libraries. No `std.*` modules.

<div align="center">
<img src="docs/screenshots/gallery-widgets.png" alt="Smoke UI widget gallery" width="88%">
</div>

<br>

| | |
|---|---|
| **Package** | `smoke_ui` &nbsp;·&nbsp; version **1.3.0** &nbsp;·&nbsp; requires **kcs 2.6.0** |
| **Engine** | SVG + SMIL scene graph driven from KingCobra (`.kc`) |
| **Rendering** | OpenGL 3.3 / ES 3.0 GPU renderer, automatic CPU fallback |
| **Platforms** | Linux (X11, Wayland via XWayland) · Windows (Win32) · headless anywhere |
| **Windows** | native, frameless, translucent, rounded, with your own window controls |
| **Structure** | modular: `core/` engine · `ui/` widgets · `app/` runtime · `gpu/` renderer |
| **Author** | Divyanshu Sinha · [divyanshu.sinha631@gmail.com](mailto:divyanshu.sinha631@gmail.com) · [@DivyanshuSinha136](https://github.com/DivyanshuSinha136) |
| **Licence** | MIT |

<img src="docs/assets/divider.svg" width="100%" alt="">

<img src="docs/assets/h-features.svg" width="100%" alt="Features">

<table>
<tr>
<td width="33%" valign="top">
<img src="docs/assets/i-svg.svg" width="28"><br><b>Everything is SVG</b><br>
Widgets, text, icons and charts all compile to one SVG scene. Export it as a standalone animated SVG with <code>ui_export_svg</code>.
</td>
<td width="33%" valign="top">
<img src="docs/assets/i-anim.svg" width="28"><br><b>SMIL animation</b><br>
Entrance presets, loops, one-shots and custom SMIL. Hover, toggles, tabs, progress and wheel scrolling ease instead of jumping. 60 fps.
</td>
<td width="33%" valign="top">
<img src="docs/assets/i-gpu.svg" width="28"><br><b>GPU + CPU fallback</b><br>
OpenGL renderer written in KingCobra, loaded with <code>dlopen</code>. If anything is missing, the CPU rasterizer takes over silently.
</td>
</tr>
<tr>
<td valign="top">
<img src="docs/assets/i-window.svg" width="28"><br><b>Frameless windows</b><br>
Translucent, rounded windows with a customizable title bar: five styles, your choice of buttons, drag, resize, maximize.
</td>
<td valign="top">
<img src="docs/assets/i-edit.svg" width="28"><br><b>Real text editing</b><br>
Selection, system clipboard, word-wise navigation and a multi-line <code>ui_textarea</code>. Greek, Cyrillic, Latin Extended and Vietnamese.
</td>
<td valign="top">
<img src="docs/assets/i-theme.svg" width="28"><br><b>Four themes</b><br>
Smoke, Ash, Midnight and Ember. Recolour the accent with one call. 153 built-in icons.
</td>
</tr>
</table>

<img src="docs/assets/divider.svg" width="100%" alt="">

<img src="docs/assets/h-install.svg" width="100%" alt="Install">

Smoke UI is a KingCobra package installed with **kcs**.

```sh
kcs install path/to/smoke_ui                              # from a local folder
kcs install github.com/DivyanshuSinha136/smoke_ui@1.3.0   # from GitHub
```

> [!NOTE]
> Smoke UI 1.3 needs **kcs 2.6.0** (dynamically linked executables). On Linux you also need an X server (`DISPLAY`); Wayland desktops work through XWayland. Headless mode needs nothing.

<img src="docs/assets/h-quickstart.svg" width="100%" alt="Quick start">

```kc
import "smoke_ui.kc";

fn on_click(w: int) { ui_toast("Hello from KingCobra!", TONE_OK, 2500); }

fn main() -> int {
    ui_init("Hello", 420, 260);                       // window title, width, height
    ui_heading("Hello, Smoke UI");
    ui_paragraph("Widgets become SVG, SVG becomes pixels, and everything animates.");
    let b = ui_button_icon("Say hello", "zap");
    ui_on_click(b, on_click);
    ui_run();                                         // opens the window, runs until it is closed
    return 0;
}
```

```sh
kcs hello.kc -O1 -o hello && ./hello
kcs --target=windows hello.kc -O1 -o hello.exe        # Windows build
```

> [!TIP]
> Always build with `-O1` (or `kcs build --release`). Unoptimized builds rasterize several times slower.

<img src="docs/assets/divider.svg" width="100%" alt="">

<img src="docs/assets/h-model.svg" width="100%" alt="The model in five minutes">

<table>
<tr><td width="48"><img src="docs/assets/i-layers.svg" width="28"></td><td><b>1. Build</b> the tree once. Containers (<code>ui_vstack</code>, <code>ui_hstack</code>, <code>ui_card</code>, <code>ui_grid</code>, <code>ui_scroll</code> ...) open a scope that <code>ui_end()</code> closes. Every widget created in between goes inside, and returns an <code>int</code> id.</td></tr>
<tr><td><img src="docs/assets/i-test.svg" width="28"></td><td><b>2. React</b> with callbacks: <code>ui_on_click(id, fn)</code> for buttons, <code>ui_on_change(id, fn)</code> for checkbox, switch, radio, slider, tabs, select and text input. A callback is <code>fn(w: int)</code>. Read state with <code>ui_text</code>, <code>ui_value</code>, <code>ui_checked</code>, <code>ui_selected</code>; change it with <code>ui_set_*</code> and the next frame shows it.</td></tr>
<tr><td><img src="docs/assets/i-widgets.svg" width="28"></td><td><b>3. Lay out</b> with stacks: <code>gap</code>, <code>ui_pad</code>, <code>ui_grow</code>, <code>ui_align</code>, <code>ui_justify</code>, <code>ui_size</code>. Rows split free space by <code>grow</code>; growing containers in a row become equal columns. Text wraps.</td></tr>
<tr><td><img src="docs/assets/i-code.svg" width="28"></td><td><b>4. Change the tree at run time</b> with <code>ui_begin(container)</code> + builders + <code>ui_end()</code>, <code>ui_remove(id)</code>, <code>ui_clear(id)</code>, <code>ui_set_visible(id, bool)</code>.</td></tr>
<tr><td><img src="docs/assets/i-anim.svg" width="28"></td><td><b>5. Animate</b>: every widget enters with a preset (<code>ui_enter</code>), can loop (<code>ui_loop</code>) or play a one-shot (<code>ui_play</code>). Charts, spinners, carets and progress bars animate by themselves. Write your own SMIL with <code>ui_svg(...)</code>.</td></tr>
</table>

```kc
ui_vstack(12);                                   // a column
    ui_hstack(8);
        let name = ui_input("Your name");        // grows to fill the row
        let go = ui_button_icon("Greet", "send"); ui_on_click(go, greet);
    ui_end();
    ui_card();
        ui_overline("Result");
        out = ui_display("...");  ui_tone(out, TONE_ACCENT);
    ui_end();
ui_end();
```

<img src="docs/assets/divider.svg" width="100%" alt="">

<img src="docs/assets/h-widgets.svg" width="100%" alt="Widgets">

| Group | Widgets |
|---|---|
| **Layout** | `ui_vstack` `ui_hstack` `ui_zstack` `ui_grid` `ui_scroll` `ui_card` `ui_spacer` `ui_divider` |
| **Text** | `ui_label` `ui_heading` `ui_title` `ui_caption` `ui_mono` `ui_overline` `ui_display` `ui_paragraph` |
| **Buttons** | `ui_button` `ui_button_icon` `ui_icon_button`, variants `B_PRIMARY` `B_SECONDARY` `B_GHOST` `B_DANGER` `B_SUCCESS` |
| **Input** | `ui_input` `ui_password` `ui_textarea` `ui_checkbox` `ui_radio` `ui_switch` `ui_slider` `ui_select` `ui_tabs` |
| **Feedback** | `ui_progress` (also indeterminate) `ui_ring` `ui_spinner` `ui_toast` `ui_modal` `ui_badge` `ui_chip` `ui_avatar` |
| **Structure** | `ui_accordion` `ui_modal` |
| **Data** | `ui_bars` `ui_lines` `ui_donut`: animated charts |
| **Drawing** | `ui_icon` (153 built-in icons) · `ui_svg` (your own SVG + SMIL) |

Browse every icon with `examples/gallery.kc` (Icons tab) or open `docs/icons.html`.

<div align="center">
<img src="docs/screenshots/gallery-charts.png" alt="Animated charts" width="70%">
</div>

<img src="docs/assets/divider.svg" width="100%" alt="">

<img src="docs/assets/h-window.svg" width="100%" alt="Frameless and translucent windows">

```kc
ui_init("My app", 900, 600);
ui_frameless(true);                 // no OS title bar or border
ui_transparent(true);               // per-pixel transparency
ui_window_radius(16);
ui_background_opacity(94);          // 100 = opaque background

let tb = ui_titlebar("My app");     // your own bar: minimize, maximize / restore, close
ui_titlebar_style(tb, WS_MAC);      // WS_SQUARE | WS_ROUND | WS_CIRCLE | WS_MAC | WS_MINIMAL
ui_titlebar_controls(tb, WC_MIN | WC_CLOSE);
ui_titlebar_colors(tb, 0x2f6f4a, 0xc0392b, -1);       // hover, close-hover, glyph (-1 = theme)
// widgets created from here on go into the body below the bar
```

Dragging the bar moves the window, a double click maximizes or restores, the edges resize, and the middle button switches to the "restore down" glyph while maximized. `ui_titlebar_on_close(tb, fn, true)` lets you ask "save changes?" before closing. Without the bar widget you can drive everything yourself: `ui_window_minimize()`, `ui_window_toggle_maximize()`, `ui_window_close()`, `ui_window_start_move()`, `ui_window_start_resize(edge)`.

<div align="center">
<img src="docs/screenshots/titlebar-styles.png" alt="Title bar styles" width="60%"><br><br>
<img src="docs/screenshots/frameless.png" alt="Frameless window" width="60%">
</div>

<sub>Translucent areas are shown over a checkerboard. Real translucency on Linux needs a compositing window manager; without one the window falls back to an opaque window with rounded corners cut by the X SHAPE extension. `ui_window_opacity(percent)` fades the whole window, compositor permitting.</sub>

<img src="docs/assets/divider.svg" width="100%" alt="">

<img src="docs/assets/h-themes.svg" width="100%" alt="Themes">

`ui_theme(THEME_SMOKE | THEME_ASH | THEME_MIDNIGHT | THEME_EMBER)` switches the whole UI. `ui_accent(0xRRGGBB)` recolours the accent. Per widget: `ui_tone`, `ui_color`, `ui_variant`, `ui_radius`.

| Ash | Midnight | Ember |
|:---:|:---:|:---:|
| <img src="docs/screenshots/gallery-ash.png" width="260"> | <img src="docs/screenshots/gallery-midnight.png" width="260"> | <img src="docs/screenshots/gallery-ember.png" width="260"> |

<img src="docs/assets/divider.svg" width="100%" alt="">

<img src="docs/assets/h-gpu.svg" width="100%" alt="GPU rendering">

If the machine has a **hardware OpenGL 3.3** (or OpenGL ES 3.0) driver, the whole scene is drawn by the GPU: paths by stencil-then-cover, rounded rectangles and shadows from signed-distance fields, gradients and hover tints in the fragment shader, 8x multisampled anti-aliasing, presented through EGL (Linux) or WGL (Windows).

There is **no C anywhere**. kcs 2.6.0 links the program dynamically, `dlopen`s `libEGL` at run time, and every OpenGL function is called through a function pointer. If libEGL, a driver, OpenGL 3.3 or a hardware renderer is missing, or the self-test fails, or the context is lost, Smoke UI keeps the **CPU rasterizer** (MIT-SHM on Linux, GL texture / GDI on Windows).

| Control | Effect |
|---|---|
| `SMOKE_UI_GPU=0` · `auto` · `force` | or `ui_gpu(GPU_OFF \| GPU_AUTO \| GPU_FORCE)`. `force` also accepts software GL such as Mesa llvmpipe |
| `ui_render_path()` | which renderer draws |
| `ui_gpu_reason()` | why the GPU is unused |
| `ui_present_path()` | how frames reach the screen |
| `ui_gpu_name()` · `ui_gl_renderer()` | the driver |
| `ui_frame_ms()` | recent frame cost |
| `-DSMOKE_UI_NO_GL` | compile the GPU code out for a fully static executable |

Animations run at **60 fps** with **damage-rectangle rendering**: only changed areas are redrawn and presented. Details in [docs/GPU.md](docs/GPU.md).

<div align="center">
<img src="docs/screenshots/editor_gpu.png" alt="GPU-rendered editor" width="80%">
</div>

<img src="docs/assets/divider.svg" width="100%" alt="">

<img src="docs/assets/h-headless.svg" width="100%" alt="Running without a window">

```sh
SMOKE_UI_HEADLESS=1 ./myapp          # ui_run() renders one frame and returns
```

```kc
ui_set_clock(2000);                  // freeze the animation clock at 2 s
ui_screenshot("shot.png");           // PNG of the current window
ui_export_svg("ui.svg");             // standalone animated SVG you can open in any browser
ui_click(button); ui_type("hello"); ui_press("Enter");   // drive the UI from tests
```

<img src="docs/assets/divider.svg" width="100%" alt="">

<img src="docs/assets/h-examples.svg" width="100%" alt="Examples">

| File | Shows |
|---|---|
| `examples/hello.kc` | the smallest program |
| `examples/counter.kc` | buttons, input, switch/theme, slider, toast, bounce animation |
| `examples/todo.kc` | dynamic rows, checkboxes, delete, scrolling, Enter-to-submit |
| `examples/dashboard.kc` | timers driving live rings, progress bars, line / bar / donut charts |
| `examples/animations.kc` | entrance presets, loops, one-shots, custom SMIL |
| `examples/frameless.kc` | frameless translucent window, every title bar style and option |
| `examples/editor.kc` | multi-line text editing |
| `examples/gallery.kc` | every widget, all themes, dialog, dropdown, icon browser |
| `examples/gpu_probe.kc` · `live_probe.kc` | report which renderer and present path are active |

<img src="docs/assets/h-tests.svg" width="100%" alt="Tests">

```sh
kcs test
```

Test programs cover core, rasterizer, SVG engine, layout, widgets, rendering, window chrome, text editing and the GPU. `tests/gpu.kc` skips without a display or GPU; run it on software GL with `SMOKE_UI_GPU=force`.

<img src="docs/assets/divider.svg" width="100%" alt="">

<img src="docs/assets/h-platforms.svg" width="100%" alt="Platform status">

> [!IMPORTANT]
> Please read this before shipping. Verification differs per platform.

| Platform | Status |
|---|---|
| **Linux / X11** | Developed and tested: real windows under Xvfb with real mouse and keyboard input via XTEST (clicks, typing, Enter, sliders, the to-do app), live animations, and the frameless controls (drag, double-click maximize, edge resize, buttons, SHAPE-cut corners) on a bare X server. Compositor translucency, window-manager messages (`_NET_WM_MOVERESIZE`, `_NET_WM_STATE`), mouse-wheel scrolling, window resizing and `_NET_WM_ICON` are implemented and unit-tested but not exercised against a real WM or compositor. |
| **Windows / Win32** | `app/win32.kc` compiles for `--target=windows` and follows the Win32 documentation, but **has not been run on a real Windows machine yet**. Renderer, layout, widgets and tests are platform independent. Windows GPU rendering is compile-checked only. Reports and fixes welcome. |
| **Headless** | Works everywhere kcs runs. |

See [docs/PLATFORMS.md](docs/PLATFORMS.md).

<img src="docs/assets/h-limits.svg" width="100%" alt="Known limits">

* **Complex scripts**: text that needs shaping or another direction (Devanagari, Arabic, Hebrew, Thai, CJK ...) draws as `?`. No IME / composition input, no bidirectional text.
* **SVG subset** ([docs/ARCHITECTURE.md](docs/ARCHITECTURE.md)): no masks, patterns, filters other than the built-in shadow, text-on-path, or `<clipPath>` shapes other than rectangles.
* **Clipboard**: plain text only. On X11, large pastes (INCR transfers) are ignored.
* **GPU**: needs OpenGL 3.3 / ES 3.0. Anti-aliasing is multisampling (up to 8x), so glyph edges differ slightly from the CPU's exact-area coverage.
* **Platforms**: native Wayland and macOS windows are not implemented.

<img src="docs/assets/divider.svg" width="100%" alt="">

<img src="docs/assets/h-docs.svg" width="100%" alt="Documentation">

| | Document | What is in it |
|---|---|---|
| <img src="docs/assets/i-book.svg" width="22"> | [docs/GUIDE.md](docs/GUIDE.md) | layout, events, focus, theming |
| <img src="docs/assets/i-code.svg" width="22"> | [docs/API.md](docs/API.md) | every public function |
| <img src="docs/assets/i-anim.svg" width="22"> | [docs/ANIMATION.md](docs/ANIMATION.md) | presets, loops, one-shots, custom SMIL |
| <img src="docs/assets/i-layers.svg" width="22"> | [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) | pipeline, modules, supported SVG subset, rasterizer |
| <img src="docs/assets/i-gpu.svg" width="22"> | [docs/GPU.md](docs/GPU.md) | how GPU rendering works without C, fallback rules |
| <img src="docs/assets/i-window.svg" width="22"> | [docs/PLATFORMS.md](docs/PLATFORMS.md) | X11 and Win32 backends |
| <img src="docs/assets/i-info.svg" width="22"> | [CHANGELOG.md](CHANGELOG.md) | release history |

<img src="docs/assets/h-layout.svg" width="100%" alt="Project layout">

```text
smoke_ui/
├── smoke_ui.kc        entry point: import "smoke_ui.kc";
├── kcs.toml           package manifest
├── core/              engine: SVG parser, SMIL, rasterizer, fonts, icons, PNG, themes
├── ui/                widget pool, layout, widget → SVG
├── app/               event loop, text editing, window backends (x11, win32)
├── gpu/               OpenGL renderer, EGL / WGL, GLSL shaders
├── examples/          runnable programs
├── tests/             test programs
├── tools/             generators for icons, fonts, shaders, API docs
├── docs/              guides, API reference, screenshots
└── assets/            icon.png / icon.jpg
```

```text
 your code ─► widgets ─► layout ─► SVG scene ─► scene_draw ─┬─► GPU (OpenGL) ─┐
                                                            └─► CPU raster ───┴─► window · PNG · SVG
```

<img src="docs/assets/divider.svg" width="100%" alt="">

<img src="docs/assets/h-license.svg" width="100%" alt="License and credits">

Smoke UI is released under the **MIT License**, © 2026 Divyanshu Sinha. See [LICENSE](LICENSE).

Embedded glyph outlines in `core/font_data.kc` come from **Inter** (SIL Open Font License 1.1, © The Inter Project Authors) and **DejaVu Sans Mono** (Bitstream Vera / DejaVu free licence). The icon artwork shipped in `assets/icon.jpg` is also used as the window icon.

<br>

<img src="docs/assets/footer.svg" width="100%" alt="Smoke UI footer">
