#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93

MAGVS TEACHER'S REVISION — PDF builder (Plate XIII, Twelve Tongues)
XXIV day of December, Dies Iovis, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)

Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion

All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
SPDX: LicenseRef-EE-ARR-FR-1.2

MECHANISM: Typesets the MAGVS text pages with PIL in Lex Serif (the
host view carries no fpdf2/reportlab), then binds the twelve plates
and the contact sheet as full pages. Every page carries the resolving
footer "— N of M — | All Rights Reserved, Without Prejudice |
Flagpole of Claim and Coinage reserved". The MD is the text of record;
this PDF is its Teacher's Edition binding.
DOCTRINE: plates ride whole and unaltered inside the MAGVS; the repair
mark printed on each plate is part of the plate, not the binding.
"""
import os
import textwrap

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONT_DIR = os.path.expanduser(
    "~/workspace/pontifex/research/unbuilt-parts-2026-12-21/"
    "slice-d-lex-v4/package/fonts")
LOGO = os.path.expanduser("~/workspace/templates/doctrine-logo.png")
PW, PH = 1240, 1754  # A4 at 150dpi
BG, INK, GOLD = (250, 247, 240), (26, 22, 18), (140, 110, 50)


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size,
                              layout_engine=ImageFont.Layout.RAQM)


SERIF, BOLD = "LexStellarrvm-Serif.ttf", "LexStellarrvm-SerifBold.ttf"

PAGES_TEXT = [
    ("PLATE XIII IN ALL TWELVE TONGUES",
     "A Scientific Illuminist treatment of the QVANTVM Prime Root / "
     "Seal of the Duel rendered in the Twelve Tongues of the Lex "
     "Stellarrvm Familia",
     ["Authorship attributed exclusively to Johnathan 'Qasparr' Monroe "
      "(Greek, -ARR, All Rights Reserved, Without Prejudice)",
      "XXIV day of December, Dies Iovis, Sol in Capricorn, "
      "Anno V:xii e.n. (2026 e.v.)",
      "Classification: Enterprise - Educational - Research & Development",
      "Method of Science, Aim of Religion",
      "Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, "
      "All Rights Reserved, Without Prejudice. Right of claim hereby "
      "reserved and coined under the authority of the Living Man.",
      "All Rights Reserved without Prejudice. Under the Authority of "
      "the Living Man, standing in his Reservation. EE-ARR-FR 1.2.",
      "",
      "I. THE COMMISSION AND THE SOURCE",
      "Founder Johnathan Monroe's post of 2026-12-17, caption 'In full "
      "-ARRMOOR', carries Plate XIII - QVANTVM Prime Root, Seal of the "
      "Duel - and the order for this strike was that exact plate in "
      "all Twelve Tongues. Slice A courted the source from pixels; "
      "Slice B seated the roster and labels; Slice C measured Lex v4 "
      "coverage and shaping. This MAGVS is the integration.",
      "Roster, in order: I Greek, II Hebrew, III Arabic, IV Latin, "
      "V Japanese, VI Korean, VII English, VIII Spanish, IX French, "
      "X German, XI Russian, XII Mandarin - the Familia twelve.",
      "",
      "II. WHAT WAS BUILT",
      "Twelve plates, 1600x2000, layout replicated seat for seat: "
      "header, left Definition, centre Ouroboros seal drawn by code, "
      "right Proposition with the boxed 0 = 2 seat, bottom Proof in "
      "three columns, QUBIT circuit strip, QED, footer. Title, seal "
      "and faces labels are Slice B byte-for-byte; body lines are "
      "desk translations, tier CONSTRUCTED. Lex v4 faces per Slice C; "
      "RAQM shaping throughout; Hebrew and Arabic RTL."]),
    ("III. THE REPAIR - MARKED, ORIGINAL PRESERVED",
     "",
     ["The source perimeter labels duplicate 1 and 13 and never show "
      "3, 5, 7, 10 (Slice A A3). Repair, marked on every plate: "
      "medallions 1-12 clockwise from the top, no duplicates; centre "
      "disc is the anchor, 13. 13 Nodes = 12 Faces + 1 Anchor reads "
      "exact. The original thumbnail stands byte-identical in "
      "source/; nothing issued was rewritten.",
      "Kept as drawn, flagged: inner 12/8 label against 13/8; DVEL "
      "against Duel. His pen.",
      "",
      "IV. COUNTS, GUARD, AUDITS",
      "12 tongue plates + 1 contact sheet (3x4) = 13 images, sealed "
      "in SEAL-MANIFEST.json. Medallions 12 + 1 = 13 per plate, "
      "labels exactly 1..13. Cmap guard: 10,120 characters checked, "
      "0 missing. 5 + 8 = 13; 13 = 12 + 1. Greek, Arabic, Japanese "
      "and English read back visually whole; first-strike overflows "
      "repaired in place and re-read.",
      "Arsenal seat: the segmented-run RTL typesetter with cmap "
      "guard is the reusable gain for every future Lex plate.",
      "",
      "V. DUEL LITERAL, QVANTVM INSCRIPTIONAL",
      "Duel rendered literal in all twelve, the title's word. The "
      "Dyad alternative - the source plate's own Greek, Seal of the "
      "Dyad, the 13/5 to 13/8 pair - stands printed as a pen seat; "
      "one tap re-renders. QVANTVM inscriptional throughout; the "
      "source QVANTUM stands as issued.",
      "",
      "VI. PEN SEATS",
      "1 Duel vs Dyad. 2 Prime sense; German and Mandarin compounds "
      "CONSTRUCTED. 3 Body translations. 4 Inner 12/8. 5 Mandarin "
      "Simplified/Traditional, face-form caveat. 6 Roster. "
      "7 Announcement staged, not fired."]),
    ("VII. FOUR-ELEMENT CONTENT TEST",
     "",
     ["Inputs: Slice A court, Slice B labels, Slice C faces, Lex v4 "
      "fonts, source preserved. Processes: code-drawn counted seal, "
      "RAQM, RTL segmentation, cmap guard, visual read-back, marked "
      "repair. Outputs: 12 plates + contact sheet + MAGVS MD/PDF + "
      "manifest + tests + staged announcement, pushed to pontifex. "
      "Tolerances: labels exact, cmap missing zero, Slice B labels "
      "byte-for-byte, overflows repaired before sealing.",
      "",
      "The twelve plates and the contact sheet follow, whole and "
      "unaltered, I through XII.",
      "",
      "Colophon: generated by build_plates.py and build_magvs_pdf.py "
      "(PIL + RAQM/HarfBuzz, fontTools cmap guard), 2026-12-24. "
      "Authorship exclusively Johnathan 'Qasparr' Monroe. Method of "
      "Science. Aim of Religion.",
      "Flagpole of Claim and Coinage reserved, as it opened.",
      "93 - Live, Love, and let Love, Live."]),
]


def text_page(title, subtitle, paras, first=False):
    img = Image.new("RGB", (PW, PH), BG)
    d = ImageDraw.Draw(img)
    y = 110
    if first and os.path.exists(LOGO):
        try:
            logo = Image.open(LOGO).convert("RGBA")
            logo.thumbnail((240, 240))
            img.paste(logo, ((PW - logo.width) // 2, 60), logo)
            y = 60 + logo.height + 40
        except Exception:
            pass
    for line in textwrap.wrap(title, 34):
        d.text((PW // 2, y), line, font=font(BOLD, 44), fill=INK,
               anchor="mm")
        y += 58
    if subtitle:
        y += 10
        for line in textwrap.wrap(subtitle, 52):
            d.text((PW // 2, y), line, font=font(SERIF, 30), fill=GOLD,
                   anchor="mm")
            y += 42
    y += 34
    for p in paras:
        if not p:
            y += 26
            continue
        head = p[:4].strip() in ("I.", "II.", "III.", "IV.", "V.", "VI.",
                                 "VII.") and len(p) < 70
        for line in textwrap.wrap(p, 62):
            d.text((130, y), line,
                   font=font(BOLD if head else SERIF, 30 if head else 29),
                   fill=INK, anchor="lm")
            y += 44
        y += 14
    return img


def main():
    pages = [text_page(t, s, p, first=(i == 0))
             for i, (t, s, p) in enumerate(PAGES_TEXT)]
    import json
    manifest = json.load(open(os.path.join(HERE, "SEAL-MANIFEST.json")))
    files = [t["file"] for t in manifest["tongues"]]
    files.append(manifest["contact_sheet"]["file"])
    for f in files:
        plate = Image.open(os.path.join(HERE, f)).convert("RGB")
        page = Image.new("RGB", (PW, PH), (8, 8, 16))
        plate.thumbnail((PW - 60, PH - 120))
        page.paste(plate, ((PW - plate.width) // 2, 40))
        pages.append(page)
    total = len(pages)
    for i, page in enumerate(pages):
        d = ImageDraw.Draw(page)
        footer = (f"— {i + 1} of {total} — | All Rights Reserved, "
                  "Without Prejudice | Flagpole of Claim and Coinage "
                  "reserved")
        d.text((PW // 2, PH - 42), footer, font=font(SERIF, 24),
               fill=GOLD, anchor="mm")
    out = os.path.join(HERE, "MAGVS-TEACHERS-REVISION.pdf")
    pages[0].save(out, save_all=True, append_images=pages[1:],
                  resolution=150.0)
    print(out, total, "pages")


if __name__ == "__main__":
    main()

# 93 — Live, Love, and let Love, Live.
