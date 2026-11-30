#!/usr/bin/env python3
# =============================================================================
# 93 — build_family66.py
#
#   "Prove all things; hold fast that which is good."
#   — 1 Thessalonians 5:21
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Built XXX day of November, dies lunae, Sol in 8° 39' Sagittarius
# (248° 39' ecliptical), Luna in 3° 47' Virgo (153° 47' ecliptical),
# Moon 10 / Day 4 of 28, Anno V:xii e.n. (2026 e.v.)
# Method of Science, Aim of Religion.
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
#
# MECHANISM: reads the corrected Family-66 architecture of record,
#   renames openly-licensed base faces under the Lex Stellarrvm
#   tongue-family names (name table only; outlines untouched, except
#   the two CJK variable faces, which are first instantiated at
#   wght=400 so the delivered files are static TrueType), writes the
#   master + twelve tongue TTFs, then verifies every delivered file
#   by cmap inspection against its corrected native 777 spelling.
# DOCTRINE: a branch is a PAIRING, not a font. The 66 branches are
#   therefore minted as manifest JSONs that reference their two
#   tongue TTFs; no hollow branch TTF is struck. A tongue whose base
#   cannot hold its spelling FAILS at its coordinate, in print —
#   no glyph is ever silently substituted.
#
# CONTENT TEST: Inputs — the corrected architecture JSON; the base
#   faces named in BASES. Processes — rename, instantiate, verify,
#   manifest. Outputs — 13 TTFs, 66 branch manifests, BUILD-DATA.json.
#   Tolerances — zero: the glyph gate is pass/fail per codepoint.
#
# 93 — Live, Love, and let Love, Live.
# =============================================================================

import hashlib
import json
import re
import site
import sys
import urllib.request
from pathlib import Path

sys.path.insert(0, site.getusersitepackages())

from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

HOME = Path.home()
ARCH = HOME / "workspace/your_files/lex-stellarrvm-family-66-CORRECTED.json"
HELD_DIR = HOME / "workspace/pontifex/fonts/lex-stellarrvm"
OUT = HOME / "workspace/pontifex/fonts/lex-stellarrvm-family-66"
BRANCH_DIR = OUT / "branches"
CACHE = Path("/tmp/lex66-cache")  # ephemeral download cache; URLs are the authority

NOTO = Path("/usr/share/fonts/truetype/noto")
DEJAVU = Path("/usr/share/fonts/truetype/dejavu")

OFL = "SIL Open Font License 1.1 (OFL-1.1)"
DEJAVU_LIC = "DejaVu Fonts License (Bitstream Vera terms; DejaVu changes in the public domain)"

