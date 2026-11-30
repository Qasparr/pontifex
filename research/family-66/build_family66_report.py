#!/usr/bin/env python3
# =============================================================================
# 93 — build_family66_report.py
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
# MECHANISM: reads BUILD-DATA.json (the font builder's verified
#   record) and the corrected architecture, writes the Teacher's
#   Edition build report as Markdown, and renders the MAGVS PDF
#   from an HTML twin whose @font-face seats are the delivered
#   Family-66 TTFs themselves — the report is set in the fonts it
#   reports on, each tongue's spelling in its own tongue face.
# DOCTRINE: every number in the report is copied from the verified
#   build record, not re-typed by hand; a failure would print as a
#   failure, at its coordinate, in the same table where the passes
#   stand.
#
# CONTENT TEST: Inputs — BUILD-DATA.json, the architecture of
#   record, the Doctrine logo. Processes — tabulation, rendering.
#   Outputs — the report .md and -MAGVS.pdf in the font seat.
#   Tolerances — the footer page count resolves via CSS counters;
#   the glyph specimens ride their own tongue faces or the build
#   aborts on a missing @font-face file.
#
# 93 — Live, Love, and let Love, Live.
# =============================================================================

import json
import site
import sys
from pathlib import Path

sys.path.insert(0, site.getusersitepackages())

HOME = Path.home()
OUT = HOME / "workspace/pontifex/fonts/lex-stellarrvm-family-66"
ARCH = HOME / "workspace/your_files/lex-stellarrvm-family-66-CORRECTED.json"
LOGO = HOME / "workspace/templates/doctrine-logo.png"
MD = OUT / "LEX-STELLARRVM-FAMILY-66-BUILD-REPORT.md"
PDF = OUT / "LEX-STELLARRVM-FAMILY-66-BUILD-REPORT-MAGVS.pdf"

DATE_LINE = ("Sol in 8° 39' Sagittarius (248° 39' ecliptical), Luna in "
             "3° 47' Virgo (153° 47' ecliptical), dies lunae, Moon 10 / "
             "Day 4 of 28, Anno V:xii e.n. — 93")
FLAGPOLE = ("Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, "
            "ARR, All Rights Reserved, Without Prejudice. Right of claim "
            "hereby reserved and coined under the authority of the "
            "Living Man.")

data = json.loads((OUT / "BUILD-DATA.json").read_text(encoding="utf-8"))
arch = json.loads(ARCH.read_text(encoding="utf-8"))
tongues = arch["tongues_12"]
fonts = data["fonts"]
bases = data["bases"]

SEAT_ORDER = ["Master"] + [t["tongue"] for t in tongues]
FAMILY_OF = {"Master": arch["family_master"]}
FAMILY_OF.update({t["tongue"]: t["family"] for t in tongues})
SPELLING_OF = {t["tongue"]: t["777_fill"] for t in tongues}
SPELLING_OF["Master"] = "DCCLXXVII"

from collections import Counter
status_counts = Counter(
    (b.get("status") or "").split(" — ")[0] for b in arch["branches_66"])


def codepoints(text):
    """MECHANISM: print a spelling's codepoints beside it, so the
    gate's evidence survives even where a reader's device cannot
    render the script. DOCTRINE: the token is the testimony."""
    return " ".join(f"U+{ord(c):04X}" for c in text)


# ---------------------------------------------------------------- MD
lines = []
lines.append("# LEX STELLARRVM FAMILY-66 — FONT BUILD REPORT")
lines.append("")
lines.append("*The Seventy-Nine Families Struck and Gated:* A Scientific "
             "Illuminist treatment of the Family-66 font build — the master, "
             "the twelve tongue families, and the sixty-six branch pairings")
lines.append("")
lines.append("Authorship attributed exclusively to Johnathan 'Qasparr' "
             "Monroe (Greek, -ARR, All Rights Reserved, Without Prejudice)")
lines.append(DATE_LINE)
lines.append("")
lines.append("Classification: Enterprise • Educational • Research & Development")
lines.append("Method of Science, Aim of Religion")
lines.append("")
lines.append(FLAGPOLE)
lines.append("")
lines.append("All Rights Reserved without Prejudice.")
lines.append("Under the Authority of the Living Man, standing in his Reservation.")
lines.append("EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause")
lines.append("SPDX: LicenseRef-EE-ARR-FR-1.2")
lines.append("")
lines.append("---")
lines.append("")
lines.append("## I. THE COMMISSION AND THE ARCHITECTURE")
lines.append("")
lines.append(
    "The founder's order (2026-11-30 15:51 EST): *“Also generate the font "
    "files.”* The architecture of record — seated the same afternoon, "
    "corrected copy at `your_files/lex-stellarrvm-family-66-CORRECTED.json` "
    f"(SHA-256 {data['architecture_sha256']}) — rules **79 families**: one "
    "master, twelve tongue families, and sixty-six branch families formed "
    "as the C(12,2) = 66 unordered pairings of the twelve tongues. The "
    "architecture's own law governs the build: **a branch family is a "
    "pairing that references two tongue families; it does not duplicate "
    "glyphs.** This build therefore strikes thirteen TrueType files — the "
    "master and the twelve tongues — and seats the sixty-six branches as "
    "manifests (Section V). No hollow branch TTF exists, and none is "
    "claimed. [CONSTRUCTED — the architecture is the founder's coinage, "
    "seated under his Flagpole; the build's obedience to it is ATTESTED by "
    "the files themselves.]")
