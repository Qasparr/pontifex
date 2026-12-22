#!/usr/bin/env python3
# ═══════════════════════════════════════════════════════════════════
#  EXPORT_DRIVERS.PY — SEAT-LEDGER EXPORT DRIVERS (SLICE D)
#
#  "Method of Science, Aim of Religion."
#  XXII day of December, Dies Martis, Anno V:xii e.n. (2026 e.v.) — 93
#  Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
#  (Greek, -ARR, All Rights Reserved, Without Prejudice).
#  Scientific Illuminism Doctrine: Enterprise • Educational •
#  Research & Development. Flagpole of Claim and Coinage:
#  Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without
#  Prejudice. Right of claim hereby reserved and coined under the
#  authority of the Living Man.
#  All Rights Reserved without Prejudice.
#  Under the Authority of the Living Man, standing in his Reservation.
#  Binding: EE-ARR-FR 1.2 (Source-Available, NOT Open-Source).
#
#  MECHANISM — COURT MARKS, HONEST PER DRIVER:
#  * Ledger load/validate: BUILT-REUSED data, NEW gate. The seat
#    ledger of record is core/seats990.json (Slice A: 990 seats,
#    963 codons, 27 gates, 15 registers × 66). This driver does
#    not reseat seats; it validates the ledger against the seated
#    register file (policy.REGISTER_FILE) and refuses a ledger
#    that parts from it — fail-closed, firmware-fashion.
#  * JSON / CSV export: BUILT-NEW, stdlib, deterministic column
#    order (ledger field order of record), LF line endings on
#    every platform so digests agree cross-platform.
#  * ABC export: BUILT-REUSED spelling, REWRITTEN structure.
#    resonance.abc.writer.write_abc already round-trips
#    Tune->ABC->Tune exactly (house tests), so note spelling,
#    accidentals and bar arithmetic are reused, not duplicated.
#    What is rewritten is the seat->event structure: one bar per
#    seated register (66 eighth-note seats, M:66/8), gates as
#    rests, Crown Stops as notes — the legacy Tune shape had no
#    registers, gates or dress, so the mapping is new law here.
#    If the house writer is absent on a machine, export_abc
#    REFUSES with a lift; it does not fall back to a home-grown
#    spelling that would silently part from the house round-trip.
#  * MIDI export: BUILT-REWRITTEN. crystal_import.to_midi is
#    bound to its pattern dict + fixed SEATS and cannot carry 15
#    registers, so per the founder's firmware addition it is
#    rewritten to the new structure: Standard MIDI File format 1,
#    conductor track + one track per seated register R1..R15,
#    channel per register skipping GM drum channel 9 (reasoning
#    in policy._midi_channel), 480 ticks/beat, gates as rests
#    (silence with duration, never dropped — dropping a gate
#    would shift every later seat and forge the frame).
#  * Pitch derivation: REWRITTEN-NEW desk convention, printed as
#    such, policy row invent_pitch_doctrine guards the boundary.
#    Core seats no pitch; tuning slice was unseated at build
#    time. Convention: a codon seat's MIDI note = 36 + its 6-bit
#    codon value (U=00,C=01,A=10,G=11 — the codon756 Bank
#    identity, value = Bank seat-1, range 36..99). Reasoning:
#    the value is already the codon's one-number-two-readings
#    seat; dress/register is carried by track+channel, not by
#    pitch, so the same base codon sounds the same pitch in
#    every register wearing different dress — dress changes the
#    garment, never the meaning (core doctrine). Velocity:
#    codon 80, Crown Stop 104 (accent: the crowned Omega seat),
#    BOUNDARY status seats 64 (the boundary sounds softer —
#    desk convention, revisable by pen or tuning slice).
#    A caller-supplied pitch_map overrides the convention entire.
#
#  DOCTRINE: every export is policy-checked before it runs and
#  hash-chained after it is built (policy.MeasurementChain), so
#  an artifact carries its op, tier, digest and chain head.
#  Exports never mutate the ledger; the ledger is evidence.
#
#  FOUR-ELEMENT CONTENT TEST:
#    Inputs:     core/seats990.json (or an equivalent ledger
#                dict/list); optional pitch_map; optional chain.
#    Processes:  validate vs register file; serialise JSON/CSV;
#                map seats->ABC events (house writer) / MIDI
#                tracks (rewritten); digest + chain each artifact.
#    Outputs:    ExportResult(artifact bytes/str, op, tier,
#                digest, chain head, counts).
#    Tolerances: exact counts (990/963/27/15×66) or refusal;
#                ABC re-parses to the same event count/pitches;
#                MIDI parses as MThd format 1, 16 tracks.
#
#  WELLS: [Well: Measurement] counts/digests recomputed in tests.
#  [Well: Law] ledger authorship/invocation carried through JSON
#  export untouched. [Well: Humanity] gates rest, they are not
#  erased: silence is a seat too.
#
#  FULL INQUIRY: Who — founder Slice D + firmware addition.
#  What — ledger export drivers. Where — drivers/, reading core/.
#  When — XXII Dec Anno V:xii. Why — the plate must travel to
#  DAWs, plates and other platforms without parting from core.
#  How — validate, reuse spelling, rewrite MIDI structure, chain.
# ═══════════════════════════════════════════════════════════════════

