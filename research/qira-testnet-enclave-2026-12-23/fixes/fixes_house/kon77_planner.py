#!/usr/bin/env python3
# ═══════════════════════════════════════════════════════════════════
#  KON77_PLANNER.PY — KON77 SNAPSHOT PLANNER, DRY-RUN ONLY
#  Tritonal Enclave fixes (Slice C), 2026-12-23.
#  "Method of Science, Aim of Religion."
#  XXIII day of December, Dies Mercurii, Sol in Capricorno,
#  Anno V:xii e.n. (2026 e.v.) — 93
#  Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
#  (Greek, -ARR, All Rights Reserved, Without Prejudice).
#  Scientific Illuminism: Enterprise • Educational • Research & Development.
#  All Rights Reserved without Prejudice.
#  Under the Authority of the Living Man, standing in his Reservation.
#  Binding: EE-ARR-FR 1.2 (Source-Available, NOT Open-Source).
#  Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR,
#  All Rights Reserved, Without Prejudice. Right of claim hereby
#  reserved and coined under the authority of the Living Man.
#
#  MECHANISM: builds ordered argv plans (btrfs subvolume
#  snapshot / OTA / rollback) over 7 subvolumes incl @telemetry
#  (sealed drift: @telemetry in PDF/Roadrunner, absent from
#  Kon77 JSON list — seated here, marked). The planner NEVER
#  executes: execute=True refuses; chamber plan != device act.
#  DOCTRINE: Kon77/BTRUFS/Tor/$QIRA DESCRIBED (Slice A row 24).
#  $QIRA real value stays gated (licensed professionals, $0
#  doctrine); SM-S166V refused; BTRUFS->BTRVFS respelling is
#  the founder orthography pen, flagged not silently applied.
#  FOUR-ELEMENT: Inputs action+target. Processes plan/refuse.
#  Outputs argv steps. Tolerances: no step runs, ever, here.
# ═══════════════════════════════════════════════════════════════════

SUBVOLUMES = ("@enclave", "@kon77", "@qira-ledger", "@resonantia",
              "@pool", "@snapshots", "@telemetry")  # last: drift fix
LOCKED_REFUSED = ("SM-S166V",)
UNLOCKED = ("SM-A166B", "SM-A166E", "SM-A166M")
POOL = "/enclave/btrufs"


class PlanRefused(Exception):
    """Gate with reasoning/proof/lift inline."""


def plan(action, target_model=None, stamp="SEAL", execute=False):
    if execute:
        raise PlanRefused(
            "dry-run planner never executes (proof: chamber seat; "
            "lift: founder orders on-device run on named unlocked "
            "test unit, with snapshot taken first)")
    if target_model in LOCKED_REFUSED:
        raise PlanRefused(
            f"{target_model} refused by construction; Knox fuse "
            "not spent (lift: dedicated unlocked SM-A166B/E/M)")
    if target_model is not None and target_model not in UNLOCKED:
        raise PlanRefused(f"unknown target {target_model!r} refused "
                          "fail-closed (lift: name B/E/M test unit)")
    if action == "snapshot":
        steps = [["btrfs", "subvolume", "snapshot", "-r",
                  f"{POOL}/{sv}", f"{POOL}/@snapshots/{sv[1:]}-{stamp}"]
                 for sv in SUBVOLUMES if sv != "@snapshots"]
        steps.append(["kon77-seal", "manifest", stamp])
    elif action == "ota":
        # Snapshot BEFORE ota/driver/ledger seal — the discipline.
        steps = plan("snapshot", target_model, stamp)["steps"] + [
            ["ota-core", "stage", "--enrolled-only"],
            ["ota-core", "apply", "--after-snapshot", stamp]]
    elif action == "rollback":
        steps = [["btrfs", "subvolume", "delete", f"{POOL}/{sv}"]
                 for sv in SUBVOLUMES if sv != "@snapshots"] + [
            ["btrfs", "subvolume", "snapshot",
             f"{POOL}/@snapshots/{sv[1:]}-{stamp}", f"{POOL}/{sv}"]
            for sv in SUBVOLUMES if sv != "@snapshots"]
    elif action == "qira_real_value":
        raise PlanRefused(
            "$QIRA real value gated: $0 token doctrine + licensed "
            "professionals before real value (proof: house law "
            "2026-11-08; lift: founder ruling + licensed gate)")
    else:
        raise PlanRefused(f"action seat snapshot/ota/rollback, "
                          f"got {action!r}")
    return {"action": action, "dry_run": True, "executed": False,
            "subvolumes": list(SUBVOLUMES), "steps": steps,
            "flags": ["BTRUFS spelling kept as sealed; BTRVFS "
                      "respelling = founder orthography pen",
                      "Tor daemon/SELinux/init rc NOT-SEATED"]}

# Colophon: house fixes 2026-12-23; sealed repo untouched.
# Method of Science. Aim of Religion. 93 — Live, Love, and let Love, Live.
