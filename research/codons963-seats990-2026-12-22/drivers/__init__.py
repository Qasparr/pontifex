#!/usr/bin/env python3
# ═══════════════════════════════════════════════════════════════════
#  DRIVERS/__INIT__.PY — 963×990 CROSS-PLATFORM DRIVERS (SLICE D)
#
#  "Method of Science, Aim of Religion."
#  XXII day of December, Dies Martis, Anno V:xii e.n. (2026 e.v.) — 93
#  Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
#  (Greek, -ARR, All Rights Reserved, Without Prejudice).
#  All Rights Reserved without Prejudice.
#  Under the Authority of the Living Man, standing in his Reservation.
#  Binding: EE-ARR-FR 1.2 (Source-Available, NOT Open-Source).
#  Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR,
#  All Rights Reserved, Without Prejudice. Right of claim hereby
#  reserved and coined under the authority of the Living Man.
#
#  MECHANISM: Slice D audit + build, founder orders 2026-12-22:
#  (1) "if new cross-platform drivers needed, implement from what
#  we had already if possible"; (2) "drivers rewritten to new
#  structure in same fashion as firmware if needed... rewrite
#  them to the new structure firmware-fashion (seated registers,
#  fail-closed, hash-chained policy like A16 shim, allowlist)
#  rather than wrapping legacy shape. Mark rewritten vs reused
#  honestly." COURT below is that marking, as data: every driver
#  seat with verdict, reasoning, proof and lift. The policy core
#  (policy.py) is the firmware centre all seats obey.
#
#  DOCTRINE: roadmap drivers-first, cross-platform, then ARM
#  silicon house firmware — these drivers are written so the
#  firmware seat inherits the register file, allowlist and chain
#  unchanged; only the platform capability table changes.
# ═══════════════════════════════════════════════════════════════════

from .policy import (GateRefusal, MeasurementChain, POLICY_TABLE,
                     REGISTER_FILE, default_registry, policy_census,
                     register_seat, request_op)
from . import audio_driver, export_drivers, glyph_driver, platform_driver

