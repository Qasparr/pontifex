#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge."
# CENSVS.PY -- Lex Stellarrvm v4 need audit, seat 1: census every
# distinct printable codepoint used in tonight's unbuilt-parts work
# (slices a/b/c, text + decompressed corpora) and test each against
# the union cmap of the v3 Familia (21 faces, family-66 dir).
# DOCTRINE: a gap is a codepoint the work uses that no v3 face can
# draw; reasoning rides with the assignment, proof or it is a claim.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XXI day of December, Dies Lunae, Sol in Sagittarius,
# Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism -- Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 -- Free to Learn, Visible Credit, Billions Clause
# Inputs: slice a/b/c files; 21 v3 TTF cmaps.
# Processes: decode -> distinct codepoints -> union-cmap difference.
# Outputs: census.json (counts, gaps with provenance files).
# Tolerances: zero -- every used codepoint seated or named a gap.
# =====================================================================
import bz2, json, unicodedata
from collections import defaultdict
from pathlib import Path
from fontTools.ttLib import TTFont

HOME = Path.home()
BASE = HOME / "workspace/pontifex/research/unbuilt-parts-2026-12-21"
FAMILIA = HOME / "workspace/pontifex/fonts/lex-stellarrvm-family-66"
HERE = Path(__file__).resolve().parent
TEXT_SUFFIXES = {".md", ".py", ".json", ".csv", ".txt", ".tsv"}

def read_text(path):
    # MECHANISM: bz2 corpora decompress; text decodes utf-8 strict,
    # failures counted, never silently dropped.
    if path.suffix == ".bz2":
        return bz2.decompress(path.read_bytes()).decode("utf-8", "strict")
    return path.read_text(encoding="utf-8", errors="strict")

def main():
    # MECHANISM: union cmap of all v3 faces + per-face counts.
    faces, union = {}, set()
    for f in sorted(FAMILIA.glob("*.ttf")):
        cmap = set(TTFont(f, lazy=True).getBestCmap())
        faces[f.name] = len(cmap)
        union |= cmap
    # MECHANISM: census per slice; provenance = files using the char.
    slices, provenance, decode_failures = {}, defaultdict(set), []
    all_used = set()
    for slice_dir in sorted(BASE.glob("slice-*")):
        if slice_dir.name.startswith("slice-d"):
            continue
        used, files = set(), 0
        for p in sorted(slice_dir.rglob("*")):
            if not p.is_file() or "__pycache__" in p.parts:
                continue
            if p.suffix not in TEXT_SUFFIXES and p.suffix != ".bz2":
                continue
            try:
                text = read_text(p)
            except Exception as exc:  # named, never vanished
                decode_failures.append(f"{p}: {exc}")
                continue
            files += 1
            for ch in text:
                cp = ord(ch)
                if unicodedata.category(ch).startswith("C") and ch not in "\t\n":
                    continue
                used.add(cp)
                provenance[cp].add(str(p.relative_to(BASE)))
        slices[slice_dir.name] = {"files": files, "distinct": len(used),
                                  "gaps": sorted(used - union)}
        all_used |= used
    gaps = sorted(all_used - union)
    report = {
        "v3_faces": faces, "v3_face_count": len(faces),
        "v3_union_cmap": len(union),
        "tonight_distinct_codepoints": len(all_used),
        "tonight_covered": len(all_used & union),
        "gap_count": len(gaps),
        "gaps": [{
            "codepoint": f"U+{cp:04X}", "char": chr(cp),
            "name": unicodedata.name(chr(cp), "<unnamed>"),
            "category": unicodedata.category(chr(cp)),
            "files": sorted(provenance[cp]),
        } for cp in gaps],
        "per_slice": {k: {"files": v["files"], "distinct": v["distinct"],
                          "gap_count": len(v["gaps"])}
                      for k, v in slices.items()},
        "decode_failures": decode_failures,
        "non_ascii_used": len([c for c in all_used if c > 127]),
        "non_ascii_covered": len([c for c in all_used & union if c > 127]),
    }
    (HERE / "census.json").write_text(
        json.dumps(report, indent=1, ensure_ascii=False))
    print(json.dumps({k: v for k, v in report.items()
                      if k not in ("gaps", "v3_faces")}, indent=1))
    for g in report["gaps"]:
        print(g["codepoint"], repr(g["char"]), g["name"], g["files"][:3])

if __name__ == "__main__":
    main()
# =====================================================================
# 93 -- Live, Love, and let Love, Live.
# =====================================================================
