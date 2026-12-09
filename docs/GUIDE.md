# Smoke UI guide

## Lifecycle

```kc
ui_init("Title", 900, 640);   // allocates the widget pool, the root column, the framebuffer
... build widgets, set callbacks ...
ui_run();                     // opens the window and loops until it is closed (or ui_quit())
```

`ui_init` creates a root vertical stack (padding 20, gap 12) and makes it the current container. `ui_run` returns when the window is
closed; with `SMOKE_UI_HEADLESS=1` (or `ui_headless(true)`) it renders one frame and returns immediately.

## Building the tree

Containers push themselves, `ui_end()` pops:

```kc
ui_hstack(10);              // gap 10
    ui_icon("smoke", 26);
    ui_title("Settings");
    ui_spacer();            // pushes what follows to the right
    ui_switch("Dark", true);
ui_end();
```

* Every builder returns the widget id. Setters take the id: `ui_pad(id, 16)`, `ui_size(id, 200, 40)`, `ui_grow(id, 1)`.
* `ui_last()` is the id of the most recently created widget (handy right after a container opens: `ui_vstack(8); ui_grow(ui_last(), 1);`).
* Strings you pass are copied. Raw SVG given to `ui_svg` is **not** escaped (it is your markup).
* To add widgets later, open a scope on an existing container: `ui_begin(list); ui_label("new row"); ui_end();`.
* Ids are never reused; the pool holds 8192 widgets per run. `ui_remove(id)` / `ui_clear(id)` free the strings.

## Layout rules

| property | meaning |
|---|---|
| `ui_vstack(gap)` / `ui_hstack(gap)` | flow top-to-bottom / left-to-right with `gap` between children |
| `ui_pad(id, p)` / `ui_pad4(id, t, r, b, l)` | inner padding of a container |
| `ui_grow(id, g)` | share of the free space along the parent's main axis. Growing **containers** in a row start from 0 and split the row equally (by weight) |
| `ui_size(id, w, h)` / `ui_width` / `ui_height` | fixed size (0 = natural) |
| `ui_align(container, ALIGN_*)` | cross-axis placement of children: `ALIGN_STRETCH` (default in a vstack: block widgets fill the width, buttons keep their size), `ALIGN_START`, `ALIGN_CENTER` (default in an hstack), `ALIGN_END`, `ALIGN_FILL` (stretch everything) |
| `ui_self_align(id, ALIGN_*)` | override for one child |
| `ui_justify(container, JUST_*)` | main-axis distribution when nothing grows: start, center, end, between, around |
| `ui_grid(cols, gap)` | equal columns, row height = tallest cell |
| `ui_zstack()` | children overlap (use `ui_self_align` to place them) |
| `ui_scroll()` | vertical scroll area; give it `ui_grow(id, 1)` or a height. Mouse wheel scrolls it |

A container that should fill the window must grow: the root stack is `ui_root()`, and a column you add to it needs
`ui_grow(col, 1)` to take the remaining height. Wrapped text: `ui_paragraph(text)` or `ui_wrap(label)`.

Text is measured with the same glyph advances it is drawn with, so wrapping and truncation (long single-line labels end with “…”)
are exact.

## Events and state

| widget | callback | read | write |
|---|---|---|---|
| button, icon button, chip, card, label, icon (anything with `ui_on_click`) | `ui_on_click` | | |
| checkbox, switch, radio | `ui_on_change` | `ui_checked` | `ui_set_checked` (radios in the same parent and group exclude each other) |
| slider | `ui_on_change` | `ui_value` | `ui_set_value`, `ui_set_range` |
| tabs, select | `ui_on_change` | `ui_selected` | `ui_set_selected` |
| input, password | `ui_on_change` on every edit; `ui_on_click` = Enter pressed | `ui_text` | `ui_set_text` |
| accordion | `ui_on_change` when toggled | `ui_widget(id)->flags & F_OPEN` | |
| modal | `ui_on_change` when closed | `ui_is_visible` | `ui_show` / `ui_hide` |

A callback has the shape `fn cb(w: int)`; `w` is the widget that fired. Closures capture by value in KingCobra, so keep shared
state in globals (see the examples) or use `ui_user(id, value)` / `ui_user_of(id)` to hang an integer on a widget.