# The Slice D court: one row per driver seat examined.
# verdict: BUILT-REUSED / BUILT-REWRITTEN / BUILT-NEW / NOT-SEATED.
# Every row carries reasoning + proof + lift (2026-12-14 law);
# NOT-SEATED rows are boundary seats printed honest, not gaps
# silently omitted.
COURT = (
    {
        "seat": "policy core (allowlist, register file, hash chain)",
        "verdict": "BUILT-REWRITTEN",
        "module": "drivers/policy.py",
        "reasoning": "A16 shim mechanism fits; its A16/Knox seats "
                     "(49 slots, countersign, phone ops) do not fit "
                     "963x990, so mechanism rewritten to 15 seated "
                     "registers, reserve 1111 refused, Glagolitic "
                     "pairing refused while core seats it NOT-SEATED",
        "proof": "pontifex/research/a16-shim-2026-12-22/core/"
                 "shim_core.py pattern; tests: policy/chain/registry",
        "lift": "n/a — built",
    },
    {
        "seat": "platform driver registry / capability seats",
        "verdict": "BUILT-NEW",
        "module": "drivers/platform_driver.py",
        "reasoning": "no house platform registry exists to reuse "
                     "or rewrite; capability must be measured per "
                     "machine (Linux/macOS/Windows/Termux/ARM)",
        "proof": "audit grep platform/sys.platform across "
                 "resonance+pontifex: no registry found",
        "lift": "n/a — built",
    },
    {
        "seat": "seat-ledger JSON export",
        "verdict": "BUILT-NEW",
        "module": "drivers/export_drivers.py",
        "reasoning": "ledger data REUSED from core/seats990.json; "
                     "deterministic serialisation + validation vs "
                     "register file is new driver law",
        "proof": "990/963/27 counts validated exact in tests",
        "lift": "n/a — built",
    },
    {
        "seat": "seat-ledger CSV export",
        "verdict": "BUILT-NEW",
        "module": "drivers/export_drivers.py",
        "reasoning": "flat ledger for plate/spreadsheet tooling; "
                     "columns in ledger order of record, LF endings "
                     "so digests agree cross-platform",
        "proof": "991 lines (header+990) asserted in tests",
        "lift": "n/a — built",
    },
    {
        "seat": "ABC export",
        "verdict": "BUILT-REUSED",
        "module": "drivers/export_drivers.py",
        "reasoning": "house write_abc spelling/round-trip fits and "
                     "is reused; seat->event structure (bar per "
                     "register, gates as rests) rewritten to frame; "
                     "absent house writer refuses, never forks",
        "proof": "resonance/abc/writer.py + parser round-trip "
                 "asserted in tests (990 events, pitches equal)",
        "lift": "seat house workspace where absent",
    },
    {
        "seat": "MIDI file export",
        "verdict": "BUILT-REWRITTEN",
        "module": "drivers/export_drivers.py",
        "reasoning": "crystal_import.to_midi is pattern/SEATS-bound "
                     "and cannot carry 15 registers; rewritten "
                     "firmware-fashion: format 1, track+channel per "
                     "seated register, drum channel 9 skipped, "
                     "gates rest with duration kept",
        "proof": "MThd format 1 / 16 tracks / 963 note-ons "
                 "asserted in tests",
        "lift": "n/a — built",
    },
    {
        "seat": "pitch derivation for export",
        "verdict": "BUILT-REWRITTEN",
        "module": "drivers/export_drivers.py",
        "reasoning": "core seats no pitch, tuning unseated at build; "
                     "desk convention 36+codon-value (codon756 Bank "
                     "identity) for interchange only, pitch_map "
                     "override seated for tuning law",
        "proof": "policy invent_pitch_doctrine guards doctrine "
                 "claim; convention printed in module header",
        "lift": "tuning slice seats a pitch law; drivers obey it",
    },
    {
        "seat": "glyph driver (prime/crown dress)",
        "verdict": "BUILT-REUSED",
        "module": "drivers/glyph_driver.py",
        "reasoning": "core PRIME U+2032 / CROWN U+00B0 seats reused; "
                     "dress/undress/validate against 4-bit pattern; "
                     "ASCII apostrophe refuses (dress death in transit)",
        "proof": "all 990 ledger seats validate; final seat "
                 "U-prime G-prime A-crown = 1110 asserted",
        "lift": "n/a — built",
    },
    {
        "seat": "Glagolitic glyph/value mapping",
        "verdict": "BUILT-REUSED",
        "module": "drivers/glyph_driver.py",
        "reasoning": "pontifex GLAGOLITIC table (34 letters, order-"
                     "pricing) reused by import; values never "
                     "restated from memory; block U+2C00..U+2C5F "
                     "identity from unicodedata",
        "proof": "table import + value seats asserted in tests",
        "lift": "seat house workspace where absent",
    },
    {
        "seat": "Lex font coverage / fallback chain",
        "verdict": "BUILT-NEW",
        "module": "drivers/glyph_driver.py",
        "reasoning": "coverage must be measured from cmap, not "
                     "claimed; stdlib TTF parser (4/6/12) so Termux/"
                     "ARM seats need no fontTools. Finding: "
                     "Glagolitic face 94/96 block (caudate chrivi "
                     "U+2C2F/U+2C5F missing, lift named), neither "
                     "fallback chain required",
        "proof": "cmap counts asserted in tests against measured "
                 "faces",
        "lift": "seat Lex faces where absent",
    },
    {
        "seat": "audio render driver (beds)",
        "verdict": "BUILT-REUSED",
        "module": "drivers/audio_driver.py",
        "reasoning": "solfeggio/tritonal bed shape unchanged by "
                     "codon frame; wrapping fits, rewriting would "
                     "duplicate verified house instruments; policy "
                     "+ capability gated, WAV digest chained",
        "proof": "resonance/studio/solfeggio_bed.py, "
                 "tritonal_enclave.py render+verify seats",
        "lift": "numpy + house tree where absent",
    },
    {
        "seat": "Glagolitic pair assignment",
        "verdict": "NOT-SEATED",
        "module": "drivers/glyph_driver.py (refusal seat)",
        "reasoning": "core seats all 990 pair flags NOT-SEATED; "
                     "driver invention would forge doctrine",
        "proof": "core/seats990.json not_seated.glagolitic_pairs",
        "lift": "founder/Slice definition naming the pairing",
    },
    {
        "seat": "reserve register R16 (1111)",
        "verdict": "NOT-SEATED",
        "module": "drivers/policy.py (refusal seat)",
        "reasoning": "seating 1111 changes 963/990 to 1027/1056; "
                     "founder/core act, never driver side-effect",
        "proof": "core RESERVE_PATTERN; counts of record",
        "lift": "founder order seating R16 in core",
    },
    {
        "seat": "hardware / device drivers",
        "verdict": "NOT-SEATED",
        "module": "—",
        "reasoning": "no hardware seated for this instrument; "
                     "invented device drivers are fiction. A16 shim "
                     "EFI, Roadrunner, native arms are separate "
                     "seats, not this instrument's drivers",
        "proof": "task boundary: do not invent hardware drivers "
                 "with no hardware",
        "lift": "seated hardware + register map, then policy row",
    },
    {
        "seat": "JS / C platform abstraction",
        "verdict": "NOT-SEATED",
        "module": "—",
        "reasoning": "no JS/C consumer seated for 963x990 yet; "
                     "Python stdlib drivers are the cross-platform "
                     "seat (incl. Termux). A C port belongs to the "
                     "ARM firmware step, inheriting register file + "
                     "allowlist + chain from policy.py",
        "proof": "roadmap: drivers first, then ARM silicon house "
                 "firmware",
        "lift": "a seated JS/C consumer or the firmware step",
    },
)


def court() -> dict:
    """Court inventory as data, with verdict census."""
    census = {}
    for row in COURT:
        census[row["verdict"]] = census.get(row["verdict"], 0) + 1
    return {"seats": [dict(r) for r in COURT], "census": census,
            "policy": policy_census()}


__all__ = [
    "COURT", "court", "GateRefusal", "MeasurementChain",
    "POLICY_TABLE", "REGISTER_FILE", "default_registry",
    "policy_census", "register_seat", "request_op",
    "audio_driver", "export_drivers", "glyph_driver",
    "platform_driver",
]
