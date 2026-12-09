#!/usr/bin/env python3
"""Generates core/icons.kc and docs/icons.html from the table below (24x24 grid, 2px round strokes).
A segment starting with 'f:' is filled instead of stroked. Segments are separated by '|'."""
import sys, os

def circ(cx, cy, r):
    return f"M{cx-r} {cy}a{r} {r} 0 1 0 {2*r} 0a{r} {r} 0 1 0 {-2*r} 0"

C = circ
I = {}
def ic(name, *segs, aliases=()):
    I[name] = "|".join(segs)
    for a in aliases: I[a] = I[name]

ic("home", "M3 11l9-8 9 8", "M5 10v10h5v-6h4v6h5V10")
ic("search", C(11,11,7), "M21 21l-5-5", aliases=("find",))
def gear():
    import math
    pts = []
    n = 8
    for i in range(n):
        a0 = 2*math.pi*i/n
        for da, r in ((-0.20, 7.6), (-0.13, 9.8), (0.13, 9.8), (0.20, 7.6)):
            a = a0 + da
            pts.append((12 + r*math.cos(a), 12 + r*math.sin(a)))
    return "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + "z"
ic("settings", gear(), C(12,12,3), aliases=("gear","cog"))
ic("sliders", "M4 7h9", "M17 7h3", "M13 4v6", "M4 17h3", "M11 17h9", "M7 14v6")
ic("sun", C(12,12,4), "M12 2v2", "M12 20v2", "M2 12h2", "M20 12h2", "M4.9 4.9l1.4 1.4", "M17.7 17.7l1.4 1.4", "M4.9 19.1l1.4-1.4", "M17.7 6.3l1.4-1.4")
ic("moon", "M20 14.5A8.5 8.5 0 1 1 9.5 4a7 7 0 0 0 10.5 10.5z")
ic("user", "M5 21v-1a5 5 0 0 1 5-5h4a5 5 0 0 1 5 5v1", C(12,7,4), aliases=("person",))
ic("users", "M3 20v-1a4 4 0 0 1 4-4h3a4 4 0 0 1 4 4v1", C(8.5,7.5,3.5), "M16 4.3a3.5 3.5 0 0 1 0 6.4", "M21 20v-1a4 4 0 0 0-3-3.9")
ic("bell", "M6 16v-5a6 6 0 0 1 12 0v5l2 2H4z", "M10 21h4")
ic("mail", "M3 5h18v14H3z", "M3 6l9 7 9-7", aliases=("email",))
ic("calendar", "M3 5h18v16H3z", "M3 10h18", "M8 3v4", "M16 3v4")
ic("clock", C(12,12,9), "M12 7v5l3 2", aliases=("time",))
ic("heart", "M12 20s-8-5-8-11a4.5 4.5 0 0 1 8-2.5A4.5 4.5 0 0 1 20 9c0 6-8 11-8 11z", aliases=("like",))
ic("star", "M12 3l2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1L3.2 9.5l6.1-.9z", aliases=("favorite",))
ic("bookmark", "M6 3h12v18l-6-4-6 4z")
ic("tag", "M3 3h8l10 10-8 8L3 11z", "M7.5 7.5h.01")
ic("folder", "M3 6a1 1 0 0 1 1-1h5l2 2h9a1 1 0 0 1 1 1v10a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1z")
ic("file", "M6 2h8l5 5v15H6z", "M14 2v5h5")
ic("file-text", "M6 2h8l5 5v15H6z", "M14 2v5h5", "M9 13h6", "M9 17h6")
ic("image", "M3 4h18v16H3z", C(8,9.5,1.5), "M3 17l5-5 4 4 3-3 6 6", aliases=("photo",))
ic("camera", "M3 7h4l2-3h6l2 3h4v13H3z", C(12,14,4))
ic("music", "M9 18V5l12-2v13", C(6,18,3), C(18,16,3))
ic("play", "M7 4l13 8-13 8z")
ic("pause", "M7 4h3v16H7z", "M14 4h3v16h-3z")
ic("stop", "M6 6h12v12H6z")
ic("skip-next", "M5 4l11 8-11 8z", "M19 4v16", aliases=("next",))
ic("skip-prev", "M19 4L8 12l11 8z", "M5 4v16", aliases=("prev",))
ic("volume", "M3 9h4l5-4v14l-5-4H3z", "M16 9a4 4 0 0 1 0 6", "M19 6a8 8 0 0 1 0 12")
ic("mute", "M3 9h4l5-4v14l-5-4H3z", "M16 9l5 6", "M21 9l-5 6")
ic("mic", "M12 3a3 3 0 0 0-3 3v5a3 3 0 0 0 6 0V6a3 3 0 0 0-3-3z", "M5 11a7 7 0 0 0 14 0", "M12 18v3")
ic("video", "M3 6h12v12H3z", "M15 10l6-3v10l-6-3")
ic("download", "M12 3v12", "M7 11l5 5 5-5", "M4 20h16")
ic("upload", "M12 16V4", "M7 8l5-5 5 5", "M4 20h16")
ic("share", C(18,6,3), C(6,12,3), C(18,18,3), "M8.6 13.5l6.8 3", "M15.4 7.5l-6.8 3")
ic("link", "M10 14a4 4 0 0 0 5.7 0l3.5-3.5a4 4 0 0 0-5.7-5.7l-1 1", "M14 10a4 4 0 0 0-5.7 0L4.8 13.5a4 4 0 0 0 5.7 5.7l1-1")
ic("external-link", "M14 4h6v6", "M20 4l-9 9", "M18 14v6H4V6h6")
ic("copy", "M9 9h11v11H9z", "M5 15H4V4h11v1")
ic("trash", "M4 7h16", "M9 7V4h6v3", "M6 7l1 14h10l1-14", "M10 11v6", "M14 11v6", aliases=("delete",))
ic("edit", "M4 20l1-5L16 4l4 4L9 19z", "M14 6l4 4", aliases=("pencil",))
ic("save", "M4 3h13l3 3v15H4z", "M8 3v5h8V3", "M8 21v-7h8v7")
ic("plus", "M12 5v14", "M5 12h14", aliases=("add",))
ic("minus", "M5 12h14", aliases=("remove",))
ic("x", "M6 6l12 12", "M18 6L6 18", aliases=("close",))
ic("check", "M4 12l5 5 11-11", aliases=("ok",))
ic("chevron-up", "M6 15l6-6 6 6")
ic("chevron-down", "M6 9l6 6 6-6")
ic("chevron-left", "M15 6l-6 6 6 6")
ic("chevron-right", "M9 6l6 6-6 6")
ic("arrow-up", "M12 20V4", "M6 10l6-6 6 6")
ic("arrow-down", "M12 4v16", "M6 14l6 6 6-6")
ic("arrow-left", "M20 12H4", "M10 6l-6 6 6 6", aliases=("back",))
ic("arrow-right", "M4 12h16", "M14 6l6 6-6 6", aliases=("forward",))
ic("menu", "M4 6h16", "M4 12h16", "M4 18h16", aliases=("hamburger",))
ic("more-horizontal", "M5 12h.01", "M12 12h.01", "M19 12h.01", aliases=("more",))
ic("more-vertical", "M12 5h.01", "M12 12h.01", "M12 19h.01")
ic("filter", "M3 4h18l-7 8.5V19l-4 2v-8.5z")
ic("refresh", "M20 11a8 8 0 0 0-14.5-3.5L4 9", "M4 4v5h5", "M4 13a8 8 0 0 0 14.5 3.5L20 15", "M20 20v-5h-5", aliases=("reload",))
ic("undo", "M9 14L4 9l5-5", "M4 9h10a6 6 0 0 1 0 12h-3")
ic("redo", "M15 14l5-5-5-5", "M20 9H10a6 6 0 0 0 0 12h3")
ic("lock", "M5 11h14v10H5z", "M8 11V7a4 4 0 0 1 8 0v4")
ic("unlock", "M5 11h14v10H5z", "M8 11V7a4 4 0 0 1 7.5-1.5")
ic("eye", "M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12z", C(12,12,3))
ic("eye-off", "M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12z", C(12,12,3), "M4 4l16 16")
ic("info", C(12,12,9), "M12 11v6", "M12 7.5h.01")
ic("alert-triangle", "M12 3l10 18H2z", "M12 10v5", "M12 18h.01", aliases=("warning",))
ic("alert-circle", C(12,12,9), "M12 7v6", "M12 16.5h.01")
ic("check-circle", C(12,12,9), "M7.5 12.5l3 3 6-6.5", aliases=("success",))
ic("x-circle", C(12,12,9), "M9 9l6 6", "M15 9l-6 6", aliases=("error",))
ic("help-circle", C(12,12,9), "M9.5 9.5a2.5 2.5 0 1 1 3.5 2.3c-.8.5-1 1-1 2", "M12 17h.01", aliases=("help",))
ic("zap", "M13 2L4 14h7l-1 8 9-12h-7z", aliases=("bolt",))
ic("flame", "M12 22c4 0 7-3 7-7 0-3-2-5-3-7-1 2-2 3-3 3 0-3-1-6-4-8 0 4-4 6-4 12 0 4 3 7 7 7z", aliases=("fire",))
ic("wind", "M3 8h11a3 3 0 1 0-3-3", "M3 12h16a3 3 0 1 1-3 3", "M3 16h8")
ic("smoke", "M8 21c-2-2-1-4 1-5s2-3 0-4-2-3 0-5", "M15 21c2-2 1-4-1-5s-2-3 0-4 2-3 0-5")
ic("skull", "M12 3a8 8 0 0 0-5 14v3h10v-3A8 8 0 0 0 12 3z", C(9,12.5,1.5), C(15,12.5,1.5), "M10 20v-2", "M14 20v-2")
ic("cloud", "M7 18a4 4 0 0 1-.5-8A6 6 0 0 1 18 9.5 4 4 0 0 1 17 18z")
ic("droplet", "M12 3s7 7 7 12a7 7 0 0 1-14 0c0-5 7-12 7-12z")
ic("thermometer", "M10 14V5a2 2 0 0 1 4 0v9a4 4 0 1 1-4 0z")
ic("wifi", "M2 9a15 15 0 0 1 20 0", "M5 12.5a10 10 0 0 1 14 0", "M8.5 16a5 5 0 0 1 7 0", "M12 19.5h.01")
ic("battery", "M2 7h17v10H2z", "M22 11v2", "M5 10v4")
ic("cpu", "M6 6h12v12H6z", "M9 9h6v6H9z", "M9 2v4", "M15 2v4", "M9 18v4", "M15 18v4", "M2 9h4", "M2 15h4", "M18 9h4", "M18 15h4")
ic("terminal", "M3 4h18v16H3z", "M7 9l3 3-3 3", "M12 15h5")
ic("code", "M8 7l-5 5 5 5", "M16 7l5 5-5 5", "M14 4l-4 16")
ic("database", "M4 6c0-1.7 3.6-3 8-3s8 1.3 8 3-3.6 3-8 3-8-1.3-8-3z", "M4 6v6c0 1.7 3.6 3 8 3s8-1.3 8-3V6", "M4 12v6c0 1.7 3.6 3 8 3s8-1.3 8-3v-6")
ic("server", "M3 4h18v6H3z", "M3 14h18v6H3z", "M7 7h.01", "M7 17h.01")
ic("globe", C(12,12,9), "M3 12h18", "M12 3c3 3 3 15 0 18", "M12 3c-3 3-3 15 0 18")
ic("map-pin", "M12 21s7-6 7-12a7 7 0 0 0-14 0c0 6 7 12 7 12z", C(12,9,2.5), aliases=("location",))
ic("layers", "M12 2l9 5-9 5-9-5z", "M3 12l9 5 9-5", "M3 17l9 5 9-5")
ic("package", "M12 3l9 4.5v9L12 21l-9-4.5v-9z", "M3 7.5l9 4.5 9-4.5", "M12 12v9", aliases=("box",))
ic("grid", "M3 3h7v7H3z", "M14 3h7v7h-7z", "M3 14h7v7H3z", "M14 14h7v7h-7z", aliases=("apps",))
ic("list", "M8 6h13", "M8 12h13", "M8 18h13", "M3 6h.01", "M3 12h.01", "M3 18h.01")
ic("bar-chart", "M5 21V10", "M12 21V4", "M19 21v-7", aliases=("chart",))
ic("pie-chart", "M12 3a9 9 0 1 0 9 9h-9z", "M15 3.5A9 9 0 0 1 20.5 9H15z")
ic("trending-up", "M3 17l6-6 4 4 8-8", "M15 7h6v6")
ic("trending-down", "M3 7l6 6 4-4 8 8", "M15 17h6v-6")
ic("activity", "M3 12h4l3-8 4 16 3-8h4", aliases=("pulse",))
ic("power", "M12 3v9", "M6.4 6.4a8 8 0 1 0 11.2 0")
ic("log-out", "M9 4H4v16h5", "M16 8l5 4-5 4", "M21 12H9", aliases=("logout",))
ic("log-in", "M15 4h5v16h-5", "M11 8l4 4-4 4", "M15 12H3", aliases=("login",))
ic("shield", "M12 3l8 3v6c0 5-4 8-8 9-4-1-8-4-8-9V6z")
ic("key", C(16,8,5), "M12.5 11.5L3 21", "M7 17l3 3")
ic("send", "M22 2L11 13", "M22 2l-7 20-4-9-9-4z")
ic("maximize", "M4 9V4h5", "M20 9V4h-5", "M4 15v5h5", "M20 15v5h-5", aliases=("fullscreen",))
ic("zoom-in", C(11,11,7), "M21 21l-5-5", "M8 11h6", "M11 8v6")
ic("zoom-out", C(11,11,7), "M21 21l-5-5", "M8 11h6")
ic("check-square", "M4 4h16v16H4z", "M8 12l3 3 5-6")
ic("square", "M4 4h16v16H4z")
ic("circle", C(12,12,9))
ic("target", C(12,12,9), C(12,12,5), C(12,12,1))
ic("phone", "M5 3h4l2 5-2.5 1.5a11 11 0 0 0 6 6L16 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 5a2 2 0 0 1 2-2z")
ic("cart", "M3 3h3l3 12h11l2-8H7", C(10,20,.5), C(18,20,.5), aliases=("shopping-cart",))
ic("credit-card", "M2 5h20v14H2z", "M2 10h20", "M6 15h4")
ic("printer", "M6 9V3h12v6", "M6 18H3v-8h18v8h-3", "M6 14h12v7H6z")
ic("bot", "M5 8h14v11H5z", "M12 8V4", "M12 3h.01", C(9,13,1), C(15,13,1), "M9.5 16.5h5", "M2 12v3", "M22 12v3")
ic("sparkles", "M12 3l1.8 5.2L19 10l-5.2 1.8L12 17l-1.8-5.2L5 10l5.2-1.8z", "M19 3v4", "M17 5h4", "M5 17v4", "M3 19h4")
ic("send-horizontal", "M3 12l18-8-5 16-4-6z")
ic("git-branch", "M6 3v12", C(6,18,3), C(18,6,3), "M18 9a9 9 0 0 1-9 9")

