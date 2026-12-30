// 93
// SLICE B NDK ENGINE — ASCII/ANSI/UART FRAMEBUFFER, 2D + 3D SOFTWARE RASTERIZER
// XXX day of December, Dies Mercurii, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
// Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
// (Greek, -ARR, All Rights Reserved, Without Prejudice)
// Scientific Illuminism — Method of Science, Aim of Religion
// All Rights Reserved without Prejudice.
// Under the Authority of the Living Man, standing in his Reservation.
// EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
// SPDX: LicenseRef-EE-ARR-FR-1.2
// MECHANISM: deterministic cell framebuffer (CP437 glyph + truecolor fg/bg +
//   depth). 2D: Bresenham line, filled rect, filled triangle (edge-function),
//   circle outline. 3D: vec/mat, perspective project, wireframe + filled
//   triangles with z-test and flat shading onto the CP437 shade ramp.
//   Emitters: ANSI truecolor escape stream; UART byte-stream framing
//   (0xAA 0x55 sync, LE length, payload, CRC-16/CCITT) with resync decoder.
// DOCTRINE: same core renders in chamber (host), on UART glass, and as the
//   reference the Vulkan tile shader must match cell-for-cell. Determinism
//   is the court: same input, same bytes, every seat, every run.
// 93 — Live, Love, and let Love, Live.
#pragma once
#include <algorithm>
#include <cmath>
#include <cstdint>
#include <string>
#include <vector>
#include "common.hpp"

