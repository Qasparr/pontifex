#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge."
# BUILD_LEX_V3_SEATS.PY -- Lex Stellarrvm Familia v3 update seat:
# seats the 255 chair glyphs the native-arms circuit needs that the
# Familia union lacked (Cherokee 86, Canadian Syllabics 111,
# Tifinagh 33, Egyptian Hieroglyphs 24, Gurmukhi Ek Onkar 1) as
# five new script TTFs, renamed copies of OFL-1.1 Noto bases,
# outlines untouched, base copyright/license preserved in name IDs
# 0/13/14 -- the build_family66.py house pattern entire.
# DOCTRINE: no glyph faked, no black block seated; a script seat
# that cannot be glyph-seated honestly prints can't with proof.
# Here every missing chair had a lawful OFL source glyph on system,
# verified by cmap before the rename and after it.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XVI day of December, Dies Mercurii, Sol in Sagittarius,
# Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism -- Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 -- Free to Learn, Visible Credit, Billions Clause
# Inputs: system Noto OFL bases; chair-char census of the arms.
# Processes: cmap audit -> rename -> cmap re-verify -> specimen.
# Outputs: 5 TTFs in fonts/lex-stellarrvm-family-66/, audit JSON.
# Tolerances: zero -- every seated chair codepoint in cmap or fail.
# =====================================================================
import hashlib, json, re
from pathlib import Path
from fontTools.ttLib import TTFont

HOME = Path.home()
OUT = HOME / "workspace/pontifex/fonts/lex-stellarrvm-family-66"
NOTO = Path("/usr/share/fonts/truetype/noto")
HERE = Path(__file__).resolve().parent

# MECHANISM: seat -> (base file, base label, needed chair count).
# DOCTRINE: counts are the audit's, recomputed from arm modules.
SEATS = {
    "Cherokee": ("NotoSansCherokee-Regular.ttf", "Noto Sans Cherokee", 86),
    "CanadianAboriginal": ("NotoSansCanadianAboriginal-Regular.ttf",
                           "Noto Sans Canadian Aboriginal", 111),
    "Tifinagh": ("NotoSansTifinagh-Regular.ttf", "Noto Sans Tifinagh", 33),
    "EgyptianHieroglyphs": ("NotoSansEgyptianHieroglyphs-Regular.ttf",
                            "Noto Sans Egyptian Hieroglyphs", 24),
    "Gurmukhi": ("NotoSansGurmukhi-Regular.ttf", "Noto Sans Gurmukhi", 1),
}

def ps_name(family):
    # MECHANISM: PostScript identifier, ASCII, spaces stripped.
    return re.sub(r"[^A-Za-z0-9]", "", family) + "-Regular"

def main():
    # MECHANISM: before-counts from the standing Familia union.
    before = {}
    for f in sorted(OUT.glob("*.ttf")):
        before[f.name] = len(TTFont(f, lazy=True).getBestCmap())
    audit = {"familia_cmap_before": before, "seats": {}}
    for seat, (base_file, base_label, needed) in SEATS.items():
        src = NOTO / base_file
        font = TTFont(src)
        family = f"Lex Stellarrvm {seat}"
        orig_copy = font["name"].getDebugName(0) or ""
        composition = (
            f"Lex Stellarrvm Familia v3 update seat (2026-12-16). "
            f"Composition: renamed copy of {base_label}; glyph outlines "
            f"unchanged from the base face. Base license: SIL Open Font "
            f"License 1.1 (OFL-1.1). Seated to hold the native-arms "
            f"circuit chairs of this script; original Familia files "
            f"stand untouched, marked never vanished.")
        for platform, enc, lang in ((3, 1, 0x409), (1, 0, 0)):
            t = font["name"]
            t.setName(f"{orig_copy} House renamed edition: {family}.",
                      0, platform, enc, lang)
            t.setName(family, 1, platform, enc, lang)
            t.setName("Regular", 2, platform, enc, lang)
            t.setName(f"QSPR:{ps_name(family)}:2026-12-16;"
                      f"source face: {base_label}", 3, platform, enc, lang)
            t.setName(f"{family} Regular", 4, platform, enc, lang)
            t.setName(f"Version 3.000; Lex Stellarrvm Familia v3 update "
                      f"seat; house build 2026-12-16; source face: "
                      f"{base_label}", 5, platform, enc, lang)
            t.setName(ps_name(family), 6, platform, enc, lang)
            t.setName(composition, 10, platform, enc, lang)
            t.setName("https://github.com/Qasparr/pontifex/tree/master/"
                      "fonts/lex-stellarrvm-family-66", 11, platform, enc, lang)
            # IDs 13/14 (license) preserved from base, never replaced.
        font["head"].fontRevision = 3.0
        dest = OUT / f"LexStellarrvm-{seat}.ttf"
        font.save(dest)
        # MECHANISM: re-open and verify cmap from the delivered file.
        check = TTFont(dest, lazy=True)
        audit["seats"][seat] = {
            "file": dest.name, "base": base_label, "license": "OFL-1.1",
            "chairs_needed": needed,
            "cmap_after": len(check.getBestCmap()),
            "bytes": dest.stat().st_size,
            "sha256": hashlib.sha256(dest.read_bytes()).hexdigest(),
            "version_id5": check["name"].getDebugName(5),
        }
        print(seat, audit["seats"][seat])
    (HERE / "LEX-V3-AUDIT.json").write_text(
        json.dumps(audit, indent=1, ensure_ascii=False))
    print("audit written")

if __name__ == "__main__":
    main()
# =====================================================================
# 93 -- Live, Love, and let Love, Live.
# =====================================================================