from __future__ import annotations

import csv
import io
import json
import struct
import sys
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path

try:
    from .policy import (CODON_COUNT, GATE_COUNT, REGISTER_COUNT,
                         SEAT_COUNT, SEATS_PER_REGISTER, GateRefusal,
                         MeasurementChain, register_seat, request_op)
    from .platform_driver import house_workspace
except ImportError:
    from policy import (CODON_COUNT, GATE_COUNT, REGISTER_COUNT,
                        SEAT_COUNT, SEATS_PER_REGISTER, GateRefusal,
                        MeasurementChain, register_seat, request_op)
    from platform_driver import house_workspace

# Ledger field order of record (core Seat dataclass order). CSV
# columns and JSON seat keys follow it exactly; unknown extra
# fields append sorted, so a future core field travels instead of
# vanishing — marked by position, never silently dropped.
SEAT_FIELDS = (
    "seat_id", "seat_number", "register", "register_pattern",
    "position_in_register", "station", "station_name", "kind",
    "gate_kind", "codon_number", "base_codon", "dressed_codon",
    "amino_acid", "amino_acid_name", "is_start", "is_stop",
    "is_crown_stop", "status", "glagolitic_pair_flag",
)

# Codon value law (codon756 Bank identity): U=00, C=01, A=10, G=11,
# value = Bank seat - 1, 0..63. Restated as three lines of driver
# law rather than importing the studio module (which carries the
# whole 756 frame); the identity is credited in the header.
_BASE_BITS = {"U": 0, "C": 1, "A": 2, "G": 3}
PITCH_BASE = 36            # MIDI C2; 36+63 = 99, inside 0..127
VELOCITY_CODON = 80
VELOCITY_CROWN_STOP = 104
VELOCITY_BOUNDARY = 64
TICKS_PER_BEAT = 480       # crystal_import house convention, kept
SEAT_TICKS = TICKS_PER_BEAT // 2   # one seat = one eighth note


@dataclass(frozen=True)
class ExportResult:
    op: str
    tier: str
    artifact: bytes
    digest: str
    chain_head: str
    counts: dict

    @property
    def text(self) -> str:
        return self.artifact.decode("utf-8")


def default_ledger_path() -> Path:
    """core/seats990.json beside this drivers/ directory."""
    return Path(__file__).resolve().parent.parent / "core" / "seats990.json"


def load_ledger(path: Path | None = None) -> dict:
    """Load and validate the seat ledger of record. Fail-closed:
    a missing or parted ledger refuses with reasoning/proof/lift,
    it never exports a partial frame as if it were the whole."""
    path = Path(path) if path is not None else default_ledger_path()
    if not path.is_file():
        raise GateRefusal(
            "export_json",
            f"seat ledger not found at {path}",
            "core/seats990.json is the ledger of record (Slice A)",
            "seat core/seats990.json, or pass an equivalent ledger path")
    try:
        doc = json.loads(path.read_text(encoding="utf-8"))
    except (ValueError, UnicodeDecodeError) as exc:
        raise GateRefusal(
            "export_json", f"seat ledger at {path} does not parse",
            f"{type(exc).__name__}: {exc}",
            "restore the ledger from core; do not hand-edit seats") from exc
    validate_ledger(doc)
    return doc


