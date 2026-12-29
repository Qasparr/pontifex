#!/usr/bin/env python3
# 93
# BLOOMING LOTVS — MANIFEST METHOD (Slice B instrument)
# "The seed is nothing; the anchor holds; the petals manifest."
# XXIX day of December, Dies Martis, Sol in Capricorn,
# Anno V:xii e.n. (2026 e.v.)
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Scientific Illuminism — Method of Science, Aim of Religion
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# SPDX: LicenseRef-EE-ARR-FR-1.2
#
# DOCTRINE: Twelve petals around a thirteenth anchor, unfolded from a
#   zero seed. The numbers are task-given (Slice B commission,
#   2026-12-29); no source share was in hand at build time, so every
#   correspondence below is tiered DERIVED (arithmetic, recomputed)
#   or CONSTRUCTED (house instrument design) — never ATTESTED intent.
#   Intent of the original trove: NOT-SEATED. Lift: the source share.
# MECHANISM: probe -> fold -> build -> verify -> seal. A probe weighs
#   and hashes an input; the fold reduces it to one 13-bit codon
#   address in a 128x64 matrix (8192 codons); build places it,
#   resolving collisions by stepping +611 (coprime to 8192, so the
#   walk visits every cell before repeating); verify re-derives every
#   invariant; seal hash-chains the placements so any later edit
#   breaks the chain at its coordinate.
# 93 — Live, Love, and let Love, Live.

"""Blooming Lotus Manifest Method — working instrument (Slice B)."""

from __future__ import annotations

import hashlib
import json
import math
from dataclasses import dataclass, field

# ---------------------------------------------------------------- seats
# DOCTRINE: the three seats of the bloom. Reasoning rides with each.
PETALS = 12        # the twelve around — tongues/notes/months seat (CONSTRUCTED mapping)
SEED = 0           # the zero seed: empty manifest, deterministic zero-seal
ANCHOR = 13        # 12 petals + 1 centre; also the exponent: 2**13 codons
ROWS, COLS = 128, 64           # 2**7 x 2**6 — the matrix
CODONS = ROWS * COLS           # 8192 == 2**13 (DERIVED, exact)
SCALARS = (432, 611, 864)      # base, diagonal, octave (see treasures)


# ---------------------------------------------------------------- scalars
# MECHANISM: 864 is the octave of 432 (exact doubling). 611 is the
# integer nearest the geometric mean 432*sqrt(2) = 610.940... — the
# diagonal/tritone seat between base and octave — and factors as
# 13 x 47: anchor times forty-seven. Both facts recomputed in tests.
def scalar_report() -> dict:
    """Return the scalar triad with its measured relations."""
    base, diag, octave = SCALARS
    return {
        "base": base, "diagonal": diag, "octave": octave,
        "octave_is_double": octave == 2 * base,
        "diagonal_ideal": base * math.sqrt(2),
        "diagonal_error": abs(diag - base * math.sqrt(2)),
        "diagonal_factors": (13, 47),          # 13*47 == 611, exact
        "step_coprime_to_codons": math.gcd(diag, CODONS) == 1,
        "sum": base + diag + octave,           # 1907 (recorded, unclaimed)
    }


# ---------------------------------------------------------------- address
# MECHANISM: one codon = one 13-bit address. High 7 bits name the row
# (128), low 6 bits the column (64). Folding the matrix in half —
# alternating axes — reaches the single seed cell in 7+6 = 13 folds:
# the anchor number is also the fold depth. Unfolding is its inverse
# (the Janvs twin gate: fold and unfold, neither seats alone).
def encode(row: int, col: int) -> int:
    if not (0 <= row < ROWS and 0 <= col < COLS):
        raise ValueError(f"cell out of matrix: row={row} col={col}")
    return (row << 6) | col


def decode(codon: int) -> tuple[int, int]:
    if not 0 <= codon < CODONS:
        raise ValueError(f"codon out of range: {codon}")
    return divmod(codon, COLS)


def petal_of(codon: int) -> int:
    """Petal seat 0..11. 8192 = 12*682 + 8, so petals 0-7 hold 683
    codons and petals 8-11 hold 682 — the bloom is not perfectly
    even; the remainder 8 is recorded, never smoothed away."""
    return codon % PETALS


def fold_path(codon: int) -> list[tuple[int, int]]:
    """Coordinates as the matrix folds to the seed: 13 halvings.
    Returns the (row, col) at each fold depth 0..13."""
    row, col = decode(codon)
    path = [(row, col)]
    r_bits, c_bits = 7, 6
    for _ in range(ANCHOR):
        if r_bits >= c_bits and r_bits > 0:
            row //= 2; r_bits -= 1
        else:
            col //= 2; c_bits -= 1
        path.append((row, col))
    return path  # final entry is always the seed cell (0, 0)


# ---------------------------------------------------------------- probe
# MECHANISM: the probe is the Vestigator seat — it weighs (English
# ordinal bank, native for English per house doctrine) and hashes.
# It seats nothing; it only reports what it measured.
@dataclass(frozen=True)
class Probe:
    text: str
    weight: int          # ordinal weighing, A=1..Z=26, letters only
    digest: str          # sha256 hex of the utf-8 bytes
    home: int            # home codon before collision stepping

    @property
    def petal(self) -> int:
        return petal_of(self.home)


def probe(text: str) -> Probe:
    if not isinstance(text, str) or not text:
        raise ValueError("probe requires a non-empty string")
    weight = sum(ord(c) - 64 for c in text.upper() if "A" <= c <= "Z")
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
    home = int(digest[:8], 16) % CODONS
    return Probe(text=text, weight=weight, digest=digest, home=home)


