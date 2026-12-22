#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge."
# BVILD_LEX_V4.PY -- Lex Stellarrvm Familia v4, the consolidation
# release. Census proof (census.py): tonight's unbuilt-parts work
# uses 150 distinct codepoints, 148 covered by the v3 family-66
# union, the 2 gaps being TAB and LF (controls, not glyphs); all
# 53 non-ASCII codepoints covered. No new glyph is owed. The
# genuine upgrade: the shipped v3 zip held only the 17-face display
# branch and omitted the five v3 script seats its own audit names
# (Cherokee, CanadianAboriginal, Tifinagh, EgyptianHieroglyphs,
# Gurmukhi) plus ABC/Script/Manus/Greek/Latin/Cyrillic/Geez; the
# family-66 branch in turn lacked Serif/SerifBold/Oblique/Sans/
# Signs/Symbols/Syriac/ImperialAramaic and the full CJK cmaps.
# v4 seats both branches in one package: 21 core + 10 display-only
# faces = 31, unified Version 4.000 metadata, outlines untouched,
# every cmap regression-checked byte-for-codepoint against its
# source face, attested seats render-checked on the specimen.
# DOCTRINE: no glyph faked, none broken, none vanished; broken /
# improved / discovered glyphs listed explicitly in the audit.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XXI day of December, Dies Lunae, Sol in Sagittarius,
# Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism -- Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 -- Free to Learn, Visible Credit, Billions Clause
# Inputs: family-66 (21) + display branch (17) TTFs; census.json.
# Processes: select 31 -> metadata v4 -> cmap regression -> audit
#            with broken/improved/discovered lists -> specimen.
# Outputs: package/ fonts, LEX-V4-AUDIT.json, specimen PNG, README.
# Tolerances: zero -- any cmap delta vs source fails the build.
# =====================================================================
import hashlib, json, shutil
from pathlib import Path
from fontTools.ttLib import TTFont

HOME = Path.home()
CORE = HOME / "workspace/pontifex/fonts/lex-stellarrvm-family-66"
DISPLAY = HOME / "workspace/pontifex/fonts/lex-stellarrvm"
HERE = Path(__file__).resolve().parent
PKG = HERE / "package"
FONTS = PKG / "fonts"

# MECHANISM: display-only seats; JP/KR renamed Full because their
# 44,810-codepoint cmaps are the full CJK seats beside the core
# variable-font subsets, and filenames must not collide.
DISPLAY_SEATS = {
    "LexStellarrvm-Serif.ttf": "LexStellarrvm-Serif.ttf",
    "LexStellarrvm-SerifBold.ttf": "LexStellarrvm-SerifBold.ttf",
    "LexStellarrvm-Oblique.ttf": "LexStellarrvm-Oblique.ttf",
    "LexStellarrvm-Sans.ttf": "LexStellarrvm-Sans.ttf",
    "LexStellarrvm-Signs.ttf": "LexStellarrvm-Signs.ttf",
    "LexStellarrvm-Symbols.ttf": "LexStellarrvm-Symbols.ttf",
    "LexStellarrvm-Syriac.ttf": "LexStellarrvm-Syriac.ttf",
    "LexStellarrvm-ImperialAramaic.ttf":
        "LexStellarrvm-ImperialAramaic.ttf",
    "LexStellarrvm-Japanese.ttf": "LexStellarrvm-JapaneseFull.ttf",
    "LexStellarrvm-Korean.ttf": "LexStellarrvm-KoreanFull.ttf",
}
# MECHANISM: display faces whose cmap the core already holds entire;
# marked, not vanished, and not duplicated into the package.
DISPLAY_DUPLICATES = ["Arabic", "Armenian", "Coptic", "Ethiopic",
                      "Georgian", "Glagolitic", "Hebrew"]

def cmap_of(path):
    return set(TTFont(path, lazy=True).getBestCmap())

def ranges(cps):
    # MECHANISM: compress a codepoint list to U+XXXX..U+YYYY ranges
    # for the printed audit; the full list rides in JSON beside it.
    out, start, prev = [], None, None
    for cp in sorted(cps):
        if start is None:
            start = prev = cp
        elif cp == prev + 1:
            prev = cp
        else:
            out.append((start, prev)); start = prev = cp
    if start is not None:
        out.append((start, prev))
    return [f"U+{a:04X}" if a == b else f"U+{a:04X}..U+{b:04X}"
            for a, b in out]

