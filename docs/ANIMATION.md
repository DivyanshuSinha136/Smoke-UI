# Animation baseline

Smoke UI animates with **SMIL** — `<animate>` and `<animateTransform>` elements inside the SVG it generates — and evaluates them
itself against a monotonic clock. Because animations are part of the scene, the same markup also animates in a browser when you
export it (`ui_export_svg`).

## Entrance (`ui_enter(id, preset, delay_ms)`)

Every new widget gets `EN_RISE` with an automatic stagger (16 ms per widget id, up to 480 ms) while the window is being built.
`ui_default_enter(preset)` changes the default, `EN_NONE` turns it off. Presets: `EN_FADE`, `EN_RISE`, `EN_DROP`, `EN_LEFT`,
`EN_RIGHT`, `EN_ZOOM`, `EN_POP` (overshoot). `ui_show(id)` replays the entrance (dialogs pop in).

## Loops (`ui_loop(id, preset)`)

`LP_PULSE` (scale), `LP_FLOAT` (bob), `LP_SPIN`, `LP_BLINK`, `LP_BREATHE`. A window with a running loop redraws at up to 30 fps
(`ui_max_fps`); a window without one only redraws when something changes.

## One-shots (`ui_play(id, preset)`)

`PL_SHAKE`, `PL_BOUNCE`, `PL_PULSE`, `PL_FLASH`, `PL_WOBBLE` — replayed every time you call `ui_play`. Buttons play `PL_PULSE`
when clicked.

## Built in to widgets

Progress bars (indeterminate when the value is negative), spinners, text-caret blink, line charts that draw themselves, bars that
grow, donut segments that sweep in, toasts and dialogs that enter.

## Your own SMIL

```kc
// single quotes inside the markup keep the KingCobra string readable
ui_svg("<circle cx='60' cy='40' r='14' fill='#ff7a3d'><animate attributeName='cx' values='60;300;60' dur='3s' repeatCount='indefinite' calcMode='spline' keySplines='.45 0 .55 1;.45 0 .55 1'/></circle>", 360, 84);
```

Supported: `animate` on `opacity x y width height cx cy r rx fill-opacity stroke-dashoffset`; `animateTransform`
(`translate`, `scale`, `rotate`); `from`/`to` or `values`; `keyTimes`; `calcMode="spline"` + `keySplines`; `dur`; `begin="<time>"`
(seconds on the engine clock; `begin="0s"` starts with the window); `repeatCount="indefinite"`; `fill="freeze"`.
Easing helpers for generated markup live in `core/anim.kc` (`EASE_*`, `anim_attr`, `anim_xf`, ...).
