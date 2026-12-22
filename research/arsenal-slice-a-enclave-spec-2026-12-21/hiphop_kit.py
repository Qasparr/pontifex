#!/usr/bin/env python3
"""93 — Hip-Hop doctrine kit (source-seated, claims NOT-SEATED). XXI Dec 2026.
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR).
All Rights Reserved without Prejudice. Under the Authority of the Living Man,
standing in his Reservation. EE-ARR-FR 1.2. Scientific Illuminism.

MECHANISM: source census (hashes, duplicate detection) + doctrine claim
slots that refuse seating without source/page/reasoning + meter/bar math +
sheet-first track-package validator (production law: audio never travels
alone; lyrics raw and uncut — this kit has NO sanitize/clean-version road).
DOCTRINE: Hip-Hop was SPEC/source-only (SLICE-A sII.8): the NEGRVM/ALBVM/
REDRVM triad PDFs exist; no house instrument courted their claims. This kit
builds the instrument; the claims themselves stay founder-pen, slots empty.
No source text is reproduced.
"""
import hashlib, json, re
from pathlib import Path
from knox_shim_spec import GateRefusal, ordinal

WEIGHINGS = {w: ordinal(w) for w in
             ("HIPHOP","NEGRVM","ALBVM","REDRVM","KANYE","CLEOPATRA","FLOW","RHYME")}
# Reasoning: HIPHOP 72; triad 79/50/80 (sum 209); KANYE 56 joins built 56 Bank
# (LIGHT/WILL/SIGIL/EQUAL/FLOW) — the Pig-Latin decoding seat, correspondence
# tier, beside Denunciation Calibration (decoder FAILS as evidence, Dec 14);
# CLEOPATRA 91 of record. FLOW 56 exact joint printed, not inflated.

def census_sources(paths):
    rows, by_hash = [], {}
    for p in paths:
        p = Path(p)
        if not p.exists():
            rows.append({"path": str(p), "exists": False}); continue
        h = hashlib.sha256(p.read_bytes()).hexdigest()
        rows.append({"path": str(p), "exists": True, "bytes": p.stat().st_size,
                     "sha256": h})
        by_hash.setdefault(h, []).append(str(p))
    dups = {h: ps for h, ps in by_hash.items() if len(ps) > 1}
    return {"sources": rows, "duplicate_groups": dups,
            "note": "duplicates marked, neither vanished (DOSSIER sII)"}

class DoctrineSlots:
    """Triad claim slots. Empty is not filled by invention."""
    SEATS = ("NEGRVM", "ALBVM", "REDRVM")
    def __init__(self): self.claims = {s: [] for s in self.SEATS}
    def seat_claim(self, seat, claim, source, page, reasoning):
        if seat not in self.SEATS:
            raise GateRefusal("hiphop_claim", f"seat {seat} not in triad {self.SEATS}",
                              "source of record is the NEGRVM triad", "founder names the seat")
        missing = [n for n, v in (("claim", claim), ("source", source),
                                  ("page", page), ("reasoning", reasoning)) if not str(v).strip()]
        if missing:
            raise GateRefusal("hiphop_claim",
                              f"claim cannot seat without {missing} (777 law: reasoning rides "
                              "with the assignment; a value without it is not shippable)",
                              "SLICE-A sII.8 lift: founder names claims to court",
                              "founder supplies claim + source + page + reasoning")
        entry = {"claim": claim, "source": source, "page": page,
                 "reasoning": reasoning, "tier": "DESCRIBED-pending-court"}
        self.claims[seat].append(entry); return entry
    def census(self):
        return {s: (len(v) if v else "EMPTY-NOT-SEATED") for s, v in self.claims.items()}

def bar_math(bpm, bars=16, beats_per_bar=4):
    if not (20 <= bpm <= 300):
        raise GateRefusal("bar_math", f"BPM {bpm} outside 20..300", "meter sanity",
                          "seat a real tempo")
    sec_per_bar = beats_per_bar * 60.0 / bpm
    return {"bpm": bpm, "bars": bars, "sec_per_bar": round(sec_per_bar, 6),
            "total_sec": round(sec_per_bar * bars, 6),
            "sixteenth_sec": round(60.0 / bpm / 4, 6)}
def rhyme_scheme(lines):
    """End-word scheme tagging (exact end-word match only — honest floor,
    no phonetic claim). Returns scheme letters + end words."""
    ends, scheme, seen = [], [], {}
    for ln in lines:
        words = re.findall(r"[A-Za-z']+", ln)
        end = words[-1].lower() if words else ""
        ends.append(end)
        if end not in seen: seen[end] = chr(ord("A") + len(seen))
        scheme.append(seen[end])
    return {"scheme": "".join(scheme), "end_words": ends,
            "tier": "exact-match floor; slant rhyme NOT-SEATED (needs phonetic seat)"}
def validate_track_package(pkg):
    """Production law seats: sheet + lyrics + audio; raw flag preserved."""
    required = ("sheet_music", "lyrics", "audio")
    missing = [k for k in required if not pkg.get(k)]
    if missing:
        raise GateRefusal("track_package",
                          f"missing {missing}: sheet music ships with all tracks, "
                          "audio never travels alone (2026-11-02)",
                          "production law of record",
                          "supply sheet (or transcription, never fabricated) + lyrics + audio")
    if pkg.get("clean_version_requested"):
        raise GateRefusal("track_package",
                          "lyrics stay raw and uncut; no clean version unless founder orders one",
                          "house law 2026-11-10/11; Gate Ledger ENTRY-016",
                          "founder order for a clean version, by name")
    return {"verdict": "PACKAGE-COMPLETE", "seats": list(required),
            "lyrics_raw": bool(pkg.get("lyrics_raw", True))}

if __name__ == "__main__":
    print(json.dumps({"weighings": WEIGHINGS, "label": "SPEC/source-only -> kit BUILT, claims NOT-SEATED"}, indent=1))
# Method of Science. Aim of Religion. 93 — Live, Love, and let Love, Live.
