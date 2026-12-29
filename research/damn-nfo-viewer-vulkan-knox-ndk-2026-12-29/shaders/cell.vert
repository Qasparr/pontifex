// 93 — DAMN cell vertex shader (Vulkan GLSL 450)
// Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
// (Greek, -ARR, All Rights Reserved, Without Prejudice)
// All Rights Reserved without Prejudice.
// Under the Authority of the Living Man, standing in his Reservation.
// SPDX: LicenseRef-EE-ARR-FR-1.2
// MECHANISM: one instanced quad per cell; instance = grid xy + glyph +
// fg/bg palette seats. Atlas is 16x16; glyph low byte selects the tile
// in v1 (CP437/ASCII seat), full Unicode atlas paging is NOT-SEATED.
#version 450
layout(location = 0) in vec2 in_corner;      // unit quad corner 0..1
layout(location = 1) in vec2 in_cell;        // instance: grid x, y
layout(location = 2) in uint in_glyph;       // instance: codepoint
layout(location = 3) in uvec4 in_colour;     // instance: fg, bg, flags, pad
layout(push_constant) uniform Push { vec2 grid; vec2 cell_px; } pc;
layout(location = 0) out vec2 v_uv;
layout(location = 1) out flat uvec4 v_colour;
void main() {
  vec2 pos = (in_cell + in_corner) / pc.grid;          // 0..1 grid space
  gl_Position = vec4(pos * 2.0 - 1.0, 0.0, 1.0);
  uint tile = in_glyph & 0xFFu;
  vec2 tile_xy = vec2(float(tile & 15u), float(tile >> 4u));
  v_uv = (tile_xy + in_corner) / 16.0;
  v_colour = in_colour;
}
// 93 — Live, Love, and let Love, Live.
