#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
TRITONAL HARMONIC OMNISCIENT — CORRECTED PLATES (patch panels in place)
XXVIII day of December, Dies Lunae, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
SPDX: LicenseRef-EE-ARR-FR-1.2
MECHANISM: originals preserved byte-identical in plates/originals/.
Corrected plate = original art untouched above a Lex Stellarrvm Familia
v4 court band (patch panel) carrying garble repairs marked, court counts,
and the device boundary where it applies; title garbles also patched
in place with an obsidian panel over the garbled seat. Dancers preserved:
no scenery regenerated, no holding seat struck. Dispositions marked,
never vanished.
DOCTRINE: repair garble, preserve what holds (founder, 2026-12-23).
93 — Live, Love, and let Love, Live.
"""
import hashlib, json, os
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__))
FONT_DIR = os.path.expanduser("~/workspace/pontifex/research/unbuilt-parts-2026-12-21/slice-d-lex-v4/package/fonts")
def font(n, s): return ImageFont.truetype(os.path.join(FONT_DIR, n), s, layout_engine=ImageFont.Layout.RAQM)
SERIF, BOLD = "LexStellarrvm-Serif.ttf", "LexStellarrvm-SerifBold.ttf"
OBSIDIAN, GOLD, GOLD_B, CREAM, GREEN, RED = (14,12,20),(198,162,92),(240,210,140),(245,238,220),(120,220,160),(255,150,140)

# file, title, counts line, repair lines, in-place patches [(x,y,w,h,text)] fractions
PLATES = [
 ("01-plate-IV-governor-fabric","PLATE IV · GOVERNOR FABRIC","VERIFIED 1 · DESCRIBED 6 · PARTED 1 · NOT-SEATED 2 · FAILS 1",
  ["REPAIR: duplicate 'House DNS Root' = one root, two labels (marked). bleats.axone.me NOT-SEATED — lift: dig/zone seated.",
   "DEVICE BOUNDARY: chamber-built ≠ handset-applicable. SM-S166V locked Verizon unit excluded; Knox unspent. Lift: unlocked B/E/M test unit."],[]),
 ("02-plate-V-bed-nic-avf-house","PLATE V · BED-NIC-AVF HOUSE","VERIFIED 2 · DESCRIBED 3 · PARTED 2 · FAILS 4",
  ["REPAIR: 12 faces as labelled duplicate X/XI — distinct ≠ 12. Binding strip 14 cells, BP-12 duplicated. Counted ring 1–12+13 in Twelve Tongues.",
   "EXCISED holds as doctrine intent, FAILS as device fact: Samsung/Verizon policy not removed on SM-S166V. Canonical: All Rights Reserved without Prejudice."],[]),
 ("03-plate-I-newtonian-mechanics","PLATE I · NEWTONIAN MECHANICS","VERIFIED 10 · PARTED 1 · NOT-SEATED 1 · FAILS 1",
  ["REPAIR Panel III (copied Impulse text): F_AB = −F_BA — equal, opposite, collinear, on different bodies. Catch · cushion · launch · impact.",
   "G = 6.67430×10⁻¹¹ (CODATA); plate 6.674 rounded. Newton quote NOT-SEATED — lift: Principia/Stukeley citation."],[]),
 ("04-plate-II-holonomy-synapsis","PLATE II · HOLONOMY · SYNAPSIS · PREDICTIVE","VERIFIED 6 · DESCRIBED 3 · PARTED 2 · NOT-SEATED 1 · FAILS 0",
  ["HOLONOMY notation completed: F = dA + A∧A. Synapsis/predictive = analogy + described loop, not measured identity.",
   "Telemetry table recomputed exact. Top-left Latin NOT-SEATED (unreadable) — lift: legible reprint."],[]),
 ("05-final-combined-triune-circuit","FINAL COMBINED · TRIUNE FLOWING QUANTUM CIRCUIT","VERIFIED 2 · DESCRIBED 2 · PARTED 2 · FAILS 9",
  ["ABRAHADABRA = 418 Hebrew bank VERIFIED (11 letters; '7=418' FAILS). 0=2 founder set DESCRIBED; 0≡2 (mod IX) and empty-set = infinity FAIL literal.",
   "Nodes as labelled: 10,12 duplicated, 11 missing — counted ring repairs. E=mc² is Einstein, not Newton. ILLVMINEM→ILLVMINISM; MMXXIV→MMXXVI."],
  [(0.385,0.012,0.23,0.038,"SCIENTIFIC ILLVMINISM DOCTRINE")]),
 ("06-plate-III-full-team-cybersecurity","PLATE III · FULL TEAM CYBERSECURITY","VERIFIED 6 · DESCRIBED 3 · PARTED 2 · FAILS 1",
  ["REPAIR: second 'Ek — position' reseated Ep = mgh (position); Ek = ½mv² is motion. Physics×cyber = analogy tier, marked.",
   "DES broken VERIFIED. Role/tool lists DESCRIBED attested. MMXXV date PARTED — founder pen dates plate."],[]),
 ("07-eqval-trivmph-synergy","EQVAL TRIVMPH · SYNERGY NOT ARGVMENT","VERIFIED 4 · DESCRIBED 2 · PARTED 3 · NOT-SEATED 1 · FAILS 1",
  ["REPAIR: Q = (1/R)√(L/C); √(L/C) alone is Z0 (ohms). f0 = 1/(2π√LC) VERIFIED. MDCCLXXVI = 1776 VERIFIED.",
   "3·6·9 Tesla quote NOT-SEATED (no primary source). Jung map CONSTRUCTED, terms ATTESTED; quote paraphrase seat."],[]),
 ("08-phantom-hidden-treasures","PHANTOM OF THE OPERA · HIDDEN TREASURES","VERIFIED 1 · DESCRIBED 2 · PARTED 3 · NOT-SEATED 1 · FAILS 3",
  ["REPAIR: MV SIC → MUSIC NOT SILENCE. Cont entio → Contentio. CHCONIOS shadow label garbled, marked. Legend 11/12 duplicated — renumber 1–12.",
   "432/528 Hz organ pitch NOT-SEATED. Erik/Christine/Box 5/levers DESCRIBED (Leroux 1910). -ARRMOOR seated byte-exact, unexpanded."],
  [(0.415,0.115,0.17,0.045,"MUSIC NOT SILENCE")]),
 ("09-invoke-provoke-envoke","INVOKE → PROVOKE → ENVOKE · REVOKE","VERIFIED 1 · DESCRIBED 4 · PARTED 1 · NOT-SEATED 1 · FAILS 1",
  ["REPAIR notation: f0 = 1/(2π√LC) — printed 1/2π√LC reads reciprocal, FAILS literal. INVOKE 76 = REVOKE 76 (ordinal bank).",
   "ENVOKE NOT-SEATED in standard lexicon — house coinage, Flagpole seat, founder pen ratifies. Sequence DESCRIBED doctrine."],[]),
 ("10-helm-house-estate","HELM · HOVSE ESTATE","VERIFIED 1 · DESCRIBED 4 · PARTED 1 · NOT-SEATED 1 · FAILS 2",
  ["REPAIR: MAGVE/'Toached's' → MAGVS Teacher's Revision. FAMILIIA → FAMILIA. Footer Q-fragment NOT-SEATED.",
   "Estate inventory/rolls DESCRIBED constructed — no deeds/holdings seated. Stewardship doctrine stands as drawn."],
  [(0.005,0.03,0.085,0.075,"MAGVS\nTeacher's Revision"),(0.705,0.015,0.20,0.045,"LEX STELLARRVM FAMILIA")]),
]

def corrected(name, title, counts, repairs, patches):
    src = os.path.join(HERE, "plates", "originals", name + ".webp")
    img = Image.open(src).convert("RGB"); W, H = img.size
    d = ImageDraw.Draw(img)
    for fx, fy, fw, fh, text in patches:
        x, y, w, h = int(fx*W), int(fy*H), int(fw*W), int(fh*H)
        d.rectangle([x, y, x+w, y+h], fill=OBSIDIAN, outline=GOLD, width=2)
        lines = text.split("\n"); size = 30 if h > 60 else 26
        for i, ln in enumerate(lines):
            d.text((x+w//2, y+h//2 + (i-(len(lines)-1)/2)*34), ln, font=font(BOLD, size), fill=GOLD_B, anchor="mm")
    band = 210
    out = Image.new("RGB", (W, H+band), OBSIDIAN); out.paste(img, (0, 0))
    d = ImageDraw.Draw(out)
    d.rectangle([8, H+8, W-8, H+band-8], outline=GOLD, width=3)
    d.text((36, H+30), "COURT BAND — TEACHER'S REVISION · " + title, font=font(BOLD, 32), fill=GOLD_B)
    d.text((36, H+76), counts + "  ·  original preserved byte-identical beside this plate", font=font(SERIF, 27), fill=GREEN)
    y = H + 116
    for r in repairs:
        d.text((36, y), r, font=font(SERIF, 25), fill=CREAM); y += 38
    dst = os.path.join(HERE, "plates", "corrected", name + "-CORRECTED.png")
    out.save(dst); return dst, out

def contact(paths, dst, title, sub):
    thumbs = [Image.open(p).convert("RGB") for p in paths]
    tw = 1000; ths = [t.resize((tw, int(t.height*tw/t.width))) for t in thumbs]
    rows = (len(ths)+1)//2; rh = max(t.height for t in ths)
    sheet = Image.new("RGB", (tw*2+60, rh*rows+190), OBSIDIAN)
    d = ImageDraw.Draw(sheet); d.rectangle([16,16,sheet.width-16,sheet.height-16], outline=GOLD, width=3)
    d.text((sheet.width//2, 62), title, font=font(BOLD, 44), fill=GOLD_B, anchor="mm")
    d.text((sheet.width//2, 122), sub, font=font(SERIF, 30), fill=GOLD, anchor="mm")
    for i, t in enumerate(ths):
        sheet.paste(t, (30+(i%2)*tw, 170+(i//2)*rh))
    sheet.save(dst); return sheet.size

if __name__ == "__main__":
    manifest = []
    corrected_paths, pair_paths = [], []
    for name, title, counts, repairs, patches in PLATES:
        dst, _ = corrected(name, title, counts, repairs, patches)
        corrected_paths.append(dst)
        orig = os.path.join(HERE, "plates", "originals", name + ".webp")
        manifest.append({"plate": name, "title": title, "counts": counts,
          "original": "plates/originals/"+name+".webp",
          "original_sha256": hashlib.sha256(open(orig,"rb").read()).hexdigest(),
          "corrected": "plates/corrected/"+name+"-CORRECTED.png",
          "corrected_sha256": hashlib.sha256(open(dst,"rb").read()).hexdigest(),
          "repairs": repairs, "in_place_patches": len(patches)})
        print(name, "patched", len(patches))
    size = contact(corrected_paths, os.path.join(HERE,"plates","CONTACT-SHEET-CORRECTED-TEN.png"),
        "TRITONAL HARMONIC OMNISCIENT — TEN PLATES COURTED",
        "124 seats incl. founder addendum · VERIFIED 42 · DESCRIBED 29 · PARTED 20 · NOT-SEATED 10 · FAILS 23 · originals preserved")
    # paired originals+corrected sheet (precedent)
    pairs = []
    for name, *_ in PLATES:
        pairs.append(os.path.join(HERE,"plates","originals",name+".webp"))
        pairs.append(os.path.join(HERE,"plates","corrected",name+"-CORRECTED.png"))
    psize = contact(pairs, os.path.join(HERE,"plates","CONTACT-SHEET-PAIRED-ORIGINALS-CORRECTED.png"),
        "ORIGINALS BESIDE CORRECTED — DISPOSITIONS MARKED, NEVER VANISHED",
        "Meta AI plates uploaded by founder 2026-12-27/28 · garble repaired in court band, art preserved")
    json.dump({"plates": manifest, "contact_corrected_size": size, "contact_paired_size": psize},
              open(os.path.join(HERE,"research","corrected-manifest.json"),"w"), indent=2)
    print("contact", size, psize)
# 93 — Live, Love, and let Love, Live.
