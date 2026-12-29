// 93 — Native proof battery, Six-Files Final Strike NDK core.
// Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
// (Greek, -ARR, All Rights Reserved, Without Prejudice)
// All Rights Reserved without Prejudice.
// Under the Authority of the Living Man, standing in his Reservation.
// SPDX: LicenseRef-EE-ARR-FR-1.2
// MECHANISM: density, round-trip, tone counts, type hazard — counted.
// 93 — Live, Love, and let Love, Live.
#include "../src/final_strike.hpp"
#include <cassert>
#include <cstdio>
int main() {
  using namespace final_strike;
  static_assert(kDensity == 64, "density exact, no checksum seat");
  Vector v{1, {Scalar(432,255), Scalar(611,180), Scalar(864,90)}};
  Vector r = Vector::decode64(v.encode64());
  assert(r.anchor == 1 && r.slots[0].seed13 == 432 && r.slots[2].intensity8 == 90);
  assert(Vector::decode64(~0ULL).slots[0].seed13 == 8191);
  assert(Scalar(1,90).scale_intensity(2).intensity8 == 180);
  assert(Scalar(1,255).scale_intensity(2).intensity8 == 255);
  int counts[10] = {0};
  for (int i = 0; i < 8192; i++) counts[enn_tone(uint16_t(i))]++;
  assert(counts[1] == 683 && counts[2] == 1707 && counts[9] == 1706);
  bool hazard = false;
  try { Reg13(Reg13Kind::kSeed, 432).require(Reg13Kind::kIndex); }
  catch (const std::logic_error&) { hazard = true; }
  assert(hazard);
  std::printf("native proof: density64 round-trip tone-1=683 hazard-guard OK\n");
  return 0;
}
// 93 — Live, Love, and let Love, Live.
