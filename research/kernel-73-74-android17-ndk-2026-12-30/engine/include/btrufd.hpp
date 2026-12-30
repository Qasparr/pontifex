// 93
// SLICE B NDK ENGINE — BTRUFD MANIFEST LAYER (snapshot / rollback court)
// XXX day of December, Dies Mercurii, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
// Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
// (Greek, -ARR, All Rights Reserved, Without Prejudice)
// Scientific Illuminism — Method of Science, Aim of Religion
// All Rights Reserved without Prejudice.
// Under the Authority of the Living Man, standing in his Reservation.
// EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
// SPDX: LicenseRef-EE-ARR-FR-1.2
// MECHANISM: BTRUFD is a byte-exact founder coinage; NO expansion of record
//   exists and none is invented here — expansion is NOT-SEATED, his pen.
//   Built seat: a BTRFS-backed snapshot/rollback MANIFEST layer — subvolume
//   snapshot plans (command lines as data, never executed here), a
//   hash-chained attestation ledger (SHA-256), a rollback gate, and a
//   dry-run executor that refuses any real mount/snapshot without an
//   enrolled test-unit seat.
// DOCTRINE: plan in the chamber, execute only where seated. A manifest that
//   cannot verify its own chain attests nothing.
// 93 — Live, Love, and let Love, Live.
#pragma once
#include <cstdint>
#include <string>
#include <vector>
#include "common.hpp"

namespace engine {

struct ManifestEntry {
  uint64_t seq = 0;
  std::string subvolume;        // e.g. "@" / "@home" (plan data only)
  std::string snapshot_name;    // deterministic: seq + content hash dress
  std::string content_digest;   // sha256 hex of the attested payload record
  std::string prev_hash;        // chain link; genesis = 64 zeroes
  std::string entry_hash;       // sha256(prev|seq|subvolume|snapshot|digest)
};

inline std::string entry_seal(const ManifestEntry& e) {
  return sha256_hex(e.prev_hash + "|" + std::to_string(e.seq) + "|" +
                    e.subvolume + "|" + e.snapshot_name + "|" + e.content_digest);
}

class BtrufdManifest {
 public:
  // Append an attested snapshot record. Snapshot name is derived, never
  // free-typed, so plan and ledger cannot drift apart.
  const ManifestEntry& attest(const std::string& subvolume,
                              const std::string& payload_record) {
    ManifestEntry e;
    e.seq = entries_.size();
    e.subvolume = subvolume;
    e.content_digest = sha256_hex(payload_record);
    e.snapshot_name = "btrufd-" + std::to_string(e.seq) + "-" +
                      e.content_digest.substr(0, 12);
    e.prev_hash = entries_.empty() ? std::string(64, '0')
                                   : entries_.back().entry_hash;
    e.entry_hash = entry_seal(e);
    entries_.push_back(e);
    return entries_.back();
  }
  const std::vector<ManifestEntry>& entries() const { return entries_; }
  // Whole-chain verification: seq, linkage, and every seal recomputed.
  Gate verify() const {
    std::string prev(64, '0');
    for (size_t i = 0; i < entries_.size(); ++i) {
      const auto& e = entries_[i];
      if (e.seq != i || e.prev_hash != prev || e.entry_hash != entry_seal(e))
        return refuse("btrufd.verify",
            "attestation chain broken at seq " + std::to_string(i),
            "recomputed seal/linkage disagrees with the recorded entry; "
            "a tampered or reordered ledger attests nothing",
            "restore the ledger from a verified copy; re-attest forward "
            "only — never rewrite history");
      prev = e.entry_hash;
    }
    return allow("btrufd.verify");
  }
  // Snapshot plan as data: the exact command lines a seated executor WOULD
  // run. This layer runs none of them.
  std::vector<std::string> snapshot_plan(const ManifestEntry& e,
                                         const std::string& mount_root) const {
    return {"btrfs subvolume snapshot -r " + mount_root + "/" + e.subvolume +
            " " + mount_root + "/.snapshots/" + e.snapshot_name,
            "btrfs subvolume sync " + mount_root + "/.snapshots/" +
            e.snapshot_name};
  }
  // Rollback gate: chain must verify, target must exist in the ledger,
  // and a test-unit seat must be enrolled. All three, or refusal proven.
  Gate rollback_gate(uint64_t target_seq, bool test_unit_seated) const {
    Gate v = verify();
    if (v.refused) return v;
    if (target_seq >= entries_.size())
      return refuse("btrufd.rollback", "rollback target not in the ledger",
          "target seq=" + std::to_string(target_seq) + " ledger holds " +
          std::to_string(entries_.size()) + " entries",
          "attest the target first, or name a seated seq");
    if (!test_unit_seated)
      return refuse("btrufd.rollback",
          "no enrolled test-unit seat — rollback is device-gated",
          "chamber boundary: SM-S166V excluded, Knox unspent, no flash/"
          "root/device claim; this layer plans, it does not execute",
          "enroll a test unit by the founder's order, then re-present");
    return allow("btrufd.rollback");
  }
 private:
  std::vector<ManifestEntry> entries_;
};

// Dry-run executor: prints the plan; refuses real execution without seat.
// There is deliberately no code path here that mounts or snapshots.
struct DryRunResult { bool executed = false; std::vector<std::string> plan; Gate gate; };
inline DryRunResult btrufd_dry_run(const std::vector<std::string>& plan,
                                   bool want_real_execution,
                                   bool test_unit_seated) {
  if (want_real_execution && !test_unit_seated)
    return {false, plan, refuse("btrufd.executor",
        "real mount/snapshot refused — dry-run only in the chamber",
        "no test-unit seat enrolled; executing btrfs commands against a "
        "live filesystem from this layer would break the chamber boundary",
        "enrolled test unit + founder order naming the target filesystem")};
  if (want_real_execution && test_unit_seated)
    return {false, plan, refuse("btrufd.executor",
        "seat noted, but this build still executes nothing",
        "Slice B is compile+validate only; the executor seat is a later, "
        "separately ordered strike",
        "a follow-on order seating the executor on the test unit")};
  return {false, plan, allow("btrufd.executor.dry-run")};
}
}  // namespace engine