# MECHANISM: each seat names its base face, the base's own name (the
# credit that must survive the rename), its license, and its kind.
# 'variable' seats are downloaded variable TTFs, instanced to Regular.
BASES = {
    "Master": dict(
        source=DEJAVU / "DejaVuSerif.ttf", base="DejaVu Serif",
        license=DEJAVU_LIC, kind="static", file="LexStellarrvm.ttf",
        spelling="DCCLXXVII"),
    "Greek": dict(
        source=DEJAVU / "DejaVuSerif.ttf", base="DejaVu Serif",
        license=DEJAVU_LIC, kind="static", file="LexStellarrvm-Greek.ttf",
        spelling="ψοζ"),
    "Hebrew": dict(
        source=NOTO / "NotoSerifHebrew-Regular.ttf", base="Noto Serif Hebrew",
        license=OFL, kind="static", file="LexStellarrvm-Hebrew.ttf",
        spelling="תשעז"),
    "Arabic": dict(
        source=NOTO / "NotoNaskhArabic-Regular.ttf", base="Noto Naskh Arabic",
        license=OFL, kind="static", file="LexStellarrvm-Arabic.ttf",
        spelling="ذعز"),
    "Latin": dict(
        source=DEJAVU / "DejaVuSerif.ttf", base="DejaVu Serif",
        license=DEJAVU_LIC, kind="static", file="LexStellarrvm-Latin.ttf",
        spelling="DCCLXXVII"),
    "Japanese": dict(
        source=CACHE / "NotoSansJP-VF.ttf", base="Noto Sans JP (variable)",
        license=OFL, kind="variable", file="LexStellarrvm-Japanese.ttf",
        spelling="七百七十七",
        url="https://github.com/google/fonts/raw/main/ofl/notosansjp/"
            "NotoSansJP%5Bwght%5D.ttf"),
    "Ge'ez": dict(
        source=NOTO / "NotoSansEthiopic-Regular.ttf", base="Noto Sans Ethiopic",
        license=OFL, kind="static", file="LexStellarrvm-Geez.ttf",
        spelling="፯፻፸፯"),
    "Armenian": dict(
        source=NOTO / "NotoSerifArmenian-Regular.ttf",
        base="Noto Serif Armenian", license=OFL, kind="static",
        file="LexStellarrvm-Armenian.ttf", spelling="ՉՀԷ"),
    "Coptic": dict(
        source=NOTO / "NotoSansCoptic-Regular.ttf", base="Noto Sans Coptic",
        license=OFL, kind="static", file="LexStellarrvm-Coptic.ttf",
        spelling="ⲯⲟⲍ"),
    "Georgian": dict(
        source=NOTO / "NotoSansGeorgian-Regular.ttf",
        base="Noto Sans Georgian", license=OFL, kind="static",
        file="LexStellarrvm-Georgian.ttf", spelling="ღოზ"),
    "Cyrillic": dict(
        source=DEJAVU / "DejaVuSerif.ttf", base="DejaVu Serif",
        license=DEJAVU_LIC, kind="static", file="LexStellarrvm-Cyrillic.ttf",
        spelling="ѰОЗ"),
    "Glagolitic": dict(
        source=NOTO / "NotoSansGlagolitic-Regular.ttf",
        base="Noto Sans Glagolitic", license=OFL, kind="static",
        file="LexStellarrvm-Glagolitic.ttf", spelling="ⰙⰐⰆ"),
    "Korean": dict(
        source=CACHE / "NotoSansKR-VF.ttf", base="Noto Sans KR (variable)",
        license=OFL, kind="variable", file="LexStellarrvm-Korean.ttf",
        spelling="칠백칠십칠",
        url="https://github.com/google/fonts/raw/main/ofl/notosanskr/"
            "NotoSansKR%5Bwght%5D.ttf"),
}

KANA_777 = "ななひゃくななじゅうなな"  # the architecture's kana reading of the Japanese fill


def sha256(path):
    """MECHANISM: stream the file through SHA-256. DOCTRINE: every
    delivered font carries its hash in BUILD-DATA.json, so a later
    hand can prove the file it holds is the file this build struck."""
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def fetch(url, dest):
    """MECHANISM: download a variable base face into the cache.
    DOCTRINE: the URL is printed in BUILD-DATA.json; the cache is a
    convenience, never the authority."""
    if dest.exists() and dest.stat().st_size > 1_000_000:
        return dest
    dest.parent.mkdir(parents=True, exist_ok=True)
    req = urllib.request.Request(url, headers={"User-Agent": "pontifex-family66"})
    with urllib.request.urlopen(req) as resp, open(dest, "wb") as fh:
        fh.write(resp.read())
    return dest


def ps_name(family):
    """MECHANISM: PostScript name — family with spaces stripped,
    suffixed -Regular, ASCII only. DOCTRINE: the PS name is an
    identifier, so house orthography tolerates no ornament in it."""
    return re.sub(r"[^A-Za-z0-9]", "", family) + "-Regular"