namespace engine {

struct Rgb { uint8_t r = 0, g = 0, b = 0;
  bool operator==(const Rgb& o) const { return r==o.r && g==o.g && b==o.b; } };
inline Rgb scale(Rgb c, double k) {
  auto f = [&](uint8_t v){ double x = v * k; return uint8_t(x < 0 ? 0 : x > 255 ? 255 : x); };
  return Rgb{f(c.r), f(c.g), f(c.b)};
}

struct Cell {
  uint8_t glyph = ' ';          // CP437 byte
  Rgb fg{255,255,255}, bg{0,0,0};
  float depth = 1e30f;          // smaller = nearer; init far
};

// CP437 shade ramp, dark -> bright: space, light/medium/dark shade, full block.
// MECHANISM: 0xB0/0xB1/0xB2/0xDB are the CP437 block family; ASCII ramp is
// the fallback dress for 7-bit UART glass.
inline uint8_t shade_glyph_cp437(double t) {  // t in [0,1]
  static const uint8_t ramp[] = {' ', 0xB0, 0xB1, 0xB2, 0xDB};
  int i = int(t * 5.0); if (i < 0) i = 0; if (i > 4) i = 4;
  return ramp[i];
}
inline char shade_glyph_ascii(double t) {
  static const char ramp[] = " .:-=+*#%@";
  int i = int(t * 10.0); if (i < 0) i = 0; if (i > 9) i = 9;
  return ramp[i];
}

class Framebuffer {
 public:
  Framebuffer(int w, int h) : w_(w), h_(h), cells_(size_t(w) * h) {}
  int width() const { return w_; }
  int height() const { return h_; }
  void clear(Rgb bg = {0,0,0}) {
    for (auto& c : cells_) c = Cell{' ', {255,255,255}, bg, 1e30f};
  }
  bool inside(int x, int y) const { return x >= 0 && y >= 0 && x < w_ && y < h_; }
  const Cell& at(int x, int y) const { return cells_[size_t(y) * w_ + x]; }
  // Plot with z-test: nearer depth wins; equal depth keeps first (stable).
  bool plot(int x, int y, uint8_t glyph, Rgb fg, Rgb bg, float depth = 0.0f) {
    if (!inside(x, y)) return false;
    Cell& c = cells_[size_t(y) * w_ + x];
    if (depth > c.depth) return false;
    c = Cell{glyph, fg, bg, depth};
    return true;
  }
  // ---- 2D primitives ----
  void line(int x0, int y0, int x1, int y1, uint8_t glyph, Rgb fg, Rgb bg = {0,0,0}) {
    int dx = std::abs(x1 - x0), sx = x0 < x1 ? 1 : -1;
    int dy = -std::abs(y1 - y0), sy = y0 < y1 ? 1 : -1;
    int err = dx + dy;
    for (;;) {
      plot(x0, y0, glyph, fg, bg);
      if (x0 == x1 && y0 == y1) break;
      int e2 = 2 * err;
      if (e2 >= dy) { err += dy; x0 += sx; }
      if (e2 <= dx) { err += dx; y0 += sy; }
    }
  }
  void fill_rect(int x, int y, int w, int h, uint8_t glyph, Rgb fg, Rgb bg = {0,0,0}) {
    for (int j = y; j < y + h; ++j)
      for (int i = x; i < x + w; ++i) plot(i, j, glyph, fg, bg);
  }
  void circle(int cx, int cy, int r, uint8_t glyph, Rgb fg, Rgb bg = {0,0,0}) {
    int x = r, y = 0, err = 1 - r;
    auto oct = [&](int px, int py){ plot(px, py, glyph, fg, bg); };
    while (x >= y) {
      oct(cx+x,cy+y); oct(cx+y,cy+x); oct(cx-y,cy+x); oct(cx-x,cy+y);
      oct(cx-x,cy-y); oct(cx-y,cy-x); oct(cx+y,cy-x); oct(cx+x,cy-y);
      ++y;
      if (err < 0) err += 2*y + 1; else { --x; err += 2*(y-x) + 1; }
    }
  }
  // Filled 2D triangle via edge functions; depth interpolated if given.
  void fill_triangle_2d(double x0,double y0,double x1,double y1,double x2,double y2,
                        uint8_t glyph, Rgb fg, Rgb bg = {0,0,0},
                        float d0 = 0, float d1 = 0, float d2 = 0) {
    double area = (x1-x0)*(y2-y0) - (y1-y0)*(x2-x0);
    if (area == 0.0) return;
    int minx = int(std::floor(std::min({x0,x1,x2}))), maxx = int(std::ceil(std::max({x0,x1,x2})));
    int miny = int(std::floor(std::min({y0,y1,y2}))), maxy = int(std::ceil(std::max({y0,y1,y2})));
    for (int y = miny; y <= maxy; ++y) for (int x = minx; x <= maxx; ++x) {
      double px = x + 0.5, py = y + 0.5;
      double w0 = ((x1-px)*(y2-py) - (y1-py)*(x2-px)) / area;
      double w1 = ((x2-px)*(y0-py) - (y2-py)*(x0-px)) / area;
      double w2 = 1.0 - w0 - w1;
      if (w0 < 0 || w1 < 0 || w2 < 0) continue;
      float d = float(w0*d0 + w1*d1 + w2*d2);
      plot(x, y, glyph, fg, bg, d);
    }
  }
  // ---- Emitters ----
  // ANSI truecolor: home cursor, per-run SGR 38;2 / 48;2, CRLF rows, reset.
  // CP437 glyphs above 0x7F are emitted as their UTF-8 block dress so a
  // modern terminal shows the same face the UART glass would.
  std::string to_ansi() const {
    std::string s = "\x1b[H";
    Rgb cur_fg{0,0,0}, cur_bg{0,0,0}; bool first = true;
    for (int y = 0; y < h_; ++y) {
      for (int x = 0; x < w_; ++x) {
        const Cell& c = at(x, y);
        if (first || !(c.fg == cur_fg) || !(c.bg == cur_bg)) {
          s += "\x1b[38;2;" + std::to_string(c.fg.r) + ";" + std::to_string(c.fg.g) +
               ";" + std::to_string(c.fg.b) + "m\x1b[48;2;" + std::to_string(c.bg.r) +
               ";" + std::to_string(c.bg.g) + ";" + std::to_string(c.bg.b) + "m";
          cur_fg = c.fg; cur_bg = c.bg; first = false;
        }
        s += cp437_utf8(c.glyph);
      }
      if (y + 1 < h_) s += "\r\n";
    }
    s += "\x1b[0m";
    return s;
  }
  static std::string cp437_utf8(uint8_t b) {
    if (b < 0x80) return std::string(1, char(b));
    // Block/shade family + common line dress; rest map to U+FFFD honestly.
    uint32_t cp = 0xFFFD;
    switch (b) {
      case 0xB0: cp = 0x2591; break; case 0xB1: cp = 0x2592; break;
      case 0xB2: cp = 0x2593; break; case 0xDB: cp = 0x2588; break;
      case 0xDC: cp = 0x2584; break; case 0xDF: cp = 0x2580; break;
      case 0xFE: cp = 0x25A0; break; case 0xFF: cp = 0x00A0; break;
      default: break;
    }
    std::string s;
    if (cp < 0x800) { s += char(0xC0 | (cp >> 6)); s += char(0x80 | (cp & 0x3F)); }
    else { s += char(0xE0 | (cp >> 12)); s += char(0x80 | ((cp >> 6) & 0x3F));
           s += char(0x80 | (cp & 0x3F)); }
    return s;
  }
  // Plain ASCII dress (7-bit safe): shade ramp by fg luminance or glyph.
  std::string to_ascii() const {
    std::string s;
    for (int y = 0; y < h_; ++y) {
      for (int x = 0; x < w_; ++x) {
        uint8_t g = at(x, y).glyph;
        s += (g < 0x80) ? char(g) : shade_glyph_ascii(
            g == 0xB0 ? 0.25 : g == 0xB1 ? 0.5 : g == 0xB2 ? 0.75 : 1.0);
      }
      if (y + 1 < h_) s += '\n';
    }
    return s;
  }
  uint64_t fingerprint() const {  // deterministic court hash of the frame
    uint64_t h = 1469598103934665603ull;
    auto mix = [&](uint8_t v){ h ^= v; h *= 1099511628211ull; };
    for (const auto& c : cells_) {
      mix(c.glyph); mix(c.fg.r); mix(c.fg.g); mix(c.fg.b);
      mix(c.bg.r); mix(c.bg.g); mix(c.bg.b);
    }
    return h;
  }
 private:
  int w_, h_;
  std::vector<Cell> cells_;
};

// ---- 3D: minimal vec/mat, perspective, wireframe + filled ----
struct Vec3 { double x=0,y=0,z=0;
  Vec3 operator-(const Vec3& o) const { return {x-o.x,y-o.y,z-o.z}; }
  Vec3 operator+(const Vec3& o) const { return {x+o.x,y+o.y,z+o.z}; }
};
inline Vec3 cross(Vec3 a, Vec3 b) {
  return {a.y*b.z-a.z*b.y, a.z*b.x-a.x*b.z, a.x*b.y-a.y*b.x};
}
inline double dot(Vec3 a, Vec3 b) { return a.x*b.x + a.y*b.y + a.z*b.z; }
inline Vec3 normalize(Vec3 a) {
  double l = std::sqrt(dot(a,a)); return l == 0 ? Vec3{} : Vec3{a.x/l,a.y/l,a.z/l};
}
inline Vec3 rotate_y(Vec3 v, double a) {
  double c = std::cos(a), s = std::sin(a);
  return {v.x*c + v.z*s, v.y, -v.x*s + v.z*c};
}
inline Vec3 rotate_x(Vec3 v, double a) {
  double c = std::cos(a), s = std::sin(a);
  return {v.x, v.y*c - v.z*s, v.y*s + v.z*c};
}
struct Projected { double x, y; float depth; bool behind; };
// Camera at origin looking +Z; focal in cells; aspect corrects cell tallness.
inline Projected project(Vec3 v, int w, int h, double focal = 40.0) {
  if (v.z <= 0.1) return {0, 0, 1e30f, true};
  return {w/2.0 + focal * v.x / v.z, h/2.0 - focal * 0.5 * v.y / v.z,
          float(v.z), false};
}
struct Triangle3 { Vec3 a, b, c; Rgb color; };

inline void draw_wireframe(Framebuffer& fb, const std::vector<Triangle3>& tris,
                           double focal = 40.0) {
  for (const auto& t : tris) {
    Vec3 v[3] = {t.a, t.b, t.c};
    Projected p[3];
    for (int i = 0; i < 3; ++i) p[i] = project(v[i], fb.width(), fb.height(), focal);
    if (p[0].behind || p[1].behind || p[2].behind) continue;
    for (int i = 0; i < 3; ++i) {
      int j = (i + 1) % 3;
      fb.line(int(p[i].x), int(p[i].y), int(p[j].x), int(p[j].y), '#', t.color);
    }
  }
}
inline void draw_filled(Framebuffer& fb, const std::vector<Triangle3>& tris,
                        Vec3 light_dir = {0.4, 0.8, -0.6}, double focal = 40.0) {
  Vec3 L = normalize(light_dir);
  for (const auto& t : tris) {
    Projected pa = project(t.a, fb.width(), fb.height(), focal);
    Projected pb = project(t.b, fb.width(), fb.height(), focal);
    Projected pc = project(t.c, fb.width(), fb.height(), focal);
    if (pa.behind || pb.behind || pc.behind) continue;
    Vec3 n = normalize(cross(t.b - t.a, t.c - t.a));
    double shade = std::abs(dot(n, L));            // two-sided flat shade
    shade = 0.15 + 0.85 * shade;
    fb.fill_triangle_2d(pa.x, pa.y, pb.x, pb.y, pc.x, pc.y,
                        shade_glyph_cp437(shade), scale(t.color, shade),
                        {0,0,0}, pa.depth, pb.depth, pc.depth);
  }
}
// Unit cube centred at (0,0,dist), rotated — the standing 3D court subject.
inline std::vector<Triangle3> cube(double dist, double ax, double ay, Rgb color) {
  Vec3 v[8];
  for (int i = 0; i < 8; ++i) {
    Vec3 p{(i&1)?0.5:-0.5, (i&2)?0.5:-0.5, (i&4)?0.5:-0.5};
    p = rotate_x(rotate_y(p, ay), ax);
    v[i] = {p.x, p.y, p.z + dist};
  }
  static const int f[12][3] = {{0,1,3},{0,3,2},{4,6,7},{4,7,5},{0,4,5},{0,5,1},
                               {2,3,7},{2,7,6},{0,2,6},{0,6,4},{1,5,7},{1,7,3}};
  std::vector<Triangle3> out;
  for (auto& t : f) out.push_back({v[t[0]], v[t[1]], v[t[2]], color});
  return out;
}

// ---- UART byte-stream framing ----
// Wire: AA 55 | len_lo len_hi | payload[len] | crc_hi crc_lo
// CRC-16/CCITT-FALSE over (len bytes + payload). Decoder resyncs on sync
// pair, refuses oversize, and reports CRC failure as a named gate.
constexpr size_t kUartMaxPayload = 4096;
inline std::vector<uint8_t> uart_encode(const std::vector<uint8_t>& payload) {
  std::vector<uint8_t> out{0xAA, 0x55, uint8_t(payload.size() & 0xFF),
                           uint8_t((payload.size() >> 8) & 0xFF)};
  out.insert(out.end(), payload.begin(), payload.end());
  uint16_t crc = crc16_ccitt(out.data() + 2, 2 + payload.size());
  out.push_back(uint8_t(crc >> 8)); out.push_back(uint8_t(crc & 0xFF));
  return out;
}
struct UartFrame { bool ok = false; std::vector<uint8_t> payload; Gate gate; size_t consumed = 0; };
inline UartFrame uart_decode(const uint8_t* p, size_t n) {
  size_t i = 0;
  while (i + 1 < n && !(p[i] == 0xAA && p[i+1] == 0x55)) ++i;  // resync
  if (i + 4 > n)
    return {false, {}, refuse("uart.decode", "no complete header in stream",
        "wire format AA55+len16 requires 4 header bytes; stream supplied " +
        std::to_string(n) + " bytes", "supply more bytes / resync"), i};
  size_t len = p[i+2] | (size_t(p[i+3]) << 8);
  if (len > kUartMaxPayload)
    return {false, {}, refuse("uart.decode", "declared length exceeds ceiling",
        "len=" + std::to_string(len) + " > kUartMaxPayload=" +
        std::to_string(kUartMaxPayload), "peer sends frames within ceiling"), i + 2};
  if (i + 4 + len + 2 > n)
    return {false, {}, refuse("uart.decode", "truncated frame",
        "need " + std::to_string(4 + len + 2) + " bytes, have " +
        std::to_string(n - i), "supply the remainder of the frame"), i};
  uint16_t want = uint16_t(p[i+4+len] << 8) | p[i+5+len];
  uint16_t got = crc16_ccitt(p + i + 2, 2 + len);
  if (want != got)
    return {false, {}, refuse("uart.decode", "CRC mismatch — frame not trusted",
        "wire crc=" + std::to_string(want) + " computed=" + std::to_string(got),
        "retransmit; a matching CRC lifts this gate"), i + 4 + len + 2};
  return {true, std::vector<uint8_t>(p + i + 4, p + i + 4 + len),
          allow("uart.decode"), i + 4 + len + 2};
}
}  // namespace engine
