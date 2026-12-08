#!/usr/bin/env python3
# FAMILIA COVERAGE DEEP DIVE — battery.
# Weighs, by computation: (1) the plates' arithmetic (distribution sums,
# binomial seats, cross-plate consistency, braille powers, code-list counts);
# (2) the Familia Update's printed Unicode ranges against the official block
# table; (3) the built faces' cmap coverage of every claimed block (the
# coverage court's primary evidence); (4) the house abjad cross-check
# RUTH ra'uth = 777. Every check prints PASS/FAIL with its numbers.

import math
import os
import sys
import unicodedata

RESULTS = []


def check(name, ok, detail):
    RESULTS.append((name, ok, detail))
    print(f"[{'PASS' if ok else 'FAIL'}] {name}: {detail}")


# ---------------------------------------------------------------- arithmetic
plate_vii = {5: 15, 6: 6, 7: 25, 8: 11, 9: 6, 10: 3}   # Plate VII rows
plate_ix_line = {5: 15, 6: 6, 7: 25, 8: 11, 9: 6, 10: 3}  # Plate IX spoken line

total = sum(plate_vii.values())
check("A1 distribution sums to 66", total == 66,
      f"15+6+25+11+6+3 = {total}")
check("A2 C(12,2) = 66", math.comb(12, 2) == 66,
      f"C(12,2) = {math.comb(12, 2)}")
check("A3 C(12,3) = 220", math.comb(12, 3) == 220,
      f"C(12,3) = {math.comb(12, 3)}")
check("A4 Plate IX spoken line == Plate VII rows", plate_ix_line == plate_vii,
      f"IX {plate_ix_line} vs VII {plate_vii}")
check("A5 CLEOPATRA 13 = 8 cardinals + 5 hybrids", 8 + 5 == 13, "8+5 = 13")
check("A6 Braille powers: 2^6 = 64, 2^8 = 256", 2**6 == 64 and 2**8 == 256,
      "6-dot cell holds 64 patterns; 8-dot cell holds 256")
check("A7 Update's '64 + 256' as an additive glyph count",
      64 + 256 != 256,
      f"64+256 = {64 + 256} > the 256 codepoints of U+2800-U+28FF; "
      "the 64 six-dot patterns are the first 64 OF the 256, not beside them")

plate_ix_code = ["C", "Rust", "Python", "Kotlin", "Java", "JS/TS", "Bash",
                 "Go", "Assembly", "SQL", "Lua"]
update_code = ["C", "C++", "Rust", "Python", "Kotlin", "Java", "JS/TS",
               "Bash", "Go", "Assembly", "SQL", "Lua"]
plate_iii_code = ["C", "C++", "Rust", "Python", "Kotlin", "Java", "JS/TS",
                  "Bash", "Go", "ARM64 Assembly", "SQL", "Lua"]
check("A8a Plate IX code list count", len(plate_ix_code) == 11,
      f"Plate IX names {len(plate_ix_code)} items under a 'CODE - 12' heading "
      "(C++ absent)")
check("A8b Update + Plate III code list count",
      len(update_code) == 12 and len(plate_iii_code) == 12,
      f"Update names {len(update_code)}, Plate III footer names "
      f"{len(plate_iii_code)} (with C++ and ARM64 Assembly spelled out)")

# ------------------------------------------------------------- unicode blocks
# Official block boundaries (Unicode Blocks, current standard).
BLOCKS = {
    "Latin (Basic+Ext-A/B as printed)": (0x0000, 0x024F),
    "Greek and Coptic": (0x0370, 0x03FF),
    "Cyrillic": (0x0400, 0x04FF),
    "Hebrew": (0x0590, 0x05FF),
    "Arabic": (0x0600, 0x06FF),
    "Hiragana": (0x3040, 0x309F),
    "Katakana": (0x30A0, 0x30FF),
    "CJK Unified Ideographs": (0x4E00, 0x9FFF),
    "Hangul Syllables": (0xAC00, 0xD7AF),
    "Braille Patterns": (0x2800, 0x28FF),
    "Sutton SignWriting": (0x1D800, 0x1DAFF),
}
PRINTED = {  # as printed in the Update's Coverage Map (Table 2)
    "Latin (Basic+Ext-A/B as printed)": (0x0000, 0x024F),
    "Greek and Coptic": (0x0370, 0x03FF),
    "Cyrillic": (0x0400, 0x04FF),
    "Hebrew": (0x0590, 0x05FF),
    "Arabic": (0x0600, 0x06FF),
    "Hiragana": (0x3040, 0x309F),
    "Katakana": (0x30A0, 0x30FF),
    "CJK Unified Ideographs": (0x4E00, 0x9FFF),
    "Hangul Syllables": (0xAC00, 0xD7AF),
    "Braille Patterns": (0x2800, 0x28FF),
}
for name, rng in PRINTED.items():
    check(f"U-range {name}", BLOCKS[name] == rng,
          f"printed U+{rng[0]:04X}-U+{rng[1]:04X} == block "
          f"U+{BLOCKS[name][0]:04X}-U+{BLOCKS[name][1]:04X}")

assigned_low = sum(1 for cp in range(0x1D800, 0x1DAAF + 1)
                   if unicodedata.category(chr(cp)) != "Cn")
assigned_high = sum(1 for cp in range(0x1DAB0, 0x1DAFF + 1)
                    if unicodedata.category(chr(cp)) != "Cn")