def seats_of(doc) -> list:
    """Accept the ledger document dict or a bare seat list."""
    if isinstance(doc, dict):
        seats = doc.get("seats")
        if not isinstance(seats, list):
            raise GateRefusal(
                "export_json", "ledger document carries no seats list",
                f"keys: {sorted(doc)}",
                "supply core/seats990.json or a seat list")
        return seats
    if isinstance(doc, list):
        return doc
    raise GateRefusal(
        "export_json", f"ledger must be dict or list, got {type(doc).__name__}",
        "core ledger shape: {counts, seats[990], ...}",
        "supply the ledger document or its seats list")


def validate_ledger(doc) -> dict:
    """Validate seats against the seated register file. Exact
    tolerances: 990 seats, 963 codon-bearing, 27 gates, every
    register a contiguous 66-block wearing its seated pattern,
    seat numbers 1..990 each exactly once. Any parting refuses
    naming the coordinate — boundary coordinates, not a blob."""
    seats = seats_of(doc)
    problems = []
    if len(seats) != SEAT_COUNT:
        problems.append(f"seat count {len(seats)} != {SEAT_COUNT}")
    numbers = [s.get("seat_number") for s in seats]
    if sorted(n for n in numbers if isinstance(n, int)) != \
            list(range(1, SEAT_COUNT + 1)):
        problems.append("seat numbers are not exactly 1..990 once each")
    codons = sum(1 for s in seats if s.get("codon_number") is not None)
    gates = sum(1 for s in seats if s.get("kind") == "gate")
    if codons != CODON_COUNT:
        problems.append(f"codon-bearing seats {codons} != {CODON_COUNT}")
    if gates != GATE_COUNT:
        problems.append(f"gate seats {gates} != {GATE_COUNT}")
    for seat in seats:
        reg = seat.get("register")
        try:
            seated = register_seat(reg)
        except GateRefusal:
            problems.append(
                f"seat {seat.get('seat_id')}: register {reg!r} unseated")
            continue
        if seat.get("register_pattern") != seated.pattern:
            problems.append(
                f"seat {seat.get('seat_id')}: pattern "
                f"{seat.get('register_pattern')!r} != seated "
                f"{seated.pattern!r} for R{reg}")
        n = seat.get("seat_number")
        if isinstance(n, int) and not seated.first_seat <= n <= seated.last_seat:
            problems.append(
                f"seat {seat.get('seat_id')}: number {n} outside "
                f"R{reg} range {seated.first_seat}..{seated.last_seat}")
        if seat.get("kind") == "gate" and seat.get("base_codon") is not None:
            problems.append(
                f"seat {seat.get('seat_id')}: gate carries a codon")
    if problems:
        raise GateRefusal(
            "export_json",
            "ledger parts from the seated register file; refusing "
            "to export a parted frame",
            "; ".join(problems[:8])
            + (f" (+{len(problems) - 8} more)" if len(problems) > 8 else ""),
            "restore/regenerate the ledger from core/codons963.py")
    return {"seats": len(seats), "codons": codons, "gates": gates,
            "registers": REGISTER_COUNT,
            "seats_per_register": SEATS_PER_REGISTER}


def _finish(op, artifact: bytes, counts, chain) -> ExportResult:
    chain = chain if chain is not None else MeasurementChain()
    entry = chain.measure_artifact(op, artifact)
    return ExportResult(op=op, tier=entry["tier"], artifact=artifact,
                        digest=entry["digest"],
                        chain_head=entry["head"], counts=counts)


def export_json(doc, chain: MeasurementChain | None = None) -> ExportResult:
    """JSON export: ledger document carried entire (authorship,
    invocation, counts, seats), keys sorted, LF endings — the
    same bytes on every platform, so the digest is a witness."""
    request_op("export_json")
    counts = validate_ledger(doc)
    if isinstance(doc, list):
        doc = {"seats": doc, "counts": counts}
    text = json.dumps(doc, ensure_ascii=False, indent=2,
                      sort_keys=True) + "\n"
    return _finish("export_json", text.encode("utf-8"), counts, chain)


def export_csv(doc, chain: MeasurementChain | None = None) -> ExportResult:
    """CSV export: one row per seat, columns in ledger order of
    record plus any extra fields sorted. None prints empty —
    a gate's empty codon cell is the honest face of a gate."""
    request_op("export_csv")
    counts = validate_ledger(doc)
    seats = seats_of(doc)
    extras = sorted({k for s in seats for k in s} - set(SEAT_FIELDS))
    columns = list(SEAT_FIELDS) + extras
    buf = io.StringIO(newline="")
    writer = csv.DictWriter(buf, fieldnames=columns, lineterminator="\n",
                            extrasaction="ignore")
    writer.writeheader()
    for seat in sorted(seats, key=lambda s: s["seat_number"]):
        writer.writerow({c: ("" if seat.get(c) is None else seat.get(c))
                         for c in columns})
    return _finish("export_csv", buf.getvalue().encode("utf-8"),
                   counts, chain)