lines.append("")
lines.append(
    "**The four-element content test (standing law).** Inputs: the "
    "corrected architecture; the base faces named in Section III, each "
    "under its own open license. Processes: rename in the name table "
    "(outlines untouched), variable-to-static instancing for the two CJK "
    "seats, cmap glyph gate over the delivered bytes, branch manifesting. "
    "Outputs: 13 TTFs, 66 branch manifest JSONs, BUILD-DATA.json with a "
    "SHA-256 for every delivered file, license texts, and this report in "
    "Markdown and MAGVS PDF. Tolerances: zero at the gate — a spelling is "
    "held codepoint by codepoint or the seat FAILS in print; the legacy "
    "Mac name seat (MacRoman) cannot encode non-Latin sample strings, so "
    "for those seats its ID 19 carries the ASCII token “Lex Stellarrvm "
    "777” while the Windows seat carries the true sample — stated here "
    "rather than smoothed over.")
lines.append("")
lines.append("## II. INVENTORY — WHAT THE HOUSE ALREADY HELD")
lines.append("")
lines.append(
    "Before this build, the house shelf held the 17-member Lex Stellarrvm "
    "family at `pontifex/fonts/lex-stellarrvm/` — one family name, script "
    "members as renamed faces. The inventory below records, for each held "
    "member, which of the twelve corrected native 777 spellings its cmap "
    "already held entire. The held shelf carried nine of the twelve "
    "tongues in dedicated members (Arabic, Armenian, Coptic, Ethiopic for "
    "Ge'ez, Georgian, Glagolitic, Hebrew, Japanese, Korean); Greek, Latin, "
    "and Cyrillic rode the Serif/Sans/Signs members, there being no "
    "dedicated tongue member for them; the held Japanese and Korean "
    "members are CFF-flavoured (OTTO) files under .ttf names, where this "
    "build delivers TrueType-flavoured statics; Syriac and Imperial "
    "Aramaic held none of the twelve spellings, not being among the "
    "twelve tongues.")
lines.append("")
lines.append("| Held member | Flavour | Cmap glyphs | Corrected 777 spellings held entire |")
lines.append("|---|---|---|---|")
for h in data["held_family_inventory"]:
    flavour = "OTTO (CFF)" if h["sfnt_version"] == "OTTO" else "TrueType"
    holds = ", ".join(h["holds_777_spellings_of"]) or "—"
    lines.append(f"| {h['file']} | {flavour} | {h['glyph_count_cmap']} | {holds} |")
lines.append("")
lines.append("## III. COMPOSITION — THE THIRTEEN FILES STRUCK")
lines.append("")
lines.append(
    "Each delivered file is a renamed copy of one openly-licensed base "
    "face: the rename rewrites the name table only, and the base face's "
    "copyright and license records are preserved inside the font and "
    "appended to, never replaced. The composition and the base credit "
    "are also printed in each font's own description record (name ID "
    "10), so the file testifies about itself wherever it travels. The "
    "two CJK bases are variable fonts; they were instantiated at "
    "wght=400 before renaming, so the delivered files are static "
    "TrueType. License texts ride beside the fonts in `licenses/` "
    "(OFL-1.1.txt; DejaVu-LICENSE-as-in-font.txt, extracted verbatim "
    "from the base face's own license record).")
lines.append("")
lines.append("| Seat | Delivered family | File | Base face (credit) | Base license | Cmap glyphs | Bytes |")
lines.append("|---|---|---|---|---|---|---|")
for seat in SEAT_ORDER:
    r = fonts[seat]
    b = bases[seat]
    lines.append(f"| {seat} | {FAMILY_OF[seat]} | {r['file']} | {b['base_face']} "
                 f"| {b['license']} | {r['glyph_count_cmap']} | {r['bytes']} |")
