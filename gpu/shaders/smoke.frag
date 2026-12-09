// Smoke UI fragment shader.  One program draws everything; u[0].z selects the mode:
//   0 cover   paint only (the cover pass of a stencil-then-cover path fill)
//   1 rrect   filled rounded rectangle from its signed distance field (analytic anti-aliasing)
//   2 stroke  the outline of a rounded rectangle
//   3 shadow  soft drop shadow of a rounded rectangle
//   4 corner  window-shape mask: scales the destination by the coverage of a rounded corner
//
// u[0] = (w, h, mode, kind)            kind: 0 solid, 1 linear gradient, 2 radial gradient
// u[1] = (r, g, b, alpha)              solid colour and the total opacity (group opacity * fill opacity)
// u[2] = (lighten, stop count, shadow amplitude, shadow blur)       lighten: -1 (toward black) .. +1 (toward white)
// u[3] = linear (x1, y1, x2, y2) | radial (cx, cy, r, 0)            device pixels
// u[4], u[5] = the eight stop offsets;  u[6..13] = stop colours (r, g, b, opacity)
// u[14] = (cx, cy, hx, hy) rounded rectangle centre and half size minus the radius;   u[15] = (radius, half stroke width, 0, 0)
// mode 3 keeps the part of the card that hides the shadow in u[6] = (x0, y0, x1, y1)
uniform vec4 u[16];
in vec2 v_pos;
out vec4 o_col;

float rr_sdf(vec2 p) {
    vec2 q = abs(p - u[14].xy) - u[14].zw;
    return length(max(q, 0.0)) + min(max(q.x, q.y), 0.0) - u[15].x;
}

float stop_off(int i) { return i < 4 ? u[4][i] : u[5][i - 4]; }

vec4 paint(vec2 p) {
    int kind = int(u[0].w + 0.5);
    vec4 c = vec4(u[1].rgb, 1.0);
    if (kind != 0) {
        float t = 0.0;
        if (kind == 1) {
            vec2 d = u[3].zw - u[3].xy;
            float l2 = dot(d, d);
            if (l2 > 0.0) t = dot(p - u[3].xy, d) / l2;
        } else if (u[3].z > 0.0) {
            t = length(p - u[3].xy) / u[3].z;
        }
        t = clamp(t, 0.0, 1.0);
        int n = int(u[2].y + 0.5);
        c = u[6];
        if (t > u[4].x) {
            c = u[6 + n - 1];
            for (int i = 1; i < 8; i++) {
                if (i >= n) { break; }
                float oi = stop_off(i);
                if (t <= oi) {
                    float op = stop_off(i - 1);
                    float span = oi - op;
                    float k = span > 0.0 ? (t - op) / span : 0.0;
                    c = mix(u[6 + i - 1], u[6 + i], k);
                    break;
                }
            }
        }
    }
    float lg = u[2].x;
    if (lg > 0.0) { c.rgb = mix(c.rgb, vec3(1.0), lg); }
    else if (lg < 0.0) { c.rgb = mix(c.rgb, vec3(0.0), -lg); }
    return c;
}

void main() {
    int mode = int(u[0].z + 0.5);
    float cov = 1.0;
    vec4 c = vec4(0.0, 0.0, 0.0, 1.0);
    if (mode == 0) {
        c = paint(v_pos);
    } else if (mode == 1) {
        cov = clamp(0.5 - rr_sdf(v_pos), 0.0, 1.0);
        c = paint(v_pos);
    } else if (mode == 2) {
        cov = clamp(u[15].y + 0.5 - abs(rr_sdf(v_pos)), 0.0, 1.0);
        c = paint(v_pos);
    } else if (mode == 3) {
        if (v_pos.x >= u[6].x && v_pos.x < u[6].z && v_pos.y >= u[6].y && v_pos.y < u[6].w) { discard; }
        float d = rr_sdf(v_pos);
        float blur = u[2].w;
        float k = 0.0;
        if (d < blur) { k = 1.0 - max(d / blur, 0.0); }
        cov = u[2].z * k * k;
    } else {
        float d = length(v_pos - u[14].xy) - u[15].x;
        o_col = vec4(0.0, 0.0, 0.0, clamp(0.5 - d, 0.0, 1.0));
        return;
    }
    float a = cov * u[1].a * c.a;
    o_col = vec4(c.rgb * a, a);
}