def esc(s): return s.replace("\\", "\\\\").replace('"', '\\"')

names = list(I.keys())
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
out = []
out.append("// core/icons.kc -- the built-in icon set (GENERATED by tools/gen_icons.py -- edit the table there).")
out.append("// 24x24 grid, 2px round strokes, drawn with currentColor. A segment starting with 'f:' is filled.")
out.append(f"const ICON_COUNT = {len(names)};")
out.append("")
out.append("fn icon_path(name: *u8) -> *u8 {")
seen = {}
for n in names:
    out.append(f'    if (su_str_eq(name, "{n}")) {{ return "{esc(I[n])}"; }}')
out.append("    return null;")
out.append("}")
out.append("")
out.append("/// the name of icon i (0 <= i < ICON_COUNT), for galleries and pickers")
out.append("fn icon_name(i: int) -> *u8 {")
for k, n in enumerate(names):
    out.append(f'    if (i == {k}) {{ return "{n}"; }}')
out.append("    return null;")
out.append("}")
out.append("")
out.append('''/// the path elements of an icon (24x24 viewBox), without a wrapper
fn icon_markup(s: *Sb, name: *u8) {
    var d = icon_path(name);
    if (d == null) { d = icon_path("circle"); }
    var i = 0;
    var start = 0;
    while (true) {
        if (d[i] == '|' || d[i] == 0) {
            var a = start;
            var filled = false;
            if (d[a] == 'f' && d[a + 1] == ':') { filled = true; a = a + 2; }
            sb_put(s, filled ? "<path fill=\\"currentColor\\" stroke=\\"none\\" d=\\"" : "<path d=\\"");
            sb_putn(s, d + a, i - a);
            sb_put(s, "\\"/>");
            if (d[i] == 0) { break; }
            start = i + 1;
        }
        i++;
    }
}

fn icon_exists(name: *u8) -> bool { return icon_path(name) != null; }
''')
open(os.path.join(root, "core", "icons.kc"), "w").write("\n".join(out))

# gallery html for eyeballing
g = ['<html><body style="background:#1a1816;color:#ece6dc;font:12px sans-serif;margin:16px"><div style="display:grid;grid-template-columns:repeat(auto-fill,96px);gap:8px">']
for n in names:
    if n in I and any(I[n] == I[m] and m != n and names.index(m) < names.index(n) for m in names): continue
    segs = "".join(f'<path d="{d[2:] if d.startswith("f:") else d}"' + (' fill="currentColor" stroke="none"' if d.startswith("f:") else "") + "/>" for d in I[n].split("|"))
    g.append(f'<div style="text-align:center"><svg width="48" height="48" viewBox="0 0 24 24" fill="none" stroke="#f2b36b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" color="#f2b36b">{segs}</svg><div>{n}</div></div>')
g.append("</div></body></html>")
open(os.path.join(root, "docs", "icons.html"), "w").write("\n".join(g))
print(len(names), "icons (incl. aliases)")