def codon_value(base_codon: str) -> int:
    """6-bit codon value, codon756 Bank identity (seat-1)."""
    if not isinstance(base_codon, str) or len(base_codon) != 3 \
            or any(b not in _BASE_BITS for b in base_codon):
        raise GateRefusal(
            "export_midi", f"base codon {base_codon!r} is not over UCAG",
            "codon756 alphabet {U,C,A,G}, 2 bits each",
            "supply a base codon from the ledger")
    value = 0
    for base in base_codon:
        value = (value << 2) | _BASE_BITS[base]
    return value


def seat_pitch(seat: dict, pitch_map=None) -> int | None:
    """Seat -> MIDI note, or None for a gate (rest).

    Desk convention (header): 36 + codon value. A pitch_map
    (callable seat->int|None, or dict seat_number->int) overrides
    entire — the tuning slice's future law enters here without
    rewriting the drivers. Out-of-range pitches refuse.
    """
    if pitch_map is not None:
        pitch = pitch_map(seat) if callable(pitch_map) \
            else pitch_map.get(seat["seat_number"])
    elif seat.get("kind") == "gate" or seat.get("base_codon") is None:
        return None
    else:
        pitch = PITCH_BASE + codon_value(seat["base_codon"])
    if pitch is not None and not (isinstance(pitch, int)
                                  and 0 <= pitch <= 127):
        raise GateRefusal(
            "export_midi", f"pitch {pitch!r} outside MIDI 0..127",
            f"seat {seat.get('seat_id')}",
            "supply a pitch_map inside the MIDI range")
    return pitch


def seat_velocity(seat: dict) -> int:
    """Desk velocity convention (header): crown accent, boundary
    softer, codon plain. Revisable by pen/tuning slice."""
    if seat.get("is_crown_stop"):
        return VELOCITY_CROWN_STOP
    if seat.get("status") == "BOUNDARY":
        return VELOCITY_BOUNDARY
    return VELOCITY_CODON


def _house_abc():
    """Import the house ABC writer/parser, or refuse with lift.

    MECHANISM: add <workspace>/resonance to sys.path (the house
    package root) and import resonance.abc.{writer,parser}.
    DOCTRINE: reuse is proven by import, never assumed by path
    string; absence refuses instead of degrading spelling.
    """
    ws = house_workspace()
    if ws is None:
        raise GateRefusal(
            "export_abc",
            "house ABC writer not seated on this machine",
            "no workspace carrying resonance/resonance/abc/writer.py "
            "was found (platform_driver.house_workspace)",
            "seat the house workspace or set $HOUSE_WORKSPACE")
    root = str(ws / "resonance")
    if root not in sys.path:
        sys.path.insert(0, root)
    try:
        from resonance.abc.parser import Event, Tune
        from resonance.abc.writer import write_abc
    except ImportError as exc:
        raise GateRefusal(
            "export_abc", "house ABC writer failed to import",
            f"{type(exc).__name__}: {exc}",
            "repair the house resonance tree; do not fork spelling") from exc
    return Event, Tune, write_abc


def export_abc(doc, chain: MeasurementChain | None = None,
               pitch_map=None, title: str = "963 Codons x 990 Seats",
               bpm: int = 93) -> ExportResult:
    """ABC export: one bar per seated register (M:66/8, L:1/8),
    gates as rests, house writer spelling (REUSED), seat->event
    structure rewritten to the register frame. BPM default 93 —
    the Will's number as tempo seat, desk convention, named."""
    request_op("export_abc")
    counts = validate_ledger(doc)
    Event, Tune, write_abc = _house_abc()
    seats = sorted(seats_of(doc), key=lambda s: s["seat_number"])
    events = []
    for i, seat in enumerate(seats):
        pitch = seat_pitch(seat, pitch_map)
        events.append(Event(
            kind="rest" if pitch is None else "note",
            midi=pitch,
            start=Fraction(i, 2),          # eighth-note seats, in beats
            dur=Fraction(1, 2)))
    tune = Tune(
        headers={"X": "1", "T": title, "M": "66/8", "L": "1/8",
                 "Q": f"1/4={bpm}", "K": "C"},
        events=events,
        beats_per_bar=Fraction(SEATS_PER_REGISTER, 2),
        default_len=Fraction(1, 2),
        bpm=float(bpm))
    text = write_abc(tune)
    return _finish("export_abc", text.encode("utf-8"), counts, chain)


