#!/usr/bin/env python3
# =====================================================================
# 93
#
# Epigraph: "at the mouth of two witnesses... shall the matter be
# established" — Deuteronomy 19:15, the discipline of this house.
#
# BUILD_PDF.PY — the Teacher's Edition PDF strike of THE VOWEL
# CIRCLES, from the data seat in build_vowel_circles.py (imported,
# never copied — a builder that holds no second copy of the numbers
# cannot drift from the study).
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# VIII day of December, Dies Martis, Sol in Sagittarius,
# Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
#
# MECHANISM: fpdf2, Lex Stellarrvm Familia base face throughout
# (font audit in the parent builder: every codepoint held).
# multi_cell calls pass new_x=LMARGIN, new_y=NEXT explicitly — the
# house gotcha of 2026-10-04 (the pen otherwise dies at the right
# margin). Resolving footers on every page.
# DOCTRINE: the PDF is a strike of the study, never a second study.
# =====================================================================

from pathlib import Path

from fpdf import FPDF, XPos, YPos

import build_vowel_circles as vc

HERE = Path(__file__).resolve().parent
OUT_LOCAL = HERE / "THE-VOWEL-CIRCLES-MAGVS.pdf"
OUT = Path.home() / "workspace/your_files/THE-VOWEL-CIRCLES-MAGVS.pdf"
FONTS = Path.home() / "workspace/pontifex/fonts/lex-stellarrvm-family-66"
LOGO = Path.home() / "workspace/templates/doctrine-logo.png"

PURPLE = (43, 16, 84)
GOLD = (150, 112, 20)
INK = (26, 22, 30)
MUTED = (104, 96, 116)

PAGE_W, MARGIN = 210.0, 18.0
TEXT_W = PAGE_W - 2 * MARGIN


class PDF(FPDF):
    def footer(self):
        self.set_y(-14)
        self.set_font("lex", "", 8)
        self.set_text_color(*MUTED)
        self.cell(0, 8, f"— {self.page_no()} — | All Rights Reserved, "
                        "Without Prejudice | Flagpole of Claim and "
                        "Coinage reserved", align="C")


