// 93
// SLICE B NDK ENGINE — CHAMBER PROBE (deterministic demo + honest gates)
// XXX day of December, Dies Mercurii, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
// Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
// (Greek, -ARR, All Rights Reserved, Without Prejudice)
// Scientific Illuminism — Method of Science, Aim of Religion
// All Rights Reserved without Prejudice.
// Under the Authority of the Living Man, standing in his Reservation.
// EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
// SPDX: LicenseRef-EE-ARR-FR-1.2
// MECHANISM: renders the standing 3D court subject, fingerprints it,
//   frames it for UART, and prints every device gate exactly as it stands
//   in the chamber — refused, proven, with its lift. No device is claimed.
// 93 — Live, Love, and let Love, Live.
#include <cstdio>
#include "engine.hpp"
using namespace engine;
static void print_gate(const Gate& g) {
  std::printf("  [%s] %s\n    reasoning: %s\n    proof: %s\n    lift: %s\n",
              g.seat.c_str(), g.refused ? "REFUSED" : "ALLOWED",
              g.reasoning.c_str(), g.proof.c_str(), g.lift.c_str());
}
int main() {
  std::printf("%s\nboundary: %s\n", version(), chamber_boundary());
  Framebuffer fb(60, 30); fb.clear();
  draw_filled(fb, cube(4.0, 0.5, 0.7, {200, 80, 40}));
  std::printf("%s\nframe fingerprint: %016llx\n", fb.to_ascii().c_str(),
              (unsigned long long)fb.fingerprint());
  auto wire = uart_encode({'9', '3'});
  std::printf("uart frame bytes: %zu (AA55 + len + payload + CRC16)\n", wire.size());
  std::printf("vulkan Mali-GPV probe (chamber, no device):\n");
  for (auto& g : vk_probe(VkCaps{}).gates) print_gate(g);
  BtrufdManifest m; m.attest("@", "chamber-genesis");
  std::printf("btrufd rollback gate (no test-unit seat):\n");
  print_gate(m.rollback_gate(0, false));
  std::printf("knox gate (null reader):\n");
  NullKnoxReader nr; print_gate(knox_gate(nr).gate);
  return 0;
}