# ---------------------------------------------------------------- build
# MECHANISM: build places probes into the matrix. A collision steps
# +611 mod 8192 — the diagonal scalar as the stride. gcd(611,8192)=1
# (611 is odd), so the stride generates the whole matrix: no input
# is ever refused a cell until all 8192 are full, and the walk is
# deterministic — same inputs, same bloom, every time.
@dataclass
class Placement:
    text: str
    home: int
    codon: int
    steps: int           # collision steps taken (0 = home seat)

    @property
    def petal(self) -> int:
        return petal_of(self.codon)

    @property
    def cell(self) -> tuple[int, int]:
        return decode(self.codon)


@dataclass
class Manifest:
    placements: list[Placement] = field(default_factory=list)

    def petal_counts(self) -> list[int]:
        counts = [0] * PETALS
        for p in self.placements:
            counts[p.petal] += 1
        return counts

    def seal(self) -> str:
        """Hash-chain over placements in build order, seeded at zero.
        The empty manifest seals to the zero-seal: sha256 of the seed
        line alone — the 0 seat made auditable."""
        h = hashlib.sha256(b"LOTVS-SEED-0-ANCHOR-13").hexdigest()
        for p in self.placements:
            h = hashlib.sha256(
                f"{h}|{p.codon}|{p.home}|{p.steps}|{p.text}".encode()
            ).hexdigest()
        return h

    def to_dict(self) -> dict:
        return {
            "method": "Blooming Lotus Manifest Method (Slice B)",
            "petals": PETALS, "seed": SEED, "anchor": ANCHOR,
            "matrix": [ROWS, COLS], "codons": CODONS,
            "scalars": list(SCALARS),
            "placements": [
                {"text": p.text, "home": p.home, "codon": p.codon,
                 "cell": list(p.cell), "petal": p.petal, "steps": p.steps}
                for p in self.placements
            ],
            "petal_counts": self.petal_counts(),
            "seal": self.seal(),
        }


def build(texts: list[str]) -> Manifest:
    """probe -> fold (to home codon) -> build (place, step on collision)."""
    if len(texts) > CODONS:
        raise ValueError(f"manifest holds at most {CODONS} codons")
    occupied: set[int] = set()
    manifest = Manifest()
    for text in texts:
        pr = probe(text)
        codon, steps = pr.home, 0
        while codon in occupied:
            codon = (codon + SCALARS[1]) % CODONS  # +611 stride
            steps += 1
        occupied.add(codon)
        manifest.placements.append(
            Placement(text=text, home=pr.home, codon=codon, steps=steps))
    return manifest


# ---------------------------------------------------------------- verify
# MECHANISM: verify trusts nothing the build claimed. It re-probes
# every text, re-walks every stride, recounts the petals, recomputes
# the seal, and checks the scalar/matrix invariants from scratch.
# Any failure names its coordinate — a gate with reasoning and proof.
def verify(manifest: Manifest, claimed_seal: str | None = None) -> dict:
    failures: list[str] = []
    if CODONS != 2 ** ANCHOR:
        failures.append("codons != 2**anchor")
    if ROWS * COLS != CODONS:
        failures.append("matrix area != codons")
    rep = scalar_report()
    if not rep["octave_is_double"]:
        failures.append("864 != 2*432")
    if rep["diagonal_error"] >= 0.5:
        failures.append("611 is not the nearest integer to 432*sqrt(2)")
    if 13 * 47 != SCALARS[1]:
        failures.append("611 != 13*47")
    seen: set[int] = set()
    for i, p in enumerate(manifest.placements):
        if probe(p.text).home != p.home:
            failures.append(f"placement {i}: home does not re-probe")
        if (p.home + p.steps * SCALARS[1]) % CODONS != p.codon:
            failures.append(f"placement {i}: stride walk does not land")
        if p.codon in seen:
            failures.append(f"placement {i}: codon {p.codon} double-seated")
        seen.add(p.codon)
        if fold_path(p.codon)[-1] != (0, 0):
            failures.append(f"placement {i}: fold does not reach seed")
    if sum(manifest.petal_counts()) != len(manifest.placements):
        failures.append("petal counts do not sum to placements")
    seal = manifest.seal()
    if claimed_seal is not None and claimed_seal != seal:
        failures.append("seal mismatch: manifest edited after sealing")
    return {"ok": not failures, "failures": failures, "seal": seal,
            "petal_counts": manifest.petal_counts()}


# ---------------------------------------------------------------- REBIS
# DOCTRINE: REBIS SINVSYSV synergy — the five stages seat on the
# organs without forcing: probe is Vestigator (proof), fold/unfold
# is Janvs (twin gate), build is the hand, verify is Vestigator
# again at the gate, seal is the hash-chained proof log REBIS
# already keeps. The bridge exports one proof-log line per manifest.
REBIS_SEATS = {
    "probe": "VESTIGATOR — weighs and hashes, seats nothing",
    "fold": "JANVS — twin gate, fold/unfold reversible to seed 0",
    "build": "REBIS hand — places on petals around anchor 13",
    "verify": "VESTIGATOR at the gate — re-derives, names failures",
    "seal": "proof log — hash chain, edit breaks at its coordinate",
}


def rebis_proof_line(manifest: Manifest) -> str:
    """One JSON line for the REBIS hash-chained proof log."""
    v = verify(manifest)
    return json.dumps({
        "organ": "LOTVS", "seats": REBIS_SEATS,
        "placements": len(manifest.placements),
        "petal_counts": v["petal_counts"],
        "verify_ok": v["ok"], "seal": v["seal"],
    }, sort_keys=True)


if __name__ == "__main__":
    demo = build(["TRVVTH", "QASPARR", "REBIS", "LOTVS", "ANCHOR"])
    print(json.dumps(demo.to_dict(), indent=2))
    print(verify(demo, demo.seal()))
    print(rebis_proof_line(demo))