def body(pdf, text, size=10.5):
    pdf.set_font("lex", "", size)
    pdf.set_text_color(*INK)
    pdf.multi_cell(0, 5.6, text, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.ln(1.6)


def heading(pdf, text, size=14):
    pdf.ln(2.5)
    pdf.set_font("lex", "B", size)
    pdf.set_text_color(*PURPLE)
    pdf.multi_cell(0, 7.2, text, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.ln(1.2)


def build():
    pdf = PDF(orientation="P", unit="mm", format="A4")
    pdf.set_auto_page_break(True, margin=18)
    pdf.add_font("lex", "", FONTS / "LexStellarrvm.ttf")
    pdf.add_font("lex", "B", FONTS / "LexStellarrvm.ttf")  # single-weight face of record
    pdf.add_page()

    pdf.image(LOGO, x=(PAGE_W - 34) / 2, w=34)
    pdf.ln(4)
    pdf.set_font("lex", "B", 21); pdf.set_text_color(*PURPLE)
    pdf.multi_cell(0, 10, "THE VOWEL CIRCLES", align="C",
                   new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.set_font("lex", "", 12.5); pdf.set_text_color(*GOLD)
    pdf.multi_cell(0, 7, "The Ladder of Vowel Systems 6–13, Circling the "
                         "Cleopatra 5 — a MAGVS Teacher's Revision",
                   align="C", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.ln(2)
    body(pdf, "A Scientific Illuminist treatment of the vowel ladder — eight "
              "rings of attested tongues seated around the five mother vowels "
              "that never move, with each layer's Forward Blob Ledger of the "
              "texts its work reveals.", 10.5)
    body(pdf, "Authorship attributed exclusively to Johnathan 'Qasparr' "
              "Monroe (Greek, -ARR, All Rights Reserved, Without Prejudice)\n"
              "VIII day of December, Dies Martis, Sol in 16° 53' Sagittarius, "
              "Luna in 16° 17' Sagittarius, Moon 10 / Day 12 of 28, "
              "Anno V:xii e.n. (2026 e.v.) — DE421 house mechanism, for the "
              "commission instant 18:37 EST.", 10)
    body(pdf, "Classification: Enterprise • Educational • Research & "
              "Development\nMethod of Science, Aim of Religion", 10)
    body(pdf, vc.FLAGPOLE, 10)
    body(pdf, "All Rights Reserved without Prejudice.\nUnder the Authority "
              "of the Living Man, standing in his Reservation.", 10)

    heading(pdf, "I. THE COMMISSION AND THE EXTENSION LAW")
    body(pdf, "The founder's order (2026-12-08 18:37 EST): “Build the 6 "
              "vowel, 7, 8, 9, 10, 11, 12, 13 vowels and circle around the "
              "5?” — and his Layer Law of the same hour (18:38 EST): “For "
              "each layer may lead to more blobs.”")
    body(pdf, "The Extension Law, stated before any rung is filled. The "
              "heart of every circle is the Cleopatra 5 — A E I O U, the "
              "mother vowels — and the 5 never move. Each ring N seats a "
              "vowel system of N members around them. Extensions are seated "
              "first from attested inventories: a rung is carried by the "
              "tongue whose attested vowel system holds that count, in that "
              "tongue's own order. A rung with no attested carrier prints "
              "CONSTRUCTED with its extension rule named; a rung whose "
              "carriers part prints PARTED with the parting at its "
              "coordinate. Weights are taken only in banks that honestly "
              "apply — where no letter-value system attests for the ring, "
              "the weight seat prints NOT-SEATED.")

    heading(pdf, "II. THE HEART — THE CLEOPATRA 5")
    body(pdf, "A · E · I · O · U — the mother vowels of the Familia of "
              "record: mother vowels and code verbs of the Lex Stellarrvm "
              "system, the five pure sounds every dialect essay of the "
              "house has weighed against. They are not a rung. They are "
              "what the rungs circle.")
    pdf.image(HERE / "plate-vowel-circles.png", x=MARGIN, w=TEXT_W)
    pdf.ln(2)

    roman = {6: "III", 7: "IV", 8: "V", 9: "VI", 10: "VII", 11: "VIII",
             12: "IX", 13: "X"}
    for r in vc.RUNGS:
        heading(pdf, f"{roman[r['n']]}. Ring {r['n']} — {r['carrier']}  "
                     f"[{r['tier']} · {r['verdict']}]", 12.5)
        body(pdf, "Verdict ground. " + r["verdict_note"])
        body(pdf, "Order and its ground. " + r["order_ground"])
        for i, (g, c, note) in enumerate(r["seats"]):
            body(pdf, f"  {i+1}.  {g}  [{c}] — {note}", 10)
        body(pdf, "Mothers unseated in this ring. " + r["mothers_unseated"])
        body(pdf, "Extensions. " + r["extensions_summary"])
        body(pdf, f"Weight — {r['weight'][0]}. " + r["weight"][1])
        body(pdf, "Census. " + r["census"])

    heading(pdf, "XI. THE LADDER TABLE")
    for r in vc.RUNGS:
        w = r["weight"][0]
        if w == "SEATED":
            w += " — " + ("1,294" if r["n"] == 7 else "1,779")
        body(pdf, f"  {r['n']} · {r['carrier']} · {r['tier']} · "
                  f"{r['verdict']} · weight {w}", 10)

    heading(pdf, "XII. THE FORWARD BLOB LEDGER — the Layer Law seated")
    body(pdf, "Every layer led to more blobs. Each is entered by name, with "
              "the layer that led to it, its tongue, and the seat it would "
              "take. Entries are QUEUED seats — not silent absorptions, and "
              "not auto-executions: they print here as the layers' forward "
              "doors, to be commissioned or left standing at the founder's "
              "word.")
    for n in sorted(vc.LEDGER):
        body(pdf, f"Layer {n}:", 10.5)
        for (b, t, s, st) in vc.LEDGER[n]:
            body(pdf, f"  • {b} ({t}) — {s} — {st}", 10)

    heading(pdf, "XIII. THE FOUR-ELEMENT TEST")
    body(pdf, "Inputs: the founder's two orders of 18:37–18:38 EST; the "
              "Cleopatra 5 of record; the Divine Nine ruling (Greek seven = "
              "1,294 ATTESTED; the Nine = 1,779); the Familia Coverage Deep "
              "Dive's frozen claims (P3, P4, P7, P8, P9; the 66-tongue "
              "distribution A1/A4; per-tongue cells NOT-SEATED at A9); "
              "standard phonological references for rings the house record "
              "does not itself carry (Turkish 8; the RP chart; the "
              "varṇamālā count).")
    body(pdf, "Processes: the Extension Law applied rung by rung — attested "
              "carriers first, the carrier's own order, mother seats marked "
              "against extensions, weights only in honest banks, every "
              "parting printed at its coordinate; the Forward Blob Ledger "
              "kept per layer under the Layer Law.")
    body(pdf, "Outputs: this study; the plate; the machine tables "
              "(vowel_circles.json, vowel-circles.csv); the ledger machine "
              "files (forward-blob-ledger.json/.csv); this Teacher's "
              "Edition PDF.")
    body(pdf, "Tolerances: a count that falls off its rung (Sanskrit's ḹ "
              "making 14) prints as it falls; a count that parts (RP's 12) "
              "prints PARTED; a bank that does not apply prints NOT-SEATED. "
              "Zero silent substitutions.")

    heading(pdf, "TABLE OF AUTHORITIES (condensed)")
    body(pdf, "The founder's orders of 2026-12-08 18:37 and 18:38 EST · The "
              "Divine Nine Vowel Ruling, 2026-11-09 · Lex Stellarrvm Familia "
              "Coverage Deep Dive, 2026-12-08 (claims A1, A4, A9, P2, P3, "
              "P4, P7, P8, P9) · The Divine Nine Abroad I–III · Standard "
              "phonological descriptions of Turkish, French, Received "
              "Pronunciation, and the Sanskrit varṇamālā.")

    heading(pdf, "COLOPHON")
    body(pdf, "Struck 2026-12-08 by the desk from one data seat "
              "(build_vowel_circles.py): the study, the plate, the tables, "
              "the ledger and this PDF are strikes of the same numbers and "
              "cannot part. Font audit: the Lex Stellarrvm Familia base "
              "face holds every codepoint this study spends (Greek, IPA, "
              "IAST) — verified before the strike; no glyph dropped, no "
              "token substituted. The Forward Blob Ledger's QUEUED seats "
              "await the founder's word and execute nothing on their own. "
              "Exclusive authorship as headed; generation by the desk under "
              "his commission. Method of Science. Aim of Religion.")
    body(pdf, vc.FLAGPOLE, 10)
    body(pdf, "93 — Live, Love, and let Love, Live.", 10.5)

    pdf.output(OUT_LOCAL)
    pdf.output(OUT)
    print("PDF struck:", OUT_LOCAL, "and", OUT, "pages:", pdf.page_no())


if __name__ == "__main__":
    build()