def _vlq(n: int) -> bytes:
    """MIDI variable-length quantity (SMF standard construction;
    same mechanism crystal_import uses, rewritten here because
    that module's pattern shape does not fit — header)."""
    if n < 0:
        raise GateRefusal("export_midi", f"negative delta-time {n}",
                          "SMF delta-times are unsigned",
                          "order events by tick")
    out = [n & 0x7F]
    n >>= 7
    while n:
        out.append(0x80 | (n & 0x7F))
        n >>= 7
    return bytes(reversed(out))


def _midi_track(events) -> bytes:
    """Assemble one MTrk chunk from (tick, bytes) pairs, end-of-
    track seated. Sorting is stable, so note-off before note-on
    at a shared tick is the caller's ordering, preserved."""
    body = bytearray()
    last = 0
    for tick, data in sorted(events, key=lambda e: e[0]):
        body += _vlq(tick - last)
        body += data
        last = tick
    body += _vlq(0) + b"\xff\x2f\x00"
    return b"MTrk" + struct.pack(">I", len(body)) + bytes(body)


def export_midi(doc, chain: MeasurementChain | None = None,
                pitch_map=None, bpm: int = 93) -> ExportResult:
    """MIDI export, REWRITTEN firmware-fashion: format 1,
    conductor track (tempo + title) + 15 register tracks.
    Each register sounds on its seated channel (drum channel 9
    skipped); seats are sequential eighth notes inside their
    register track, gates rest. All 15 tracks span the same
    66-seat bar, so a DAW sees the frame as fifteen voices
    wearing fifteen dresses at once — the register structure is
    the arrangement, not a flattened 990-note line."""
    request_op("export_midi")
    counts = validate_ledger(doc)
    seats = sorted(seats_of(doc), key=lambda s: s["seat_number"])
    tempo_us = int(round(60_000_000 / bpm))
    title = b"963 Codons x 990 Seats"
    conductor = _midi_track([
        (0, b"\xff\x03" + _vlq(len(title)) + title),
        (0, b"\xff\x51\x03" + tempo_us.to_bytes(3, "big")),
        (0, b"\xff\x58\x04\x42\x03\x18\x08"),   # 66/8 time signature
    ])
    tracks = [conductor]
    for reg in range(1, REGISTER_COUNT + 1):
        seated = register_seat(reg)
        channel = seated.midi_channel
        name = f"R{reg} dress {seated.pattern}".encode()
        evs = [(0, b"\xff\x03" + _vlq(len(name)) + name),
               (0, bytes([0xC0 | channel, 0]))]   # program 0, named seat
        reg_seats = [s for s in seats if s["register"] == reg]
        for i, seat in enumerate(reg_seats):
            pitch = seat_pitch(seat, pitch_map)
            if pitch is None:
                continue                      # gate: rest, duration kept
            on = i * SEAT_TICKS
            evs.append((on, bytes([0x90 | channel, pitch,
                                   seat_velocity(seat)])))
            evs.append((on + SEAT_TICKS,
                        bytes([0x80 | channel, pitch, 0])))
        tracks.append(_midi_track(evs))
    header = b"MThd" + struct.pack(">IHHH", 6, 1, len(tracks),
                                   TICKS_PER_BEAT)
    return _finish("export_midi", header + b"".join(tracks),
                   counts, chain)


def write_export(result: ExportResult, path) -> Path:
    """Write an export artifact to disk (bytes exact). The chain
    entry already commits its digest; writing adds no new claim."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(result.artifact)
    return path


__all__ = [
    "SEAT_FIELDS", "PITCH_BASE", "TICKS_PER_BEAT", "SEAT_TICKS",
    "ExportResult", "default_ledger_path", "load_ledger", "seats_of",
    "validate_ledger", "export_json", "export_csv", "codon_value",
    "seat_pitch", "seat_velocity", "export_abc", "export_midi",
    "write_export",
]