Global hooks: `ui_on_key(fn(key: *u8, mods: int))` sees every key (`"Enter"`, `"Left"`, `"a"`, ...; mods: 1 shift, 2 ctrl, 4 alt);
`ui_on_resize(fn(w: int, h: int))`.

Timers: `ui_timer(ms, cb, arg)` repeats until `ui_timer_stop(id)`; `ui_after(ms, cb, arg)` fires once. They run on the UI loop, so
callbacks can touch widgets freely.

Toasts: `ui_toast(text, TONE_*, ms)`. Dialogs: build a `ui_modal(title)` (children go inside, close with `ui_end()`), then
`ui_show(m)`; Esc, the × button or a click outside dismisses it (`ui_set_flag(m, F_NOCLOSE, true)` disables the outside click).

## Keyboard and focus

Click or `Tab` / `Shift+Tab` moves focus (a focus ring is drawn). Enter / Space activate buttons, checkboxes, switches, radios and
open selects; arrows move sliders, tabs and select options; text inputs support typing (UTF-8), Backspace, Delete, Left, Right, Home,
End and click-to-place caret. `ui_focus(id)` focuses programmatically.

## Styling

| call | effect |
|---|---|
| `ui_theme(THEME_*)` | whole-UI theme; `ui_accent(rgb)` recolours the accent |
| `ui_tone(id, TONE_*)` | colour role of a label, icon, badge, progress, ring, spinner, toast |
| `ui_color(id, 0xRRGGBB)` | exact colour (labels, icons, buttons) |
| `ui_variant(id, B_* / V_*)` | button style / label style |
| `ui_radius(id, r)`, `ui_flat(card)`, `ui_bold(id)`, `ui_font_size(id, px)` | details |
| `ui_enable(id, bool)`, `ui_set_visible(id, bool)`, `ui_tooltip(id, text)` | state |

## Custom drawing

`ui_svg(markup, w, h)` draws raw SVG in a `w × h` box with local coordinates `0..w, 0..h`. Everything in the supported subset works,
including animations — see [ARCHITECTURE.md](ARCHITECTURE.md) and `examples/animations.kc`.

## Testing and automation

The same entry points the window backends call are public: `ui_click(id)`, `ui_click_at(x, y)`, `ui_type(text)`, `ui_press("Enter")`,
`ui_set_clock(ms)`, `ui_render_frame()`, `ui_screenshot(path)`, `ui_export_svg(path)`. `tests/widgets.kc` is a worked example.

## Frameless windows and the title bar

```kc
ui_frameless(true); ui_transparent(true); ui_window_radius(16); ui_background_opacity(94);
let tb = ui_titlebar("Title");        // widgets created after this go into ui_body(), below the bar
```

`ui_titlebar` removes the root padding, adds a 40 px bar (icon, title, spacer, controls) and opens a padded body container.
Customize with `ui_titlebar_style` (`WS_SQUARE`, `WS_ROUND`, `WS_CIRCLE`, `WS_MAC`, `WS_MINIMAL`), `ui_titlebar_controls`
(`WC_MIN | WC_MAX | WC_CLOSE`), `ui_titlebar_colors(tb, hover, close_hover, glyph)`, `ui_titlebar_buttons(tb, size, radius)`,
`ui_titlebar_height`, `ui_titlebar_icon` (null for none), `ui_titlebar_title`, `ui_titlebar_center`, `ui_titlebar_transparent`
and `ui_titlebar_on_close(tb, fn, veto)`. The bar is a normal row: you can also put your own widgets (a search box, tabs) inside it
in a second row under it.

Window control functions: `ui_window_minimize`, `ui_window_maximize(bool)`, `ui_window_toggle_maximize`, `ui_window_close`,
`ui_window_is_maximized`, `ui_window_start_move`, `ui_window_start_resize(edge)`, `ui_window_opacity`, `ui_window_radius`.
Edges are 0 NW, 1 N, 2 NE, 3 E, 4 SE, 5 S, 6 SW, 7 W; frameless windows get a 6 px resize border (14 px at the corners) and the
matching cursors automatically.

## Transitions and frame rate

Hover / press shading, checkbox / radio / switch toggles, progress bars and rings, the tab indicator and mouse-wheel scrolling ease
automatically (70–110 ms). Nothing to configure; `ui_max_fps(n)` caps the animation rate (default 60). Only the rectangles that changed are
redrawn, so a window with a spinner stays cheap; a callback that changes many widgets at once costs one full redraw.