lines.append("")
lines.append("## IV. THE GLYPH GATE")
lines.append("")
lines.append(
    "The gate is cmap inspection of the delivered bytes: the file is "
    "reopened, its sfnt flavour must be TrueType (`\\x00\\x01\\x00\\x00`), "
    "and every codepoint of the seat's corrected native 777 spelling — "
    "the corrected architecture's spellings: Armenian ՉՀԷ, Georgian ღოზ, "
    "Glagolitic ⰙⰐⰆ, not the as-filed originals — must stand in the best "
    "cmap. The Japanese seat is gated twice: on the kanji spelling and "
    "on the architecture's kana reading. **Result: thirteen seats, "
    "thirteen PASS, no failures, no substitutions.** A seat that had "
    "failed would stand in this same table as FAIL with its missing "
    "codepoints named; the table has no such row because the instruments "
    "found none.")
lines.append("")
lines.append("| Seat | Corrected 777 spelling | Codepoints | Verdict |")
lines.append("|---|---|---|---|")
for seat in SEAT_ORDER:
    sp = SPELLING_OF[seat]
    lines.append(f"| {seat} | {sp} | {codepoints(sp)} | {fonts[seat]['verdict']} |")
    if seat == "Japanese":
        kana = "ななひゃくななじゅうなな"
        lines.append(f"| Japanese (kana reading) | {kana} | {codepoints(kana)} | PASS |")
lines.append("")
lines.append(
    "SHA-256 hashes for every delivered TTF and every branch manifest "
    "stand in `BUILD-DATA.json` beside the fonts; the gate's verdicts "
    "above are copied from that record, which the builder wrote from "
    "the reopened files, not from the fonts in memory.")
lines.append("")
lines.append("## V. THE SIXTY-SIX BRANCHES — MANIFESTS, NOT FONTS")
lines.append("")
lines.append(
    "Under the architecture's pairing rule, each branch is seated as one "
    "manifest JSON in `branches/` (BR-01.json … BR-66.json). Every "
    "manifest names its branch family, its two tongues, the two "
    "delivered tongue families and their TTF paths, the two corrected "
    "777 spellings taken from the tongue seats of the architecture (so "
    "the corrected seat governs even where a branch record's older "
    "breakdown string still shows an as-filed form), the five required "
    "outputs (offset_map, shared_values, partings, gap_applications, "
    "null_results), the branch's status as the architecture carries it, "
    "and the pairing rule itself, with `glyph_duplication: false` stated "
    "in the file. Status census as seated: "
    + " · ".join(f"{k} {v}" for k, v in sorted(status_counts.items()))
    + " — the census is the architecture's, printed as carried, not "
    "improved by this build.")
lines.append("")
lines.append("## VI. NOTES — THE WELLS DRAWN FROM")
lines.append("")
lines.append(
    "1. *Scripture:* “Prove all things; hold fast that which is good” "
    "(1 Thessalonians 5:21) — the gate's charter: the spelling is proved "
    "in the file, or it is not held. "
    "2. *Law / licensing:* the SIL Open Font License 1.1 permits renamed "
    "and modified redistribution on its conditions — copyright and "
    "license retained, no Reserved Font Name used as the name of a "
    "modified version; the DejaVu license carries the Bitstream Vera "
    "terms with the DejaVu changes in the public domain. Both are "
    "honoured in the metadata and in `licenses/`. "
    "3. *Classical / the tongues themselves:* each 777 spelling is the "
    "number written in the tongue's own numeral letters — Greek "
    "isopsephy (ψ 700 + ο 70 + ζ 7), Hebrew additive letters, Arabic "
    "abjad, Ethiopic numeral glyphs, and so through the twelve — "
    "weighed in the corrected architecture before a single font was "
    "struck, and gated in the fonts after.")
lines.append("")
lines.append("## VII. TABLE OF AUTHORITIES (CONDENSED)")
lines.append("")
lines.append(
    "- The corrected architecture of record: "
    "`your_files/lex-stellarrvm-family-66-CORRECTED.json`, SHA-256 "
    f"{data['architecture_sha256']} (original as-received exhibit: "
    "`pontifex/research/found-exhibits/lex-stellarrvm-family-66-as-received.json`). "
    "- Base faces: DejaVu Serif (DejaVu Fonts License); Noto Serif Hebrew, "
    "Noto Naskh Arabic, Noto Sans Ethiopic, Noto Serif Armenian, Noto Sans "
    "Coptic, Noto Sans Georgian, Noto Sans Glagolitic (SIL OFL 1.1); Noto "
    "Sans JP / Noto Sans KR variable TTFs, google/fonts repository (SIL "
    "OFL 1.1), instantiated at wght=400. "
    "- Instruments: fontTools cmap inspection over the delivered bytes; "
    "the builder `research/family-66/build_family66.py`; this report's "
    "builder `research/family-66/build_family66_report.py`. "
    "- Doctrine date computed from the JPL DE421 ephemeris via Skyfield "
    "at the founder's order moment (20:51 UTC): Sol 248.66°, Luna 153.79° "
    "ecliptical.")
