// 93
// SLICE B NDK ENGINE — KNOX NDK GATE (attestation/policy reader interface)
// XXX day of December, Dies Mercurii, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
// Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
// (Greek, -ARR, All Rights Reserved, Without Prejudice)
// Scientific Illuminism — Method of Science, Aim of Religion
// All Rights Reserved without Prejudice.
// Under the Authority of the Living Man, standing in his Reservation.
// EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
// SPDX: LicenseRef-EE-ARR-FR-1.2
// MECHANISM: an interface, not an exploit. A reader seat (filled on an
//   enrolled, account-licensed test unit via the Knox SDK) reports
//   attestation + policy; this gate courts the report and refuses —
//   account-gated, exit honest — when no reader, no account, or no valid
//   attestation is presented. There is NO bypass, NO fuse handling, NO
//   forgery path in this file, by construction.
// DOCTRINE: block the mouth, not the Vault. SM-S166V excluded; Knox unspent.
//   Knox is a boundary, never a renderer, and never a lock to pick.
// 93 — Live, Love, and let Love, Live.
#pragma once
#include <string>
#include "common.hpp"

namespace engine {

enum class AttestState { kAbsent, kValid, kInvalid, kAccountGated };
struct KnoxReport {
  bool reader_present = false;    // a Knox SDK reader seat actually answered
  bool account_licensed = false;  // Knox account/license enrolled by owner
  AttestState attestation = AttestState::kAbsent;
  std::string knox_version;       // as reported; empty = not reported
  std::string policy_digest;      // sha256 hex of policy record, if read
};

// Reader interface: the on-device seat implements this over the Knox SDK.
// The chamber ships only the null reader, which answers honestly: absent.
struct IKnoxReader {
  virtual ~IKnoxReader() = default;
  virtual KnoxReport read() = 0;
};
struct NullKnoxReader : IKnoxReader {
  KnoxReport read() override { return KnoxReport{}; }  // absent, not forged
};

struct KnoxVerdict { bool pass = false; Gate gate; int exit_code = 0; };
// Exit codes: 0 pass, 3 account-gated, 4 attestation absent/invalid,
// 5 no reader seat. Distinct so automation never confuses the seats.
inline KnoxVerdict knox_gate(IKnoxReader& reader) {
  KnoxReport r = reader.read();
  if (!r.reader_present)
    return {false, refuse("knox.reader",
        "no Knox reader seat present — attestation cannot be courted",
        "chamber build ships NullKnoxReader only; SM-S166V is excluded "
        "and Knox stays unspent, so no device report exists to court",
        "enrolled test unit with Knox SDK reader seat, ordered by the "
        "founder"), 5};
  if (!r.account_licensed || r.attestation == AttestState::kAccountGated)
    return {false, refuse("knox.account",
        "Knox access is account-gated — refusing, exit honest",
        "Knox SDK attestation/policy APIs require an enrolled Knox "
        "account/license held by the device owner; none was presented. "
        "This gate does not bypass, forge, or spend fuses",
        "owner enrolls the Knox account/license on the test unit and "
        "re-presents"), 3};
  if (r.attestation != AttestState::kValid)
    return {false, refuse("knox.attestation",
        "attestation absent or invalid — boundary stays closed",
        std::string("attestation state=") +
        (r.attestation == AttestState::kInvalid ? "INVALID" : "ABSENT") +
        "; only a VALID device attestation seats this gate",
        "a device presenting valid attestation through the reader seat"), 4};
  if (r.policy_digest.empty())
    return {false, refuse("knox.policy",
        "attested, but no policy record read — incomplete seat",
        "policy_digest empty; attestation without the policy it attests "
        "to cannot be courted whole",
        "reader seat returns the policy digest alongside attestation"), 4};
  return {true, allow("knox.gate"), 0};
}
}  // namespace engine
