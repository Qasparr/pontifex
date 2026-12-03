#!/usr/bin/env python3
# =====================================================================
# 93
#
# Epigraph: "Whose is this image and superscription?" — Matthew
# 22:20. A minted seat carries its authority on its face; this
# script strikes the list's tables from the grounding data so the
# instrument and the engine annex can never part.
#
# BUILD_UNIVERSAL_LIST_LIST.PY — generates §IV of
# THE-UNIVERSAL-LIST.md from data/grounding.json (the data of
# record) and runs the glyph audit that closes the colophon.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Sol in 10° 57' Sagittarius (250° 57' ecliptical), Luna in
# 3° 53' Libra (183° 53' ecliptical), dies Mercurii, Moon 10 /
# Day 6 of 28, Anno V:xii e.n. — DE421, amended CLEO mechanism.
# Scientific Illuminism — Method of Science, Aim of Religion
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
#
# MECHANISM: reads grounding.json; for each concept emits the
# determination line and a 12-row table (Tongue | Word | Native |
# State | Note) spliced at the instrument's <!--LIST--> marker;
# then audits every distinct non-ASCII codepoint in the struck
# instrument against the Lex Stellarrvm Familia faces (fontTools)
# and splices the verdict at <!--GLYPHS-->. Idempotent: a marker
# already replaced is detected and the section regenerated in
# place between the §IV heading and the §V heading.
# DOCTRINE: the instrument holds no hand-typed cell. If the data
# moves, the tables move; if a glyph is unheld, the audit prints
# the token count in the open — never a silent substitution.
# =====================================================================

import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE / "data" / "grounding.json"
INST = HERE / "THE-UNIVERSAL-LIST.md"
FONTS = Path.home() / "workspace/pontifex/fonts/lex-stellarrvm-family-66"

STATE_LABEL = {
    "AGREEMENT-ATTESTED": "AGREEMENT-ATTESTED",
    "MINTED": "MINTED — founder_mint",
    "NOT-SEATED": "NOT-SEATED",
    "PARTED-FROM-THE-LAW": "PARTED-FROM-THE-LAW",
}


def render_list(grounding):
    """DOCTRINE: one block per concept — determination first, then
    the twelve cells in the tongue order of record."""
    out = []
    group_titles = {"CHART": "the chart seats", "LAW": "the Laws",
                    "SPINE": "the spine terms"}
    for c in grounding["concepts"]:
        det = c["determination"]
        out.append(f"### {c['concept']} — shared value {c['shared_value']} "
                   f"({group_titles[c['group']]})")
        out.append("")
        out.append(f"Determination, rule ({det['rule']}): {det['reasoning']}")
        out.append("")
        out.append("| Tongue | Word | Native | State | Note |")
        out.append("|---|---|---|---|---|")
        for cell in c["cells"]:
            word = cell["word"] if cell["word"] else "—"
            native = (str(cell["native_price"])
                      if cell["native_price"] is not None else "—")
            note = (cell["note"] or "").replace("|", "/")
            out.append(f"| {cell['tongue']} | {word} | {native} | "
                       f"{STATE_LABEL[cell['state']]} | {note} |")
        out.append("")
    return "\n".join(out)


def glyph_audit(text):
    """MECHANISM: every distinct non-ASCII codepoint in the text is
    checked against the union of the Familia faces' cmaps.
    Returns (held, total, missing list)."""
    from fontTools.ttLib import TTFont
    held_by = set()
    for ttf in sorted(FONTS.glob("*.ttf")) + sorted(FONTS.glob("*.otf")):
        try:
            f = TTFont(ttf, lazy=True)
            held_by |= set(f.getBestCmap().keys())
            f.close()
        except Exception:
            continue
    cps = sorted({ord(ch) for ch in text if ord(ch) > 127})
    missing = [cp for cp in cps if cp not in held_by]
    return len(cps) - len(missing), len(cps), missing


def main():
    grounding = json.loads(DATA.read_text(encoding="utf-8"))
    text = INST.read_text(encoding="utf-8")
    block = render_list(grounding)
    if "<!--LIST-->" in text:
        text = text.replace("<!--LIST-->", block)
    else:
        # Regenerate in place between the §IV and §V headings.
        text = re.sub(r"(## IV\. THE LIST ENTIRE\n).*?(\n## V\.)",
                      lambda m: m.group(1) + "\n" + block + m.group(2),
                      text, flags=re.S)
    held, total, missing = glyph_audit(text)
    if missing:
        verdict = (f"{total} distinct non-ASCII codepoints; {held} held by "
                   f"their routed Familia faces; {len(missing)} TOKEN(S) "
                   f"printed in the open: "
                   + ", ".join(f"U+{cp:04X}" for cp in missing)
                   + " — no substitution, no foreign type.")
    else:
        verdict = (f"{total} distinct non-ASCII codepoints, all {total} held "
                   f"by their routed Familia faces — no tokens, no "
                   f"substitution, no foreign type.")
    if "<!--GLYPHS-->" in text:
        text = text.replace("<!--GLYPHS-->", verdict)
    else:
        text = re.sub(r"\*\*Glyph audit:\*\* .*",
                      "**Glyph audit:** " + verdict, text)
    INST.write_text(text, encoding="utf-8")
    print(f"list struck: {len(grounding['concepts'])} concepts; "
          f"glyphs {held}/{total} held; missing={missing}")


if __name__ == "__main__":
    main()

# 93 — Live, Love, and let Love, Live.
