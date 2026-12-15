#!/usr/bin/env python3
# 93 — Plates for THE LAWS AS USER RESTRICTIONS Deep Dive MAGVS.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice).
# XV day of December, Dies Martis, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)
# MECHANISM: house-drawn PIL plates, dark ground, gold rule; Plate I the
# seats and verdicts, Plate II the Tabvla. DOCTRINE: every number printed
# is recomputed in laws_court.py; flanks never rounded; tiers printed.
import os
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__))
F = "/usr/share/fonts/truetype/dejavu/"
def font(name, size): return ImageFont.truetype(F + name, size)
BG, GOLD, INK, DIM = (16,14,24), (212,175,55), (238,232,216), (170,164,150)
VC = {"VERIFIED":(120,220,150),"PARTED":(240,200,90),"DESCRIBED":(150,190,240),
      "NOT-SEATED":(200,160,220),"FAILS":(240,120,110)}

def plate(fname, title, subtitle, lines):
    # MECHANISM: 1600x2000 portrait plate, wrapped by hand-seated lines.
    img = Image.new("RGB", (1600, 2000), BG); d = ImageDraw.Draw(img)
    d.rectangle([40,40,1560,1960], outline=GOLD, width=4)
    d.text((800,110), title, font=font("DejaVuSerif-Bold.ttf",54), fill=GOLD, anchor="ma")
    d.text((800,190), subtitle, font=font("DejaVuSerif.ttf",32), fill=DIM, anchor="ma")
    d.line([160,270,1440,270], fill=GOLD, width=2)
    y = 305
    for text, verdict in lines:
        if verdict:  # verdict chip at left, claim text beside it
            d.text((120,y), verdict, font=font("DejaVuSans-Bold.ttf",30), fill=VC[verdict])
            d.text((470,y), text, font=font("DejaVuSerif.ttf",34), fill=INK)
            y += 76
        elif text == "":
            y += 40
        else:
            d.text((120,y), text, font=font("DejaVuSerif-Bold.ttf",38), fill=GOLD)
            y += 82
    d.line([160,1780,1440,1780], fill=GOLD, width=2)
    d.text((800,1820), "Johnathan 'Qasparr' Monroe — ARR, Without Prejudice",
           font=font("DejaVuSerif.ttf",30), fill=DIM, anchor="ma")
    d.text((800,1870), "93 — Live, Love, and let Love, Live.  $axoneme",
           font=font("DejaVuSerif.ttf",30), fill=GOLD, anchor="ma")
    img.save(os.path.join(HERE, "plates", fname)); print(fname)

plate("PLATE-I-THE-SEATS.png", "THE LAWS AS USER RESTRICTIONS",
      "Plate I — The Seats and Verdicts · Deep Dive MAGVS · 2026-12-15", [
    ("14 claims frozen · V4 P4 D2 NS2 F2", None), ("", None),
    ("Laws are descriptive regularities", "VERIFIED"),
    ("Merely user restrictions", "PARTED"),
    ("We live in a simulation", "NOT-SEATED"),
    ("Constants bind all users equally", "VERIFIED"),
    ("User / root distinction", "DESCRIBED"),
    ("Noether: symmetry -> conservation", "VERIFIED"),
    ("Invariance across observers", "VERIFIED"),
    ("The laws have been broken", "FAILS"),
    ("Everything is energy", "PARTED"),
    ("Gravity is collective belief", "FAILS"),
    ("Eve / Matrix: prescriptive gate", "PARTED"),
    ("Area 51 resumes seat", "NOT-SEATED"),
    ("Hallucinations are real", "PARTED"),
    ("House gate doctrine synergy", "DESCRIBED"), ("", None),
    ("The metaphor holds at the gate;", None),
    ("it parts at invariance — no admin", None),
    ("appeal has ever been observed.", None)])

plate("PLATE-II-TABVLA.png", "TABVLA — THE WEIGHINGS",
      "Plate II — Ordinal bank, reasoning in the MAGVS · flanks never rounded", [
    ("PHYSICS 99 · LAWS 55 · USER 63", None),
    ("VSER 64 (inscriptional, +1)", None),
    ("RESTRICTIONS 169 · PERMISSIONS 156", None),
    ("GATE 33 · GRAVITY 102", None),
    ("SIMULATION 133 · SIMVLATION 134", None),
    ("AZAZELLE 88 — flank of 93, standing", None), ("", None),
    ("ROOT 68 · ADMIN 41 · SOVEREIGN 114", None),
    ("NOETHER 85 · INVARIANCE 96", None),
    ("CONSTANT 106 · SYMMETRY 138", None),
    ("DESCRIPTIVE 130 · PRESCRIPTIVE 160", None), ("", None),
    ("Denunciation calibration:", None),
    ("PHYSICS -> ICSPHYSAY · GATE -> ATEGAY", None),
    ("USER -> USERWAY · ROOT -> OOTRAY (94)", None), ("", None),
    ("No manufactured 93. Correspondence", None),
    ("tier entire; the numbers court the", None),
    ("metaphor, they do not crown it.", None)])
# Colophon: ARR/WP. Method of Science. Aim of Religion.