def rename(font, family, base_label, license_label, sample):
    """MECHANISM: rewrite the name table on both platform seats.
    The base face's copyright (ID 0) and license (IDs 13/14) are
    PRESERVED and appended to, never replaced — the credit and the
    license travel with the outlines, as both licenses require.
    DOCTRINE: the composition is printed in ID 10 (description) in
    plain words: what this file is, what it was, what was done."""
    table = font["name"]
    orig_copy = table.getDebugName(0) or ""
    composition = (
        f"Lex Stellarrvm Family-66 house edition. Composition: renamed "
        f"copy of {base_label}; glyph outlines unchanged from the base "
        f"face (variable bases instantiated at wght=400). Base license: "
        f"{license_label}. House architecture: Lex Stellarrvm Family-66, "
        f"of record 2026-11-30.")
    for platform, enc, lang in ((3, 1, 0x409), (1, 0, 0)):
        # MECHANISM: the legacy Mac seat encodes MacRoman; a Hebrew
        # or CJK sample string cannot ride it. The Windows seat
        # carries the true sample; the Mac seat carries an ASCII
        # token of the same seat rather than failing the save.
        seat_sample = sample
        if platform == 1:
            try:
                sample.encode("mac_roman")
            except UnicodeEncodeError:
                seat_sample = "Lex Stellarrvm 777"
        table.setName(f"{orig_copy} House renamed edition: {family}.",
                      0, platform, enc, lang)
        table.setName(family, 1, platform, enc, lang)
        table.setName("Regular", 2, platform, enc, lang)
        table.setName(f"QSPR:{ps_name(family)}:2026-11-30;"
                      f"source face: {base_label}", 3, platform, enc, lang)
        table.setName(f"{family} Regular", 4, platform, enc, lang)
        table.setName(f"Version 1.000; Lex Stellarrvm Family-66 house "
                      f"build; source face: {base_label}",
                      5, platform, enc, lang)
        table.setName(ps_name(family), 6, platform, enc, lang)
        table.setName(composition, 10, platform, enc, lang)
        table.setName("https://github.com/Qasparr/pontifex/tree/master/"
                      "fonts/lex-stellarrvm-family-66",
                      11, platform, enc, lang)
        table.setName(family, 16, platform, enc, lang)
        table.setName("Regular", 17, platform, enc, lang)
        table.setName(seat_sample, 19, platform, enc, lang)
    # MECHANISM: weight/style bits must agree with the Regular name,
    # or Windows will seat the face as Thin/Bold against its papers.
    if "OS/2" in font:
        os2 = font["OS/2"]
        os2.usWeightClass = 400
        os2.fsSelection = (os2.fsSelection & ~0b0100001) | 0b1000000
        try:
            os2.achVendID = "QSPR"
        except Exception:
            pass
    if "head" in font:
        font["head"].macStyle = 0


def build_font(seat, family):
    """MECHANISM: load (or fetch + instantiate) the base, rename,
    save. Returns the output path. DOCTRINE: nothing is verified
    here — verification is a separate pass over the saved bytes, so
    the gate judges the file as delivered, not the font in memory."""
    spec = BASES[seat]
    src = spec["source"]
    if spec["kind"] == "variable":
        src = fetch(spec["url"], src)
    font = TTFont(str(src))
    if spec["kind"] == "variable":
        instantiateVariableFont(font, {"wght": 400}, inplace=True)
    rename(font, family, spec["base"], spec["license"], spec["spelling"])
    target = OUT / spec["file"]
    font.save(str(target))
    return target


def verify(path, spellings):
    """MECHANISM: reopen the saved file; demand TrueType-flavour
    sfnt and every codepoint of every required spelling in the best
    cmap. DOCTRINE: the gate reads the delivered file, and a miss is
    reported with its codepoint named — never smoothed over."""
    font = TTFont(str(path), lazy=True)
    cmap = font.getBestCmap()
    missing = {}
    for label, text in spellings.items():
        miss = [f"U+{ord(c):04X} ({c})" for c in text if ord(c) not in cmap]
        if miss:
            missing[label] = miss
    return {
        "file": path.name,
        "sfnt_version": font.sfntVersion,
        "is_truetype_flavour": font.sfntVersion == "\x00\x01\x00\x00",
        "glyph_count_cmap": len(cmap),
        "family_name_id1": font["name"].getDebugName(1),
        "full_name_id4": font["name"].getDebugName(4),
        "postscript_name_id6": font["name"].getDebugName(6),
        "description_id10": font["name"].getDebugName(10),
        "missing": missing,
        "verdict": "PASS" if not missing and font.sfntVersion == "\x00\x01\x00\x00"
                   else "FAIL",
        "bytes": path.stat().st_size,
        "sha256": sha256(path),
    }


def inventory_held(spellings_by_tongue):
    """MECHANISM: read every held member of the 17-face family and
    record which corrected 777 spellings its cmap already holds.
    DOCTRINE: the report prints what the house already had before
    this build struck anything — credit where the shelf was full."""
    rows = []
    for p in sorted(HELD_DIR.glob("*.ttf")):
        font = TTFont(str(p), lazy=True)
        cmap = font.getBestCmap()
        holds = [tongue for tongue, text in spellings_by_tongue.items()
                 if all(ord(c) in cmap for c in text)]
        rows.append({
            "file": p.name, "bytes": p.stat().st_size,
            "sfnt_version": font.sfntVersion,
            "family_name_id1": font["name"].getDebugName(1),
            "full_name_id4": font["name"].getDebugName(4),
            "glyph_count_cmap": len(cmap),
            "holds_777_spellings_of": holds,
        })
    return rows