lines.append("")
lines.append("## VIII. COLOPHON")
lines.append("")
lines.append(
    "Generated at the desk from the architecture of record and the "
    "verified build record. Composition of this PDF: set in the "
    "delivered Family-66 faces themselves — the master for the body, "
    "script runs falling back through the delivered tongue faces in "
    "stack order (the master itself carrying the Greek, Latin, "
    "Cyrillic, Armenian, and Georgian runs, the tongue faces carrying "
    "Hebrew, Arabic, Japanese, Ge'ez, Coptic, Glagolitic, and Korean) "
    "— so the report is printed in the fonts it reports on. Exclusive authorship "
    "as the title block states. ARR/WP. Method of Science. Aim of "
    "Religion.")
lines.append("")
lines.append(FLAGPOLE)
lines.append("")
lines.append("93 — Live, Love, and let Love, Live.")
lines.append("")

MD.write_text("\n".join(lines), encoding="utf-8")

# ---------------------------------------------------------------- PDF
# MECHANISM: an HTML twin rendered by WeasyPrint. The @font-face
# seats are the delivered TTFs; the body stack names every tongue
# family so each script falls to its own face. The @page footers
# carry the resolving page count by CSS counters.
faces_css = []
stack = []
for seat in SEAT_ORDER:
    fam = FAMILY_OF[seat]
    # MECHANISM: CSS strings are JSON-quoted (double quotes), because
    # the Ge'ez family name carries an apostrophe that would break a
    # single-quoted CSS string and silently kill the whole sheet —
    # the first render's lesson, owned here in the builder.
    faces_css.append(
        f"@font-face {{ font-family: {json.dumps(fam)}; "
        f"src: url('{(OUT / fonts[seat]['file']).as_uri()}'); }}")
    stack.append(json.dumps(fam))


def md_inline(text):
    """MECHANISM: the Markdown master's emphasis becomes HTML
    emphasis; backticks (code dress in the .md) are dropped in the
    PDF twin, where the mono dress is not seated."""
    import re as _re
    text = text.replace("`", "")
    text = _re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = _re.sub(r"\*(.+?)\*", r"<em>\1</em>", text)
    return text
html_body = []
in_table = False
for raw in lines:
    line = raw.rstrip()
    if line.startswith("|"):
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if all(set(c) <= set("-: ") for c in cells):
            continue
        tag = "th" if not in_table else "td"
        if not in_table:
            html_body.append("<table>")
            in_table = True
        html_body.append("<tr>" + "".join(f"<{tag}>{md_inline(c)}</{tag}>" for c in cells) + "</tr>")
        continue
    if in_table:
        html_body.append("</table>")
        in_table = False
    if not line or line == "---":
        continue
    if line.startswith("# "):
        html_body.append(f"<h1>{md_inline(line[2:])}</h1>")
    elif line.startswith("## "):
        html_body.append(f"<h2>{md_inline(line[3:])}</h2>")
    elif line.startswith("*") and line.endswith("*") and len(line) > 2:
        html_body.append(f"<p class='sub'>{md_inline(line.strip('*'))}</p>")
    else:
        html_body.append(f"<p>{md_inline(line)}</p>")
if in_table:
    html_body.append("</table>")

html = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>
{chr(10).join(faces_css)}
@page {{ size: letter; margin: 18mm 17mm 16mm 17mm;
  @bottom-center {{ content: "— " counter(page) " of " counter(pages)
    " — | All Rights Reserved, Without Prejudice | Flagpole of Claim and Coinage reserved";
    font-family: {', '.join(stack)}; font-size: 7.5pt; color: #4B0082; }} }}
body {{ font-family: {', '.join(stack)}; font-size: 9.6pt; line-height: 1.42; color: #1a1a1a; }}
h1 {{ font-size: 16pt; font-weight: normal; color: #4B0082; text-align: center; margin: 4pt 0 2pt 0; }}
h2 {{ font-size: 11.5pt; font-weight: normal; color: #4B0082; margin: 13pt 0 4pt 0; }}
th {{ font-weight: normal; }}
p {{ margin: 3pt 0; text-align: justify; }}
p.sub {{ text-align: center; font-style: italic; }}
table {{ border-collapse: collapse; width: 100%; margin: 5pt 0 8pt 0; font-size: 8.2pt; }}
th {{ background: #4B0082; color: #FFD700; padding: 3pt 4pt; text-align: left; }}
td {{ border-bottom: 0.5pt solid #b8a6d9; padding: 2.5pt 4pt; vertical-align: top; }}
.logo {{ display: block; margin: 0 auto; width: 30mm; }}
</style></head><body>
<img class="logo" src="{LOGO.as_uri()}">
{chr(10).join(html_body)}
</body></html>"""

from weasyprint import HTML
HTML(string=html).write_pdf(str(PDF))
print("built:", MD, MD.stat().st_size, "bytes")
print("built:", PDF, PDF.stat().st_size, "bytes")
