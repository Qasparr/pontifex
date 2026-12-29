// 93 — DAMN cell fragment shader (Vulkan GLSL 450)
// Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
// (Greek, -ARR, All Rights Reserved, Without Prejudice)
// All Rights Reserved without Prejudice.
// Under the Authority of the Living Man, standing in his Reservation.
// SPDX: LicenseRef-EE-ARR-FR-1.2
// MECHANISM: glyph atlas alpha masks fg over bg; 16-colour ANSI palette
// is a constant table (classic VGA dress). Blink flag seat is carried
// through; the blink clock uniform is NOT-SEATED in v1.
#version 450
layout(binding = 0) uniform sampler2D u_atlas;
layout(location = 0) in vec2 v_uv;
layout(location = 1) in flat uvec4 v_colour;
layout(location = 0) out vec4 out_colour;
const vec3 PALETTE[16] = vec3[](
  vec3(0.00,0.00,0.00), vec3(0.67,0.00,0.00), vec3(0.00,0.67,0.00),
  vec3(0.67,0.33,0.00), vec3(0.00,0.00,0.67), vec3(0.67,0.00,0.67),
  vec3(0.00,0.67,0.67), vec3(0.67,0.67,0.67), vec3(0.33,0.33,0.33),
  vec3(1.00,0.33,0.33), vec3(0.33,1.00,0.33), vec3(1.00,1.00,0.33),
  vec3(0.33,0.33,1.00), vec3(1.00,0.33,1.00), vec3(0.33,1.00,1.00),
  vec3(1.00,1.00,1.00));
void main() {
  float a = texture(u_atlas, v_uv).a;
  vec3 fg = PALETTE[v_colour.x & 15u];
  vec3 bg = PALETTE[v_colour.y & 15u];
  out_colour = vec4(mix(bg, fg, a), 1.0);
}
// 93 — Live, Love, and let Love, Live.
