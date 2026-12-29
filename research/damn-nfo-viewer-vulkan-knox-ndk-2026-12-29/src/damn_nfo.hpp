// 93
// DAMN NFO VIEWER — ASCII / ANSI / UART 2D ENGINE CORE (chamber build)
// XXIX day of December, Dies Martis, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
// Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
// (Greek, -ARR, All Rights Reserved, Without Prejudice)
// Scientific Illuminism — Method of Science, Aim of Religion
// All Rights Reserved without Prejudice.
// Under the Authority of the Living Man, standing in his Reservation.
// EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
// SPDX: LicenseRef-EE-ARR-FR-1.2
// MECHANISM: portable C++17 core — CP437 .nfo decode, ANSI/VT CSI+SGR
//   parse into a 2D cell grid, UART byte-stream ingest (ring buffer +
//   XOR-checksummed frames), Vulkan instanced-quad render plan (dirty
//   rows only), and a fail-closed device gate. No Android, no Vulkan
//   headers, no root, no bootloader, no Knox privileged API in this file:
//   it compiles and is courted in the chamber on any host.
// DOCTRINE: block the mouth, not the Vault. SM-S166V is EXCLUDED by
//   construction; Knox stays UNSPENT. Hardware acceleration is Vulkan
//   userspace only — Knox is a boundary, never a renderer.
// 93 — Live, Love, and let Love, Live.
#pragma once
#include <cstdint>
#include <cstring>
#include <string>
#include <vector>

namespace damn {

// ---- CP437 high half (0x80..0xFF) -> Unicode. MECHANISM: classic IBM PC
// code page 437, the native dress of scene .nfo art; 0xFF is NBSP in CP437.
inline uint32_t cp437_to_unicode(uint8_t b) {
  static const uint32_t kHigh[128] = {
    0x00C7,0x00FC,0x00E9,0x00E2,0x00E4,0x00E0,0x00E5,0x00E7, // 80-87
    0x00EA,0x00EB,0x00E8,0x00EF,0x00EE,0x00EC,0x00C4,0x00C5, // 88-8F
    0x00C9,0x00E6,0x00C6,0x00F4,0x00F6,0x00F2,0x00FB,0x00F9, // 90-97
    0x00FF,0x00D6,0x00DC,0x00A2,0x00A3,0x00A5,0x20A7,0x0192, // 98-9F
    0x00E1,0x00ED,0x00F3,0x00FA,0x00F1,0x00D1,0x00AA,0x00BA, // A0-A7
    0x00BF,0x2310,0x00AC,0x00BD,0x00BC,0x00A1,0x00AB,0x00BB, // A8-AF
    0x2591,0x2592,0x2593,0x2502,0x2524,0x2561,0x2562,0x2556, // B0-B7
    0x2555,0x2563,0x2551,0x2557,0x255D,0x255C,0x255B,0x2510, // B8-BF
    0x2514,0x2534,0x252C,0x251C,0x2500,0x253C,0x255E,0x255F, // C0-C7
    0x255A,0x2554,0x2569,0x2566,0x2560,0x2550,0x256C,0x2567, // C8-CF
    0x2568,0x2564,0x2565,0x2559,0x2558,0x2552,0x2553,0x256B, // D0-D7
    0x256A,0x2518,0x250C,0x2588,0x2584,0x258C,0x2590,0x2580, // D8-DF
    0x03B1,0x00DF,0x0393,0x03C0,0x03A3,0x03C3,0x00B5,0x03C4, // E0-E7
    0x03A6,0x0398,0x03A9,0x03B4,0x221E,0x03C6,0x03B5,0x2229, // E8-EF
    0x2261,0x00B1,0x2265,0x2264,0x2320,0x2321,0x00F7,0x2248, // F0-F7
    0x00B0,0x2219,0x00B7,0x221A,0x207F,0x00B2,0x25A0,0x00A0}; // F8-FF
  if (b < 0x80) return b;
  return kHigh[b - 0x80];
}

// ---- 2D cell grid. MECHANISM: one cell = glyph + fg/bg palette index +
// flags; the grid is the single source the Vulkan plan reads.
struct Cell {
  uint32_t glyph = ' ';
  uint8_t fg = 7, bg = 0;      // ANSI 16-colour palette indices
  bool bold = false, blink = false, reverse = false;
  bool operator==(const Cell& o) const {
    return glyph == o.glyph && fg == o.fg && bg == o.bg &&
           bold == o.bold && blink == o.blink && reverse == o.reverse;
  }
};

enum class Encoding { Cp437, Utf8 };

class Grid {
 public:
  explicit Grid(int cols = 80) : cols_(cols > 0 ? cols : 80) { ensure_row(0); }
  int cols() const { return cols_; }
  int rows() const { return (int)rows_.size(); }
  int cx() const { return cx_; }
  int cy() const { return cy_; }
  const Cell& at(int x, int y) const {
    static const Cell kBlank;
    if (x < 0 || x >= cols_ || y < 0 || y >= rows()) return kBlank;
    return rows_[y][x];
  }
  std::vector<int> dirty_rows() const { return dirty_; }
  void clear_dirty() { dirty_.clear(); }

