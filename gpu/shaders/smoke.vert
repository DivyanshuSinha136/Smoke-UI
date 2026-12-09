// Smoke UI vertex shader: device-pixel positions (origin top-left, y down) -> clip space.
// u[0] = (viewport width, viewport height, mode, paint kind)
uniform vec4 u[16];
layout(location = 0) in vec2 a_pos;
out vec2 v_pos;
void main() {
    v_pos = a_pos;
    gl_Position = vec4(a_pos.x / u[0].x * 2.0 - 1.0, 1.0 - a_pos.y / u[0].y * 2.0, 0.0, 1.0);
}