def main():
    arch = json.loads(ARCH.read_text(encoding="utf-8"))
    tongues = {t["tongue"]: t for t in arch["tongues_12"]}
    OUT.mkdir(parents=True, exist_ok=True)
    BRANCH_DIR.mkdir(parents=True, exist_ok=True)

    held = inventory_held({k: v["777_fill"] for k, v in tongues.items()})

    results = {}
    # MECHANISM: the master first, then the twelve tongue seats in
    # the architecture's own plate order.
    master_path = build_font("Master", arch["family_master"])
    results["Master"] = verify(master_path, {"Latin 777": "DCCLXXVII"})
    file_by_tongue = {}
    for tongue, entry in tongues.items():
        path = build_font(tongue, entry["family"])
        file_by_tongue[tongue] = path
        checks = {f"{tongue} 777": entry["777_fill"]}
        if tongue == "Japanese":
            checks["Japanese 777 (kana reading)"] = KANA_777
        results[tongue] = verify(path, checks)

    # MECHANISM: branch manifests. Each names its two tongue
    # families, their delivered TTFs (repo-relative), and the two
    # corrected spellings taken from the tongue seats of the
    # architecture — the corrected seat governs, so a stale
    # breakdown string in a branch record cannot re-enter here.
    tongue_file_rel = {
        t: f"fonts/lex-stellarrvm-family-66/{BASES[t]['file']}"
        for t in tongues}
    manifests = []
    for b in arch["branches_66"]:
        manifest = {
            "schema": "lex-stellarrvm.branch-manifest/1.0",
            "branch_id": b["branch_id"],
            "family": b["family"],
            "tongue_a": b["tongue_a"],
            "tongue_b": b["tongue_b"],
            "tongue_family_a": tongues[b["tongue_a"]]["family"],
            "tongue_family_b": tongues[b["tongue_b"]]["family"],
            "tongue_font_file_a": tongue_file_rel[b["tongue_a"]],
            "tongue_font_file_b": tongue_file_rel[b["tongue_b"]],
            "777_spelling_a": tongues[b["tongue_a"]]["777_fill"],
            "777_spelling_b": tongues[b["tongue_b"]]["777_fill"],
            "required_outputs": b["required_outputs"],
            "status": b.get("status"),
            "glyph_duplication": False,
            "pairing_rule": b.get("pairing_rule"),
            "manifest_rule": (
                "A branch family is a pairing of two tongue families. "
                "It references the two delivered tongue TTFs and mints "
                "no glyphs of its own; no branch TTF exists."),
        }
        dest = BRANCH_DIR / f"{b['branch_id']}.json"
        dest.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n",
                        encoding="utf-8")
        manifests.append({"branch_id": b["branch_id"], "file": dest.name,
                          "bytes": dest.stat().st_size,
                          "sha256": sha256(dest)})

    data = {
        "build": "Lex Stellarrvm Family-66",
        "architecture_of_record": str(ARCH),
        "architecture_sha256": sha256(ARCH),
        "held_family_inventory": held,
        "bases": {seat: {"base_face": s["base"], "license": s["license"],
                         "kind": s["kind"],
                         "source": str(s["source"]),
                         "source_url": s.get("url")}
                  for seat, s in BASES.items()},
        "fonts": results,
        "branch_manifests": manifests,
        "branch_manifest_count": len(manifests),
        "glyph_gate": {
            seat: results[seat]["verdict"]
            for seat in ["Master"] + list(tongues)},
    }
    (OUT / "BUILD-DATA.json").write_text(
        json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(data["glyph_gate"], ensure_ascii=False, indent=2))
    print("branch manifests:", len(manifests))
    fails = [s for s, v in data["glyph_gate"].items() if v != "PASS"]
    if fails:
        print("GLYPH GATE FAILURES:", fails)
        for s in fails:
            print(s, results[s]["missing"], results[s]["sfnt_version"])
        sys.exit(1)
    print("ALL SEATS PASS")


if __name__ == "__main__":
    main()