  // MECHANISM: feed raw bytes (file, UART, paste — same road). ANSI CSI
  // sequences are consumed, never printed; unknown CSI is dropped whole,
  // so a hostile stream cannot smuggle glyphs through the escape seat.
  void feed(const uint8_t* data, size_t n, Encoding enc = Encoding::Cp437) {
    for (size_t i = 0; i < n; ++i) {
      uint8_t b = data[i];
      if (esc_ == 1) { esc_ = (b == '[') ? 2 : 0; csi_.clear(); continue; }
      if (esc_ == 2) {
        if (b >= 0x40 && b <= 0x7E) { apply_csi((char)b); esc_ = 0; }
        else if (csi_.size() < 32) csi_.push_back((char)b);
        continue;
      }
      if (b == 0x1B) { esc_ = 1; continue; }
      if (b == '\r') { cx_ = 0; continue; }
      if (b == '\n') { cx_ = 0; ++cy_; ensure_row(cy_); continue; }
      if (b == '\t') { cx_ = (cx_ + 8) & ~7; if (cx_ >= cols_) newline(); continue; }
      if (b == 0x08) { if (cx_ > 0) --cx_; continue; }
      if (b < 0x20 || b == 0x7F) continue;  // other C0 controls: dropped
      uint32_t cp;
      if (enc == Encoding::Utf8 && b >= 0x80) {
        cp = decode_utf8(data, n, i);  // advances i past the sequence
        if (cp == 0) continue;
      } else {
        cp = cp437_to_unicode(b);
      }
      put(cp);
    }
  }
  void feed(const std::string& s, Encoding enc = Encoding::Cp437) {
    feed(reinterpret_cast<const uint8_t*>(s.data()), s.size(), enc);
  }

