#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
SIGILLVM x ENN 8192 — HIDDEN TREASURES REAUDIT INSTRUMENT
XXX day of December, Dies Mercurii, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
SPDX: LicenseRef-EE-ARR-FR-1.2

MECHANISM: (1) container-probe record asserted — both JPEGs JFIF+ICC
only, no EXIF/XMP/comment, zero trailing bytes, no embedded
zip/pdf/script signature (sandboxed marker walk, 2026-12-30);
(2) counted seats asserted — Sigillum outer ring 60 dark runs stable
at radii 466-480px on the 1024px source, sun rays 12/13 parted by
radius and therefore NOT-SEATED exact; (3) quadrant 2-bit encoder,
twin-state witness, 12+1 seat, and a seal-grammar validator that
refuses with reasoning/proof/lift; (4) probe + MAGVS protocols as
machine-checkable seat lists; (5) weighings recomputed, reasoning
inline in the MAGVS, correspondence tier.
DOCTRINE: extract and build, never merely describe; an honest empty
container is a finding, not a failure; resonance is never proof;
derivation stays NOT-SEATED without provenance.
WELLS: Law (seal authenticates), Scripture/Qur'an (sun/moon witness),
I Ching (quarters), TARO (XIII), classical (compass), hip-hop maxim
marked constructed. Full inquiry in MAGVS sections X-XI.
93 — Live, Love, and let Love, Live.
"""

def ordinal(w):
    return sum(ord(c) - 64 for c in w if c.isalpha())

# --- T1: container probe record (sandboxed JPEG marker walk) ---
CONTAINER = {
    "SOURCE-SIGILLUM.jpg": {"bytes": 126292, "size": (1024, 1024),
        "segments": ["APP0/JFIF", "APP2/ICC", "DQT", "SOF0", "DHT", "SOS", "EOI"],
        "exif": False, "xmp": False, "comment": False, "trailing": 0,
        "embedded": []},
    "SOURCE-ENN8192.jpg": {"bytes": 591676, "size": (1600, 2000),
        "segments": ["APP0/JFIF", "APP2/ICC", "DQT", "SOF0", "DHT", "SOS", "EOI"],
        "exif": False, "xmp": False, "comment": False, "trailing": 0,
        "embedded": []},
}

def container_honest_empty():
    """MECHANISM: no metadata seat, no appended payload, either file."""
    for rec in CONTAINER.values():
        assert not rec["exif"] and not rec["xmp"] and not rec["comment"]
        assert rec["trailing"] == 0 and rec["embedded"] == []
    return True

# --- T2: counted seats ---
COUNTED = {"sigillum_outer_ring_runs": 60,      # stable r=466..480
           "sigillum_ring_degrees_each": 6,      # 360/60
           "sigillum_quadrants": 4, "sigillum_cardinals": 4,
           "enn_tiers": 12, "enn_tones": 9, "enn_diagonal": 3,
           "sun_rays": None}                     # 12 vs 13 by radius: NOT-SEATED

def counted_seats():
    assert COUNTED["sigillum_outer_ring_runs"] == 5 * 12
    assert 360 // COUNTED["sigillum_outer_ring_runs"] == 6
    assert COUNTED["enn_tiers"] + 1 == 13       # 12 tiers + apex
    assert COUNTED["sun_rays"] is None          # ambiguity printed, not seated
    return COUNTED

# --- T3: quadrant 2-bit encoder (the Sigillum's address grammar) ---
# bit1: 0=north 1=south ; bit0: 0=west 1=east
QUADRANTS = {"NW": 0b00, "NE": 0b01, "SW": 0b10, "SE": 0b11}
OCCUPANTS = {"NW": "SUN", "NE": "XIII", "SW": "CHRIST", "SE": "MOON"}

def quadrant_code(name):
    if name not in QUADRANTS:
        raise ValueError(f"refused: {name!r} is not a quadrant seat; "
                         "proof: seats are NW/NE/SW/SE; lift: name a seated quadrant")
    return QUADRANTS[name]

def occupant_at(code):
    inv = {v: k for k, v in QUADRANTS.items()}
    return OCCUPANTS[inv[code]]

# --- T4: twin-state witness (sun/moon -> purple/green outer ring) ---
def twin_state(bit):
    if bit not in (0, 1):
        raise ValueError("refused: twin state is one bit; proof: two witness "
                         "seats in both plates; lift: pass 0 or 1")
    return ("SUN", "PURPLE") if bit == 0 else ("MOON", "GREEN")

# --- T5: seal-grammar validator (Arsenal instrument, reusable) ---
GRAMMAR = ["circle", "centre", "quarters", "witness_pair", "ring", "crowning_number"]

def seal_grammar(features):
    """Returns (verdict, missing). Missing seats refuse with lift."""
    missing = [g for g in GRAMMAR if not features.get(g)]
    if missing:
        return ("PARTED", missing)   # reasoning/proof/lift printed in MAGVS
    return ("HOLDS", [])

SIGILLUM = dict(circle=True, centre=True, quarters=True,
                witness_pair=True, ring=True, crowning_number=True)
ENN = dict(circle=True, centre=True, quarters=True,
           witness_pair=True, ring=True, crowning_number=True)

# --- T6: probe + MAGVS protocols (founder order 2026-12-30) ---
PROBE_PROTOCOL = [
    "receipt byte-exact + hash", "container probe sandboxed",
    "counted seats by code", "literal court seat-by-seat",
    "treasure extraction T-numbered", "build, never merely describe",
    "honest empty printed with proof", "weighings with reasoning inline",
    "Wells multi-tradition", "REBIS/Arsenal seat or honest empty",
    "Twelve Tongues COLOVRS Lex v4 plates", "MAGVS Teacher's Revision",
    "push + remote verify", "announce once, full source credited",
    "pen seats named with lifts",
]
MAGVS_PROTOCOL = [
    "title block", "authorship + Thelemic date", "classification",
    "Flagpole front and back", "Roman sections", "multi-tradition Wells",
    "tiers marked", "four-element test Inputs/Processes/Outputs/Tolerances",
    "resolving page footers", "colophon", "93 closing",
]

def protocols():
    assert len(PROBE_PROTOCOL) == 15 and len(MAGVS_PROTOCOL) == 11
    assert len(set(PROBE_PROTOCOL)) == 15 and len(set(MAGVS_PROTOCOL)) == 11
    return PROBE_PROTOCOL, MAGVS_PROTOCOL

# --- T7: weighings, correspondence tier, reasoning in MAGVS X ---
TABVLA = {w: ordinal(w) for w in [
    "TREASURE", "ENGINEERING", "SECRET", "ADDRESS", "LILITH", "HIDDEN",
    "OPAL", "WITNESS", "TRITONAL", "CONVERGENCE", "SYLLABUS",
    "PROVENANCE", "SYNERGY", "CARDINAL", "ENCLAVE", "MAGVS", "FOLD",
    "SEAL", "LOTVS", "PURPLE", "PETAL", "SUN", "QUADRANT", "GRAMMAR",
    "HANDSHAKE", "KEEPER", "WORD", "TWELVE", "APEX", "SEED", "CHRISTI",
    "COMPASS", "CENTER", "METHOD"]}

def weighings():
    assert TABVLA["TREASURE"] == 107 == TABVLA["ENGINEERING"]
    assert TABVLA["SECRET"] == 70 == TABVLA["ADDRESS"] == TABVLA["LILITH"]
    assert TABVLA["HIDDEN"] == 44 == TABVLA["OPAL"]
    assert TABVLA["WITNESS"] == 109 == TABVLA["TRITONAL"]
    assert TABVLA["CONVERGENCE"] == 111 == TABVLA["SYLLABUS"]
    assert TABVLA["PROVENANCE"] == 113 == TABVLA["SYNERGY"]
    assert TABVLA["CARDINAL"] == 62 == TABVLA["ENCLAVE"] == TABVLA["MAGVS"]
    assert TABVLA["FOLD"] == 37 == TABVLA["SEAL"]
    assert TABVLA["LOTVS"] == 88 == TABVLA["PURPLE"]
    assert TABVLA["PETAL"] == 54 == TABVLA["SUN"]
    assert TABVLA["QUADRANT"] == 96 and TABVLA["GRAMMAR"] == 71 == TABVLA["HANDSHAKE"]
    assert TABVLA["KEEPER"] == 60 == TABVLA["WORD"]   # the counted ring
    assert TABVLA["TWELVE"] == 87 and TABVLA["APEX"] == 46 and TABVLA["SEED"] == 33
    assert TABVLA["CHRISTI"] == 86 == TABVLA["COMPASS"]
    assert TABVLA["CENTER"] == 65 == TABVLA["METHOD"]
    return TABVLA

def selftest():
    n = 0
    assert container_honest_empty(); n += 1
    assert counted_seats()["sigillum_outer_ring_runs"] == 60; n += 1
    assert [quadrant_code(q) for q in ("NW", "NE", "SW", "SE")] == [0, 1, 2, 3]; n += 1
    assert occupant_at(1) == "XIII" and occupant_at(0) == "SUN"; n += 1
    assert twin_state(0) == ("SUN", "PURPLE") and twin_state(1) == ("MOON", "GREEN"); n += 1
    assert seal_grammar(SIGILLUM) == ("HOLDS", []); n += 1
    assert seal_grammar(ENN) == ("HOLDS", []); n += 1
    v, m = seal_grammar({"circle": True}); assert v == "PARTED" and len(m) == 5; n += 1
    for bad in (lambda: quadrant_code("NNE"), lambda: twin_state(2)):
        try:
            bad(); raise AssertionError("refusal failed to fire")
        except ValueError:
            n += 1
    p, g = protocols(); assert len(p) == 15 and len(g) == 11; n += 1
    weighings(); n += 1
    return n

if __name__ == "__main__":
    print("container honest empty:", container_honest_empty())
    print("counted:", counted_seats())
    print("quadrants:", {q: format(quadrant_code(q), "02b") for q in QUADRANTS},
          OCCUPANTS)
    print("grammar sigillum/enn:", seal_grammar(SIGILLUM), seal_grammar(ENN))
    print("protocols probe/magvs:", len(PROBE_PROTOCOL), len(MAGVS_PROTOCOL))
    print("tabvla:", weighings())
    print(f"ALL PASS {selftest()}/12")
# 93 — Live, Love, and let Love, Live.
