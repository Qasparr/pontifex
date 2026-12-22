#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge."
# TEST_LEX_V4.PY -- Lex Stellarrvm Familia v4 diagnostics: face
# count, Version 4.000 metadata, union cmap, broken-glyph count,
# census coverage, render regression, audit hash integrity.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XXI day of December, Dies Lunae, Sol in Sagittarius,
# Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism -- Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 -- Free to Learn, Visible Credit, Billions Clause
# Inputs: package/. Processes: assert. Outputs: PASS count.
# Tolerances: zero.
# =====================================================================
import hashlib, json
from pathlib import Path
from fontTools.ttLib import TTFont

HERE = Path(__file__).resolve().parent
PKG = HERE / "package"

def main():
    audit = json.loads((PKG / "LEX-V4-AUDIT.json").read_text())
    census = json.loads((PKG / "census.json").read_text())
    render = json.loads((PKG / "render-report.json").read_text())
    checks = []
    def check(name, ok):
        checks.append((name, bool(ok)))
    fonts = sorted((PKG / "fonts").glob("*.ttf"))
    check("31 faces", len(fonts) == 31 == audit["face_count"])
    union = set()
    versions_ok, hashes_ok = True, True
    by_name = {r["file"]: r for r in audit["faces"]}
    for f in fonts:
        t = TTFont(f, lazy=True)
        union |= set(t.getBestCmap())
        versions_ok &= (t["name"].getDebugName(5) or "").startswith(
            "Version 4.000")
        hashes_ok &= hashlib.sha256(f.read_bytes()).hexdigest() == \
            by_name[f.name]["sha256"]
    check("all Version 4.000", versions_ok)
    check("audit hashes match files", hashes_ok)
    check("union cmap 54286", len(union) == 54286 ==
          audit["v4_union_cmap"])
    check("broken glyphs 0",
          audit["glyph_regression"]["broken_count"] == 0)
    check("discovered vs v3 zip 1709",
          audit["glyph_regression"]
          ["discovered_vs_shipped_v3_count"] == 1709)
    check("discovered vs core 18486",
          audit["glyph_regression"]
          ["discovered_vs_family66_core_count"] == 18486)
    check("census 150 used / 148 covered / gaps TAB+LF",
          census["tonight_distinct_codepoints"] == 150 and
          census["tonight_covered"] == 148 and
          [g["codepoint"] for g in census["gaps"]] ==
          ["U+0009", "U+000A"])
    check("non-ascii 53/53 covered",
          census["non_ascii_used"] == census["non_ascii_covered"] == 53)
    check("render 27/27 PASS",
          len(render) == 27 and
          all(r["render"] == "PASS" for r in render))
    check("five v3 seats present", all(
        (PKG / "fonts" / f"LexStellarrvm-{s}.ttf").exists() for s in
        ("Cherokee", "CanadianAboriginal", "Tifinagh",
         "EgyptianHieroglyphs", "Gurmukhi")))
    for name, ok in checks:
        print(("PASS" if ok else "FAIL"), name)
    passed = sum(ok for _, ok in checks)
    print(f"{passed}/{len(checks)}")
    assert passed == len(checks)

if __name__ == "__main__":
    main()
# =====================================================================
# 93 -- Live, Love, and let Love, Live.
# =====================================================================