 private:
  void ensure_row(int y) {
    while ((int)rows_.size() <= y) rows_.emplace_back(cols_);
  }
  void newline() { cx_ = 0; ++cy_; ensure_row(cy_); }
  void mark_dirty(int y) {
    for (int d : dirty_) if (d == y) return;
    dirty_.push_back(y);
  }
  void put(uint32_t cp) {
    ensure_row(cy_);
    Cell c; c.glyph = cp; c.fg = fg_; c.bg = bg_;
    c.bold = bold_; c.blink = blink_; c.reverse = reverse_;
    rows_[cy_][cx_] = c; mark_dirty(cy_);
    if (++cx_ >= cols_) newline();
  }
  static uint32_t decode_utf8(const uint8_t* d, size_t n, size_t& i) {
    uint8_t b = d[i]; int len = (b >= 0xF0) ? 4 : (b >= 0xE0) ? 3 : (b >= 0xC0) ? 2 : 0;
    if (!len || i + len > n) return 0;
    uint32_t cp = b & (0x7F >> len);
    for (int k = 1; k < len; ++k) {
      if ((d[i + k] & 0xC0) != 0x80) return 0;
      cp = (cp << 6) | (d[i + k] & 0x3F);
    }
    i += len - 1; return cp;
  }
  std::vector<int> params(int dflt) const {
    std::vector<int> out; int cur = -1;
    for (char ch : csi_) {
      if (ch >= '0' && ch <= '9') cur = (cur < 0 ? 0 : cur * 10) + (ch - '0');
      else if (ch == ';') { out.push_back(cur < 0 ? dflt : cur); cur = -1; }
    }
    out.push_back(cur < 0 ? dflt : cur);
    return out;
  }
  void apply_csi(char final_byte) {
    auto p = params(final_byte == 'm' ? 0 : 1);
    int a = p.empty() ? 1 : p[0];
    switch (final_byte) {
      case 'A': cy_ = cy_ - a < 0 ? 0 : cy_ - a; break;
      case 'B': cy_ += a; ensure_row(cy_); break;
      case 'C': cx_ = cx_ + a >= cols_ ? cols_ - 1 : cx_ + a; break;
      case 'D': cx_ = cx_ - a < 0 ? 0 : cx_ - a; break;
      case 'H': case 'f':
        cy_ = (a > 0 ? a - 1 : 0);
        cx_ = (p.size() > 1 && p[1] > 0) ? p[1] - 1 : 0;
        if (cx_ >= cols_) cx_ = cols_ - 1;
        ensure_row(cy_); break;
      case 'J':  // erase display (2 = all, 0 = cursor to end)
        if (a == 2) { rows_.clear(); ensure_row(cy_); mark_dirty(cy_); }
        else for (int y = cy_; y < rows(); ++y)
          for (int x = (y == cy_ ? cx_ : 0); x < cols_; ++x) rows_[y][x] = Cell{};
        break;
      case 'K':  // erase line (0 cursor->end, 1 start->cursor, 2 whole)
        ensure_row(cy_);
        for (int x = 0; x < cols_; ++x)
          if (a == 2 || (a == 0 && x >= cx_) || (a == 1 && x <= cx_))
            rows_[cy_][x] = Cell{};
        mark_dirty(cy_); break;
      case 'm': apply_sgr(p); break;
      default: break;  // unknown CSI: consumed, no effect (fail-closed)
    }
  }
  void apply_sgr(const std::vector<int>& p) {
    for (int v : p) {
      if (v == 0) { fg_ = 7; bg_ = 0; bold_ = blink_ = reverse_ = false; }
      else if (v == 1) bold_ = true;
      else if (v == 5) blink_ = true;
      else if (v == 7) reverse_ = true;
      else if (v == 22) bold_ = false;
      else if (v == 25) blink_ = false;
      else if (v == 27) reverse_ = false;
      else if (v >= 30 && v <= 37) fg_ = v - 30;
      else if (v >= 40 && v <= 47) bg_ = v - 40;
      else if (v >= 90 && v <= 97) fg_ = v - 90 + 8;
      else if (v >= 100 && v <= 107) bg_ = v - 100 + 8;
      else if (v == 39) fg_ = 7;
      else if (v == 49) bg_ = 0;
      // 38/48 (256/truecolour) intentionally NOT-SEATED in v1: dropped,
      // never misparsed as following parameters' colours. See MAGVS P-seat.
    }
  }
  int cols_, cx_ = 0, cy_ = 0, esc_ = 0;
  uint8_t fg_ = 7, bg_ = 0;
  bool bold_ = false, blink_ = false, reverse_ = false;
  std::string csi_;
  std::vector<std::vector<Cell>> rows_;
  std::vector<int> dirty_;
};

// ---- UART ingest. MECHANISM: fixed ring buffer (no allocation in the
// byte path); framed mode SOH(0x01) len payload XOR-checksum EOT(0x04)
// for noisy serial seats, raw mode feeds the grid directly. Baud is a
// validated config value only — opening a tty/USB-serial device is the
// platform seat (permission-gated), never this core's.
struct UartConfig { int baud = 115200; int data_bits = 8; int stop_bits = 1; char parity = 'N'; };
inline bool uart_config_valid(const UartConfig& c) {
  static const int kBauds[] = {9600,19200,38400,57600,115200,230400,460800,921600};
  bool baud_ok = false; for (int b : kBauds) baud_ok |= (c.baud == b);
  return baud_ok && c.data_bits >= 5 && c.data_bits <= 8 &&
         (c.stop_bits == 1 || c.stop_bits == 2) &&
         (c.parity == 'N' || c.parity == 'E' || c.parity == 'O');
}

class UartRing {
 public:
  static constexpr size_t kCap = 8192;
  bool push(uint8_t b) {
    if (count_ == kCap) { ++dropped_; return false; }  // drop newest, count it
    buf_[head_] = b; head_ = (head_ + 1) % kCap; ++count_; return true;
  }
  size_t drain_to(Grid& g, Encoding enc = Encoding::Cp437) {
    size_t n = 0;
    while (count_ > 0) {
      uint8_t b = buf_[tail_]; tail_ = (tail_ + 1) % kCap; --count_;
      g.feed(&b, 1, enc); ++n;
    }
    return n;
  }
  size_t size() const { return count_; }
  size_t dropped() const { return dropped_; }
 private:
  uint8_t buf_[kCap]{}; size_t head_ = 0, tail_ = 0, count_ = 0, dropped_ = 0;
};

inline std::vector<uint8_t> uart_frame(const std::vector<uint8_t>& payload) {
  std::vector<uint8_t> out{0x01, (uint8_t)payload.size()};
  uint8_t x = (uint8_t)payload.size();
  for (uint8_t b : payload) { out.push_back(b); x ^= b; }
  out.push_back(x); out.push_back(0x04); return out;
}
inline bool uart_unframe(const std::vector<uint8_t>& f, std::vector<uint8_t>& payload) {
  if (f.size() < 4 || f.front() != 0x01 || f.back() != 0x04) return false;
  size_t len = f[1];
  if (f.size() != len + 4) return false;
  uint8_t x = f[1];
  for (size_t i = 0; i < len; ++i) x ^= f[2 + i];
  if (x != f[2 + len]) return false;
  payload.assign(f.begin() + 2, f.begin() + 2 + len); return true;
}

// ---- Vulkan render plan (hardware-acceleration seat). MECHANISM: one
// instanced quad per non-blank cell (4 verts / 6 indices, atlas 16x16);
// only dirty rows re-upload. The NDK seat (src/jni_vulkan.cpp) turns this
// plan into VkBuffer uploads + one vkCmdDrawIndexed per frame; the plan
// itself is pure arithmetic and is courted in the chamber.
struct Instance { float x, y; uint32_t glyph; uint8_t fg, bg, flags, pad; };
struct RenderPlan {
  std::vector<Instance> instances;
  size_t vertices() const { return instances.size() * 4; }
  size_t indices() const { return instances.size() * 6; }
  size_t upload_bytes() const { return instances.size() * sizeof(Instance); }
};
inline RenderPlan plan_render(const Grid& g, bool dirty_only) {
  RenderPlan plan;
  auto emit_row = [&](int y) {
    for (int x = 0; x < g.cols(); ++x) {
      const Cell& c = g.at(x, y);
      if (c.glyph == ' ' && c.bg == 0 && !c.reverse) continue;  // blank: no quad
      uint8_t fg = c.reverse ? c.bg : c.fg, bg = c.reverse ? c.fg : c.bg;
      if (c.bold && fg < 8) fg += 8;  // bold-bright, classic ANSI dress
      plan.instances.push_back({(float)x, (float)y, c.glyph, fg, bg,
          (uint8_t)((c.bold ? 1 : 0) | (c.blink ? 2 : 0)), 0});
    }
  };
  if (dirty_only) { for (int y : g.dirty_rows()) emit_row(y); }
  else for (int y = 0; y < g.rows(); ++y) emit_row(y);
  return plan;
}

// ---- Device gate: the chamber boundary, in code. MECHANISM: fail-closed
// verdicts; SM-S166V (the founder's locked Verizon unit) is excluded by
// name, any Knox-spent / rooted / bootloader-unlocked seat is refused,
// unlocked test variants B/E/M may run, everything else is chamber-only.
enum class Verdict { AllowTestUnit, ChamberOnly, ExcludeSmS166v, RefuseKnoxSpent, RefuseRootOrUnlock };
struct DeviceInfo {
  std::string model;            // e.g. "SM-A166B"; "" = chamber/host
  bool knox_warranty_void = false;
  bool rooted = false;
  bool bootloader_locked = true;
};
inline Verdict gate(const DeviceInfo& d) {
  if (d.model == "SM-S166V") return Verdict::ExcludeSmS166v;   // his handset: never
  if (d.knox_warranty_void) return Verdict::RefuseKnoxSpent;   // fuse spent: no seat
  if (d.rooted || !d.bootloader_locked) return Verdict::RefuseRootOrUnlock;
  if (d.model == "SM-A166B" || d.model == "SM-A166E" || d.model == "SM-A166M")
    return Verdict::AllowTestUnit;                             // dedicated test unit only
  return Verdict::ChamberOnly;                                 // unknown/host: chamber
}
inline const char* verdict_name(Verdict v) {
  switch (v) {
    case Verdict::AllowTestUnit: return "ALLOW-TEST-UNIT";
    case Verdict::ChamberOnly: return "CHAMBER-ONLY";
    case Verdict::ExcludeSmS166v: return "EXCLUDE-SM-S166V";
    case Verdict::RefuseKnoxSpent: return "REFUSE-KNOX-SPENT";
    case Verdict::RefuseRootOrUnlock: return "REFUSE-ROOT-OR-UNLOCK";
  }
  return "?";
}

}  // namespace damn
// 93 — Live, Love, and let Love, Live.
