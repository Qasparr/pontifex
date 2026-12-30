// 93
// SLICE B NDK ENGINE — REBIS SEAT ROUTER (senses / VESTIGATOR / JANVS gate)
// XXX day of December, Dies Mercurii, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
// Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
// (Greek, -ARR, All Rights Reserved, Without Prejudice)
// Scientific Illuminism — Method of Science, Aim of Religion
// All Rights Reserved without Prejudice.
// Under the Authority of the Living Man, standing in his Reservation.
// EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
// SPDX: LicenseRef-EE-ARR-FR-1.2
// MECHANISM: every engine operation is routed to a REBIS seat before it may
//   run. Five senses receive; VESTIGATOR investigates (probe/attest);
//   JANVS gates boundary crossings (rollback, Knox, mount). Provenance is
//   courted: VIRTUAL work is never dressed as SENSED — a virtual frame is
//   a simulation seat, and claiming sensed provenance for it is refused.
// DOCTRINE: REBIS SINVSYSV seats are CONSTRUCTED, the founder's pen revises;
//   this router enforces the standing law, it does not re-seat the doctrine.
// 93 — Live, Love, and let Love, Live.
#pragma once
#include <string>
#include "common.hpp"

namespace engine {

enum class Seat { kSight, kHearing, kTouch, kSmell, kTaste, kVestigator, kJanvs };
inline const char* seat_name(Seat s) {
  switch (s) {
    case Seat::kSight: return "SIGHT"; case Seat::kHearing: return "HEARING";
    case Seat::kTouch: return "TOUCH"; case Seat::kSmell: return "SMELL";
    case Seat::kTaste: return "TASTE"; case Seat::kVestigator: return "VESTIGATOR";
    case Seat::kJanvs: return "JANVS";
  }
  return "?";
}
enum class Op { kRender2d, kRender3d, kUartEmit, kVulkanProbe, kAttest,
                kSnapshotPlan, kRollback, kKnoxAttest, kMount };
enum class Provenance { kVirtual, kSensed };

struct RouteRequest {
  Op op;
  Provenance claimed;        // provenance the caller claims for the work
  Provenance actual;         // provenance the work truly carries
  bool janvs_approved = false;   // boundary crossing approved at JANVS
};
struct RouteVerdict { bool pass = false; Seat seat = Seat::kJanvs; Gate gate; };

inline bool is_boundary(Op op) {
  return op == Op::kRollback || op == Op::kKnoxAttest || op == Op::kMount;
}
inline Seat home_seat(Op op) {
  switch (op) {
    case Op::kRender2d: case Op::kRender3d: return Seat::kSight;
    case Op::kUartEmit: return Seat::kHearing;  // byte-stream voice seat
    case Op::kVulkanProbe: case Op::kAttest: case Op::kSnapshotPlan:
      return Seat::kVestigator;
    case Op::kRollback: case Op::kKnoxAttest: case Op::kMount:
      return Seat::kJanvs;
  }
  return Seat::kJanvs;
}

inline RouteVerdict rebis_route(const RouteRequest& r) {
  Seat seat = home_seat(r.op);
  // Law 1: VIRTUAL never SENSED. Provenance dressed upward is refused.
  if (r.actual == Provenance::kVirtual && r.claimed == Provenance::kSensed)
    return {false, seat, refuse("rebis.provenance",
        "VIRTUAL work claimed as SENSED — provenance dressed upward",
        "standing REBIS law: simulations suggest, never prove; a chamber "
        "frame/probe carries VIRTUAL provenance until a seated sensor/"
        "device actually senses it",
        "claim VIRTUAL honestly, or seat the sensing device and re-present "
        "with SENSED actuals")};
  // Law 2: boundary crossings stand at JANVS or they do not stand.
  if (is_boundary(r.op) && !r.janvs_approved)
    return {false, Seat::kJanvs, refuse("rebis.janvs",
        "boundary operation without JANVS approval",
        "rollback/Knox/mount cross the chamber boundary; JANVS is the "
        "two-faced gate seat and no approval was presented",
        "present the operation at JANVS with its manifest/attestation "
        "and receive approval")};
  return {true, seat, allow(std::string("rebis.") + seat_name(seat))};
}
}  // namespace engine
