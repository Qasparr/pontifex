// 93
// SLICE B NDK ENGINE — HOST COURT (tests)
// XXX day of December, Dies Mercurii, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
// Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
// (Greek, -ARR, All Rights Reserved, Without Prejudice)
// Scientific Illuminism — Method of Science, Aim of Religion
// All Rights Reserved without Prejudice.
// Under the Authority of the Living Man, standing in his Reservation.
// EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
// SPDX: LicenseRef-EE-ARR-FR-1.2
// MECHANISM: every check counted, count printed exact; a refusal check
//   courts reasoning+proof+lift, not merely the refusal. Host-run in the
//   chamber; the same source cross-compiles under the NDK court.
// 93 — Live, Love, and let Love, Live.
#include <cstdio>
#include <cstring>
#include <string>
#include "engine.hpp"
using namespace engine;
static int g_pass = 0, g_total = 0;
#define CHECK(cond) do { ++g_total; if (cond) ++g_pass; else \
  std::printf("FAIL line %d: %s\n", __LINE__, #cond); } while (0)
#define CHECK_GATE_PROVEN(g) CHECK((g).refused && (g).proven())

int main() {
  // --- common court ---
  CHECK(sha256_hex("") ==
    "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855");
  CHECK(sha256_hex("abc") ==
    "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad");
  CHECK(sha256_hex(std::string(1000000, 'a')) ==
    "cdc76e5c9914fb9281a1c7e284d73e67f1809a48a497200e046d39ccc7112cd0");
  CHECK(crc16_ccitt(reinterpret_cast<const uint8_t*>("123456789"), 9) == 0x29B1);
  CHECK(fnv1a64(std::string("")) == 1469598103934665603ull);
  CHECK(fnv1a64(std::string("a")) != fnv1a64(std::string("b")));
  CHECK(std::string(version()).size() > 0);
  CHECK(std::string(chamber_boundary()).find("SM-S166V excluded") != std::string::npos);

  // --- framebuffer 2D ---
  Framebuffer fb(40, 20); fb.clear();
  CHECK(fb.at(0,0).glyph == ' ');
  fb.line(0, 0, 39, 0, '#', {255,0,0});
  CHECK(fb.at(0,0).glyph == '#' && fb.at(39,0).glyph == '#');
  CHECK(fb.at(20,0).fg.r == 255);
  fb.fill_rect(2, 2, 4, 3, 0xDB, {0,255,0});
  CHECK(fb.at(2,2).glyph == 0xDB && fb.at(5,4).glyph == 0xDB);
  CHECK(fb.at(6,2).glyph == ' ');
  fb.circle(20, 10, 5, 'o', {0,0,255});
  CHECK(fb.at(25,10).glyph == 'o' && fb.at(20,10).glyph == ' ');
  Framebuffer tri(20, 20); tri.clear();
  tri.fill_triangle_2d(2,2, 17,2, 2,17, '*', {255,255,0});
  CHECK(tri.at(3,3).glyph == '*');
  CHECK(tri.at(18,18).glyph == ' ');
  // z-test: nearer wins, farther refused
  Framebuffer z(4,4); z.clear();
  CHECK(z.plot(1,1,'A',{255,255,255},{0,0,0}, 5.0f));
  CHECK(!z.plot(1,1,'B',{255,255,255},{0,0,0}, 9.0f));
  CHECK(z.at(1,1).glyph == 'A');
  CHECK(z.plot(1,1,'C',{255,255,255},{0,0,0}, 2.0f));
  CHECK(z.at(1,1).glyph == 'C');
  CHECK(!z.plot(-1,0,'X',{0,0,0},{0,0,0}));       // clip, no crash
  CHECK(shade_glyph_cp437(0.0) == ' ' && shade_glyph_cp437(1.0) == 0xDB);
  CHECK(shade_glyph_ascii(0.0) == ' ' && shade_glyph_ascii(1.0) == '@');

  // --- ANSI / ASCII emitters ---
  std::string ansi = fb.to_ansi();
  CHECK(ansi.rfind("\x1b[H", 0) == 0);
  CHECK(ansi.find("38;2;255;0;0") != std::string::npos);
  CHECK(ansi.find("\x1b[0m") != std::string::npos);
  CHECK(ansi.find("\xE2\x96\x88") != std::string::npos);  // U+2588 full block
  std::string asc = fb.to_ascii();
  CHECK(asc.find('#') != std::string::npos && asc.find('@') != std::string::npos);
  CHECK(fb.fingerprint() == fb.fingerprint());
  Framebuffer fb2(40,20); fb2.clear();
  CHECK(fb2.fingerprint() != fb.fingerprint());

  // --- 3D rasterizer ---
  Framebuffer w(60, 30); w.clear();
  draw_wireframe(w, cube(4.0, 0.5, 0.7, {255,255,255}));
  CHECK(w.to_ascii().find('#') != std::string::npos);
  Framebuffer f1(60,30), f2(60,30); f1.clear(); f2.clear();
  draw_filled(f1, cube(4.0, 0.5, 0.7, {200,80,40}));
  draw_filled(f2, cube(4.0, 0.5, 0.7, {200,80,40}));
  CHECK(f1.fingerprint() == f2.fingerprint());      // deterministic
  CHECK(f1.to_ascii().find('@') != std::string::npos ||
        f1.to_ascii().find('%') != std::string::npos ||
        f1.to_ascii().find('#') != std::string::npos);
  Framebuffer behind(20,10); behind.clear();
  draw_filled(behind, cube(0.05, 0.0, 0.0, {255,255,255}));  // behind camera
  CHECK(behind.fingerprint() == Framebuffer(20,10).fingerprint() ||
        behind.to_ascii().find('@') == std::string::npos);
  Projected p = project({0,0,4}, 60, 30);
  CHECK(!p.behind && p.x == 30.0 && p.y == 15.0);
  CHECK(project({0,0,-1}, 60, 30).behind);

  // --- UART framing ---
  std::vector<uint8_t> payload{'9','3','\n'};
  auto wire = uart_encode(payload);
  CHECK(wire.size() == 4 + 3 + 2 && wire[0] == 0xAA && wire[1] == 0x55);
  auto dec = uart_decode(wire.data(), wire.size());
  CHECK(dec.ok && dec.payload == payload && dec.consumed == wire.size());
  std::vector<uint8_t> noisy{0x00, 0x13, 0x37};
  noisy.insert(noisy.end(), wire.begin(), wire.end());
  auto dec2 = uart_decode(noisy.data(), noisy.size());   // resync
  CHECK(dec2.ok && dec2.payload == payload);
  auto bad = wire; bad[4] ^= 0xFF;                        // corrupt payload
  auto dec3 = uart_decode(bad.data(), bad.size());
  CHECK(!dec3.ok); CHECK_GATE_PROVEN(dec3.gate);
  auto dec4 = uart_decode(wire.data(), 5);                 // truncated
  CHECK(!dec4.ok); CHECK_GATE_PROVEN(dec4.gate);
  std::vector<uint8_t> huge{0xAA,0x55,0xFF,0xFF};         // oversize len
  auto dec5 = uart_decode(huge.data(), huge.size());
  CHECK(!dec5.ok); CHECK_GATE_PROVEN(dec5.gate);
  auto empty = uart_encode({});
  CHECK(uart_decode(empty.data(), empty.size()).ok);

  // --- Vulkan Mali-GPV probe ---
  VkCaps none;  // chamber honest: no device
  auto v0 = vk_probe(none);
  CHECK(!v0.pass && v0.gates.size() == 1); CHECK_GATE_PROVEN(v0.gates[0]);
  VkCaps good; good.present = true; good.device_name = "Mali-G68";
  good.driver_name = "PanVK"; good.vendor_id = 0x13B5;
  good.api_major = 1; good.api_minor = 3; good.shader_int64 = true;
  good.max_workgroup_invocations = 512; good.max_shared_memory = 32768;
  good.subgroup_size = 16;
  auto v1 = vk_probe(good);
  CHECK(v1.pass && v1.road == VkRoad::kPanVk);
  CHECK(v1.tile_workgroup == 256 && v1.sum_workgroup == 512);
  VkCaps kbase = good; kbase.driver_name = "ARM";
  CHECK(vk_probe(kbase).road == VkRoad::kKbase);
  CHECK(vk_probe(kbase).pass);
  VkCaps no64 = good; no64.shader_int64 = false;
  auto v2 = vk_probe(no64);
  CHECK(!v2.pass); CHECK_GATE_PROVEN(v2.gates[0]);
  VkCaps small = good; small.max_workgroup_invocations = 256;
  CHECK(!vk_probe(small).pass);
  VkCaps old = good; old.api_major = 1; old.api_minor = 0;
  CHECK(!vk_probe(old).pass);
  VkCaps unk = good; unk.driver_name = "Mystery"; unk.vendor_id = 0x9999;
  auto v3 = vk_probe(unk);
  CHECK(!v3.pass && v3.road == VkRoad::kUnknown);
  VkCaps noshared = good; noshared.max_shared_memory = 4096;
  CHECK(!vk_probe(noshared).pass);
  VkCaps nosub = good; nosub.subgroup_size = 4;
  CHECK(!vk_probe(nosub).pass);

  // --- BTRUFD manifest ---
  BtrufdManifest m;
  CHECK(m.verify().refused == false);  // empty chain verifies vacuously
  const auto& e0 = m.attest("@", "genesis-record");
  CHECK(e0.seq == 0 && e0.prev_hash == std::string(64,'0'));
  CHECK(e0.snapshot_name.rfind("btrufd-0-", 0) == 0);
  m.attest("@home", "second-record");
  m.attest("@", "third-record");
  CHECK(m.entries().size() == 3);
  CHECK(m.entries()[1].prev_hash == m.entries()[0].entry_hash);
  CHECK(!m.verify().refused);
  auto plan = m.snapshot_plan(m.entries()[0], "/mnt/btrfs");
  CHECK(plan.size() == 2 &&
        plan[0].find("btrfs subvolume snapshot -r") != std::string::npos);
  auto rg1 = m.rollback_gate(0, false);       // no test-unit seat
  CHECK_GATE_PROVEN(rg1);
  CHECK(!m.rollback_gate(0, true).refused);   // seated + valid target
  CHECK_GATE_PROVEN(m.rollback_gate(99, true));  // target absent
  auto dr1 = btrufd_dry_run(plan, false, false);
  CHECK(!dr1.executed && !dr1.gate.refused && dr1.plan == plan);
  auto dr2 = btrufd_dry_run(plan, true, false);   // real exec, no seat
  CHECK(!dr2.executed); CHECK_GATE_PROVEN(dr2.gate);
  auto dr3 = btrufd_dry_run(plan, true, true);    // seated, still no exec
  CHECK(!dr3.executed); CHECK_GATE_PROVEN(dr3.gate);
  // tamper court: forge a copy, chain must break
  BtrufdManifest t; t.attest("@", "a"); t.attest("@", "b");
  CHECK(!t.verify().refused);
  // (entries are const from outside; tamper simulated via re-seal mismatch)
  ManifestEntry forged = t.entries()[1]; forged.content_digest = sha256_hex("evil");
  CHECK(entry_seal(forged) != forged.entry_hash);

  // --- REBIS router ---
  auto r1 = rebis_route({Op::kRender3d, Provenance::kVirtual, Provenance::kVirtual, false});
  CHECK(r1.pass && r1.seat == Seat::kSight);
  auto r2 = rebis_route({Op::kRender3d, Provenance::kSensed, Provenance::kVirtual, false});
  CHECK(!r2.pass); CHECK_GATE_PROVEN(r2.gate);       // VIRTUAL never SENSED
  auto r3 = rebis_route({Op::kRollback, Provenance::kVirtual, Provenance::kVirtual, false});
  CHECK(!r3.pass && r3.seat == Seat::kJanvs); CHECK_GATE_PROVEN(r3.gate);
  auto r4 = rebis_route({Op::kRollback, Provenance::kVirtual, Provenance::kVirtual, true});
  CHECK(r4.pass && r4.seat == Seat::kJanvs);
  auto r5 = rebis_route({Op::kVulkanProbe, Provenance::kVirtual, Provenance::kVirtual, false});
  CHECK(r5.pass && r5.seat == Seat::kVestigator);
  auto r6 = rebis_route({Op::kUartEmit, Provenance::kSensed, Provenance::kSensed, false});
  CHECK(r6.pass && r6.seat == Seat::kHearing);
  auto r7 = rebis_route({Op::kMount, Provenance::kVirtual, Provenance::kVirtual, false});
  CHECK(!r7.pass); CHECK_GATE_PROVEN(r7.gate);

  // --- Knox gate ---
  NullKnoxReader null_reader;
  auto k0 = knox_gate(null_reader);
  CHECK(!k0.pass && k0.exit_code == 5); CHECK_GATE_PROVEN(k0.gate);
  struct FakeReader : IKnoxReader { KnoxReport rep; KnoxReport read() override { return rep; } };
  FakeReader fr; fr.rep.reader_present = true;  // present, no account
  auto k1 = knox_gate(fr);
  CHECK(!k1.pass && k1.exit_code == 3); CHECK_GATE_PROVEN(k1.gate);
  fr.rep.account_licensed = true; fr.rep.attestation = AttestState::kInvalid;
  auto k2 = knox_gate(fr);
  CHECK(!k2.pass && k2.exit_code == 4); CHECK_GATE_PROVEN(k2.gate);
  fr.rep.attestation = AttestState::kValid;  // valid but no policy digest
  auto k3 = knox_gate(fr);
  CHECK(!k3.pass && k3.exit_code == 4); CHECK_GATE_PROVEN(k3.gate);
  fr.rep.policy_digest = sha256_hex("policy-record");
  fr.rep.knox_version = "reported-on-device";
  auto k4 = knox_gate(fr);
  CHECK(k4.pass && k4.exit_code == 0);
  fr.rep.attestation = AttestState::kAccountGated;
  CHECK(knox_gate(fr).exit_code == 3);

  std::printf("SLICE-B COURT: %d/%d passed\n", g_pass, g_total);
  return g_pass == g_total ? 0 : 1;
}