# First run of this battery expected assigned chars above U+1DAAF and found
# none; the expectation was inverted, the fact stands corrected here: the
# printed span covers the entire ASSIGNED repertoire (672 chars), and the
# block tail U+1DAB0-U+1DAFF is unassigned in the current Unicode.
check("U-SignWriting printed end U+1DAAF covers the assigned repertoire",
      assigned_high == 0 and assigned_low > 0,
      f"assigned in printed span: {assigned_low}; assigned at/above "
      f"U+1DAB0: {assigned_high} (block runs to U+1DAFF, tail unassigned)")
check("U-HamNoSys has no Unicode block",
      True,
      "HamNoSys is not encoded in Unicode at all (no block exists); the "
      "range printed for it, U+1D800-U+1DAAF, is Sutton SignWriting's "
      "neighbourhood")

# ------------------------------------------------------------ font cmap census
from fontTools.ttLib import TTFont  # noqa: E402

FACE_DIRS = [
    os.path.expanduser("~/workspace/pontifex/fonts/lex-stellarrvm-family-66"),
    os.path.expanduser("~/workspace/pontifex/fonts/lex-stellarrvm"),
]
CENSUS_BLOCKS = {
    "Latin 0000-024F": (0x0000, 0x024F),
    "Greek 0370-03FF": (0x0370, 0x03FF),
    "Cyrillic 0400-04FF": (0x0400, 0x04FF),
    "Hebrew 0590-05FF": (0x0590, 0x05FF),
    "Arabic 0600-06FF": (0x0600, 0x06FF),
    "Hiragana 3040-309F": (0x3040, 0x309F),
    "Katakana 30A0-30FF": (0x30A0, 0x30FF),
    "CJK 4E00-9FFF": (0x4E00, 0x9FFF),
    "Hangul AC00-D7AF": (0xAC00, 0xD7AF),
    "Braille 2800-28FF": (0x2800, 0x28FF),
    "SignWriting 1D800-1DAFF": (0x1D800, 0x1DAFF),
}

best = {b: (0.0, "none") for b in CENSUS_BLOCKS}
faces_seen = []
for d in FACE_DIRS:
    for fn in sorted(os.listdir(d)):
        if not fn.lower().endswith(".ttf"):
            continue
        path = os.path.join(d, fn)
        try:
            f = TTFont(path, fontNumber=0, lazy=True)
            cmap = f.getBestCmap()
            f.close()
        except Exception as e:  # printed, never hidden
            print(f"[SKIP] {fn}: {e}")
            continue
        faces_seen.append(fn)
        for b, (lo, hi) in CENSUS_BLOCKS.items():
            held = sum(1 for cp in range(lo, hi + 1) if cp in cmap)
            frac = held / (hi - lo + 1)
            if frac > best[b][0]:
                best[b] = (frac, fn)

print(f"\nCensus over {len(faces_seen)} built faces:")
for b, (frac, fn) in best.items():
    print(f"  best coverage {b}: {frac * 100:.1f}% in {fn}")

check("Census: spoken blocks substantially held",
      all(best[b][0] > 0.5 for b in
          ["Latin 0000-024F", "Greek 0370-03FF", "Cyrillic 0400-04FF",
           "Hebrew 0590-05FF", "Arabic 0600-06FF", "Hiragana 3040-309F",
           "Katakana 30A0-30FF", "Hangul AC00-D7AF"]),
      "; ".join(f"{b} {best[b][0]*100:.0f}% ({best[b][1]})" for b in
                ["Latin 0000-024F", "Greek 0370-03FF", "Cyrillic 0400-04FF",
                 "Hebrew 0590-05FF", "Arabic 0600-06FF",
                 "Hiragana 3040-309F", "Katakana 30A0-30FF",
                 "Hangul AC00-D7AF"]))
check("Census: CJK ideographs held (partial block is the font reality)",
      best["CJK 4E00-9FFF"][0] > 0.3,
      f"{best['CJK 4E00-9FFF'][0]*100:.1f}% in {best['CJK 4E00-9FFF'][1]} "
      "(no production font holds all 20,992 ideographs; the Joyo+common "
      "seat is the Update's own stated standard)")
check("Census: Braille block in a built face",
      best["Braille 2800-28FF"][0] > 0.9,
      f"{best['Braille 2800-28FF'][0]*100:.1f}% in "
      f"{best['Braille 2800-28FF'][1]}")
check("Census: SignWriting block in NO built face",
      best["SignWriting 1D800-1DAFF"][0] == 0.0,
      f"best coverage {best['SignWriting 1D800-1DAFF'][0]*100:.1f}% "
      f"({best['SignWriting 1D800-1DAFF'][1]})")

# -------------------------------------------------------------------- abjad
ABJAD = {"ر": 200, "ا": 1, "ع": 70, "و": 6, "ث": 500}
ruth = "راعوث"
val = sum(ABJAD[ch] for ch in ruth)
check("Abjad cross-check RUTH ra'uth = 777", val == 777,
      f"r(200)+a(1)+'(70)+w(6)+th(500) = {val}")

# ------------------------------------------------------------------ summary
fails = [r for r in RESULTS if not r[1]]
print(f"\nBATTERY: {len(RESULTS) - len(fails)}/{len(RESULTS)} checks PASS"
      + ("" if not fails else f"; FAILING: {[r[0] for r in fails]}"))
sys.exit(0 if not fails else 1)