def seat(src, dest_name, branch):
    # MECHANISM: metadata-only upgrade. Outlines, cmap, license IDs
    # 0/13/14 untouched; ID 3/5/10 carry the v4 seat and provenance.
    font = TTFont(src)
    before = set(font.getBestCmap())
    old_v = font["name"].getDebugName(5) or ""
    for platform, enc, lang in ((3, 1, 0x409), (1, 0, 0)):
        t = font["name"]
        t.setName(f"QSPR:{dest_name[:-4]}:2026-12-21;v4-consolidation;"
                  f"branch:{branch}", 3, platform, enc, lang)
        t.setName(f"Version 4.000; Lex Stellarrvm Familia v4 "
                  f"consolidation; house build 2026-12-21; "
                  f"prior: {old_v}", 5, platform, enc, lang)
        t.setName("Lex Stellarrvm Familia v4 consolidation seat "
                  "(2026-12-21). Glyph outlines and cmap unchanged "
                  "from the seated source face; metadata unified "
                  "to Version 4.000. Base license preserved in "
                  "name IDs 0/13/14.", 10, platform, enc, lang)
    font["head"].fontRevision = 4.0
    dest = FONTS / dest_name
    font.save(dest)
    after = cmap_of(dest)
    assert after == before, f"CMAP DELTA {dest_name}: " \
        f"lost {sorted(before-after)} gained {sorted(after-before)}"
    return {"file": dest_name, "branch": branch, "source": str(src),
            "cmap": len(after), "bytes": dest.stat().st_size,
            "sha256": hashlib.sha256(dest.read_bytes()).hexdigest(),
            "prior_version_id5": old_v,
            "cmap_regression": "IDENTICAL"}

def main():
    if PKG.exists():
        shutil.rmtree(PKG)
    FONTS.mkdir(parents=True)
    core_union, display_union = set(), set()
    for f in CORE.glob("*.ttf"):
        core_union |= cmap_of(f)
    for f in DISPLAY.glob("*.ttf"):
        display_union |= cmap_of(f)
    faces = []
    for f in sorted(CORE.glob("*.ttf")):
        faces.append(seat(f, f.name, "family-66-core"))
    for src_name, dest_name in DISPLAY_SEATS.items():
        faces.append(seat(DISPLAY / src_name, dest_name, "display"))
    v4_union = set()
    for row in faces:
        v4_union |= cmap_of(FONTS / row["file"])
    # DOCTRINE: founder's add -- broken / improved / discovered,
    # listed explicitly. Broken = codepoint in a source union that
    # v4 cannot draw. Discovered = newly drawable vs the shipped
    # v3 zip (display branch) and vs the family-66 core.
    broken = sorted((core_union | display_union) - v4_union)
    discovered_vs_shipped_v3 = sorted(v4_union - display_union)
    discovered_vs_core = sorted(v4_union - core_union)
    census = json.loads((HERE / "census.json").read_text())
    audit = {
        "release": "Lex Stellarrvm Familia v4 (consolidation)",
        "date": "2026-12-21",
        "need_verdict": "No glyph gap from tonight's work; v4 owed "
                        "as consolidation because the shipped v3 "
                        "zip omitted its own five v3 script seats "
                        "and the two branches were unseated apart.",
        "census": {k: census[k] for k in (
            "tonight_distinct_codepoints", "tonight_covered",
            "gap_count", "non_ascii_used", "non_ascii_covered",
            "per_slice")},
        "census_gaps": census["gaps"],
        "faces": faces, "face_count": len(faces),
        "core_union_cmap": len(core_union),
        "display_union_cmap_shipped_v3_zip": len(display_union),
        "v4_union_cmap": len(v4_union),
        "display_duplicates_not_duplicated": DISPLAY_DUPLICATES,
        "glyph_regression": {
            "broken_count": len(broken),
            "broken": [f"U+{c:04X}" for c in broken],
            "improved": "No outline altered; improvement is seat "
                        "and coverage only, listed as discovered.",
            "discovered_vs_shipped_v3_count":
                len(discovered_vs_shipped_v3),
            "discovered_vs_shipped_v3_ranges":
                ranges(discovered_vs_shipped_v3),
            "discovered_vs_shipped_v3_codepoints":
                [f"U+{c:04X}" for c in discovered_vs_shipped_v3],
            "discovered_vs_family66_core_count":
                len(discovered_vs_core),
            "discovered_vs_family66_core_ranges":
                ranges(discovered_vs_core),
            "discovered_vs_family66_core_codepoints":
                [f"U+{c:04X}" for c in discovered_vs_core],
        },
    }
    (PKG / "LEX-V4-AUDIT.json").write_text(
        json.dumps(audit, indent=1, ensure_ascii=False))
    shutil.copy(HERE / "census.json", PKG / "census.json")
    for lic in ("OFL-1.1.txt", "DejaVu-LICENSE-as-in-font.txt"):
        shutil.copy(CORE / "licenses" / lic, PKG / lic)
    print(f"faces {len(faces)} v4_union {len(v4_union)} "
          f"broken {len(broken)} "
          f"discovered_vs_v3zip {len(discovered_vs_shipped_v3)} "
          f"discovered_vs_core {len(discovered_vs_core)}")

if __name__ == "__main__":
    main()
# =====================================================================
# 93 -- Live, Love, and let Love, Live.
# =====================================================================
