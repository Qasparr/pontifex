// 93
// DAMN NFO VIEWER — chamber tests (host only; no device touched)
// XXIX day of December, Dies Martis, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
// Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
// (Greek, -ARR, All Rights Reserved, Without Prejudice)
// Scientific Illuminism — Method of Science, Aim of Religion
// All Rights Reserved without Prejudice.
// Under the Authority of the Living Man, standing in his Reservation.
// EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
// SPDX: LicenseRef-EE-ARR-FR-1.2
// MECHANISM: every claim in the MAGVS court that can be measured is
//   measured here; a red test falsifies its seat. Build:
//   g++ -std=c++17 -Wall -Wextra -O2 tests/test_damn_nfo.cpp -o /tmp/test_damn
// DOCTRINE: proof over claim; the SM-S166V exclusion and Knox-unspent
//   boundary are asserted, not merely printed.
// 93 — Live, Love, and let Love, Live.
#include "../src/damn_nfo.hpp"
#include <cstdio>
using namespace damn;
static int fails = 0, total = 0;
#define CHECK(cond) do { ++total; if (!(cond)) { ++fails; \
  std::printf("FAIL line %d: %s\n", __LINE__, #cond); } } while (0)

int main() {
  // CP437 dress: block, shade, box-drawing seats
  CHECK(cp437_to_unicode('A') == 'A');
  CHECK(cp437_to_unicode(0xDB) == 0x2588);  // full block
  CHECK(cp437_to_unicode(0xB0) == 0x2591);  // light shade
  CHECK(cp437_to_unicode(0xC4) == 0x2500);  // horizontal line
  CHECK(cp437_to_unicode(0xFF) == 0x00A0);  // NBSP

  // ASCII + wrap at 80
  { Grid g(4); g.feed(std::string("abcdef"));
    CHECK(g.rows() == 2); CHECK(g.at(0,1).glyph == 'e'); }

  // ANSI SGR: bold red on blue, then reset
  { Grid g; g.feed(std::string("\x1b[1;31;44mX\x1b[0mY"));
    CHECK(g.at(0,0).glyph == 'X' && g.at(0,0).fg == 1 && g.at(0,0).bg == 4 && g.at(0,0).bold);
    CHECK(g.at(1,0).glyph == 'Y' && g.at(1,0).fg == 7 && g.at(1,0).bg == 0 && !g.at(1,0).bold); }

  // Bright colours + reverse + blink
  { Grid g; g.feed(std::string("\x1b[92;5;7mZ"));
    CHECK(g.at(0,0).fg == 10 && g.at(0,0).blink && g.at(0,0).reverse); }

  // Cursor addressing + erase line
  { Grid g; g.feed(std::string("hello\x1b[1;1H\x1b[2KQ"));
    CHECK(g.at(0,0).glyph == 'Q'); CHECK(g.at(1,0).glyph == ' '); }

  // Unknown / hostile CSI consumed whole, no glyph smuggled
  { Grid g; g.feed(std::string("\x1b[?25lA\x1b[999zB"));
    CHECK(g.at(0,0).glyph == 'A'); CHECK(g.at(1,0).glyph == 'B'); }

  // CP437 .nfo bytes through the grid
  { Grid g; const uint8_t nfo[] = {0xDB, 0xB0, 0xC4, '\n', 0xB3};
    g.feed(nfo, sizeof nfo);
    CHECK(g.at(0,0).glyph == 0x2588); CHECK(g.at(0,1).glyph == 0x2502); }

  // UTF-8 seat
  { Grid g; g.feed(std::string("\xCE\xA9"), Encoding::Utf8);  // Omega
    CHECK(g.at(0,0).glyph == 0x03A9); }

  // UART config validation
  CHECK(uart_config_valid({115200,8,1,'N'}));
  CHECK(!uart_config_valid({12345,8,1,'N'}));
  CHECK(!uart_config_valid({115200,9,1,'N'}));

  // UART ring -> grid, drop counting at capacity
  { UartRing r; Grid g; for (char c : std::string("UART")) r.push((uint8_t)c);
    CHECK(r.drain_to(g) == 4); CHECK(g.at(0,0).glyph == 'U');
    UartRing big; size_t ok = 0;
    for (size_t i = 0; i < UartRing::kCap + 10; ++i) ok += big.push('x') ? 1 : 0;
    CHECK(ok == UartRing::kCap); CHECK(big.dropped() == 10); }

  // Framed UART: round-trip + corruption refused
  { auto f = uart_frame({'D','A','M','N'}); std::vector<uint8_t> p;
    CHECK(uart_unframe(f, p) && p.size() == 4 && p[0] == 'D');
    f[2] ^= 0xFF; CHECK(!uart_unframe(f, p)); }

  // Vulkan plan: blanks skipped, bold-bright, dirty-row upload smaller
  { Grid g; g.feed(std::string("\x1b[1;31mAB\nC"));
    auto full = plan_render(g, false);
    CHECK(full.instances.size() == 3);
    CHECK(full.vertices() == 12 && full.indices() == 18);
    CHECK(full.instances[0].fg == 9);  // bold red -> bright red
    g.clear_dirty(); g.feed(std::string("\x1b[2;2HD"));
    auto dirty = plan_render(g, true);
    CHECK(dirty.instances.size() == 2);            // row 2 only: C, D
    CHECK(dirty.upload_bytes() < full.upload_bytes() + sizeof(Instance)); }

  // THE BOUNDARY: SM-S166V excluded, Knox unspent, test unit allowed
  CHECK(gate({"SM-S166V", false, false, true}) == Verdict::ExcludeSmS166v);
  CHECK(gate({"SM-S166V", true, true, false}) == Verdict::ExcludeSmS166v);
  CHECK(gate({"SM-A166B", true, false, true}) == Verdict::RefuseKnoxSpent);
  CHECK(gate({"SM-A166B", false, true, true}) == Verdict::RefuseRootOrUnlock);
  CHECK(gate({"SM-A166B", false, false, false}) == Verdict::RefuseRootOrUnlock);
  CHECK(gate({"SM-A166B", false, false, true}) == Verdict::AllowTestUnit);
  CHECK(gate({"SM-A166E", false, false, true}) == Verdict::AllowTestUnit);
  CHECK(gate({"SM-A166M", false, false, true}) == Verdict::AllowTestUnit);
  CHECK(gate({"", false, false, true}) == Verdict::ChamberOnly);
  CHECK(gate({"SM-X999Z", false, false, true}) == Verdict::ChamberOnly);

  std::printf("%d/%d checks passed\n", total - fails, total);
  return fails ? 1 : 0;
}
// 93 — Live, Love, and let Love, Live.
