#!/usr/bin/env python3
# 93 — Plates, THE 51 BANK THESIS. Authorship: Johnathan 'Qasparr' Monroe,
# ARR, All Rights Reserved, Without Prejudice. XV Dec, Anno V:xii e.n.
# MECHANISM: PIL house plates, cream ground, green HOLDS / red PARTS /
# gold weighing seat (colour law seated 2026-12-15). DOCTRINE: reasoning
# on the plate face; flanks printed, never rounded.
import os
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__))
F = "/usr/share/fonts/truetype/dejavu/DejaVuSerif"
def font(n, b=False): return ImageFont.truetype(F + ("-Bold" if b else "") + ".ttf", n)
CREAM, INK, GREEN, RED, GOLD = (247,242,231), (30,28,25), (28,105,55), (150,35,35), (170,120,20)
def plate(title, rows, out):
    W, H = 1400, 190 + 118*len(rows)
    im = Image.new("RGB", (W,H), CREAM); d = ImageDraw.Draw(im)
    d.text((W//2, 55), title, font=font(44,True), fill=INK, anchor="mm")
    y = 140
    for tag, head, sub in rows:
        col = {"HOLDS":GREEN,"PARTS":RED,"51":GOLD,"NS":RED}.get(tag, INK)
        d.text((60,y), tag, font=font(36,True), fill=col)
        d.text((300,y), head, font=font(34,True), fill=INK)
        d.text((300,y+48), sub, font=font(27), fill=(90,85,78))
        y += 118
    d.text((W//2,H-45), "boundaries printed · 93 — Live, Love, and let Love, Live.",
           font=font(27,True), fill=INK, anchor="mm")
    im.save(os.path.join(HERE,"plates",out)); print(out, im.size)

plate("PLATE I — THE 51 BANK, TWELVE SEATS", [
 ("HOLDS","Numeral 51 attested 12 / 12 tongues","na-alef, LI, ekapancasat, wushiyi, gojuichi entire"),
 ("HOLDS","Attested 51-words in 10 / 12 tongues","Vestigator 23/23 recompute exact"),
 ("PARTS","Japanese + Chinese: no native bank","hatake / fallback CONSTRUCTED, never attested"),
 ("PARTS","Twelve tongues = seven independent banks","descent counted once: Semitic, Greek-Coptic, ordinal"),
 ("HOLDS","Hidden place: Hebrew kla + Arabic kala' + CLOAKED","confined / guarded / concealed at 51"),
 ("PARTS","Meanings diverge: sea, one, mercy, love, man","arithmetic agrees by descent; meaning parts"),
 ("51","Sanskrit kama = love, kala = art/time, kla attested","two attested systems, one landing"),
], "PLATE-I-THE-SEATS.png")

plate("PLATE II — TABVLA + AREA 51 PROVENANCE", [
 ("HOLDS","'51' map designation attested by 1955","CIA history declassified 2013; Groom Lake"),
 ("NS","Designation intent NOT-SEATED","lift: 1955 naming memo; gap is not agreement"),
 ("PARTS","AEC grid origin DESCRIBED, contested","borders Area 15; 51/15 mirror constructed"),
 ("51","AREA 25 · AREA+51 76 · SECRET 70","ordinal bank, flanks never rounded"),
 ("51","GROOM LAKE 97 · NEVADA 47 · EARTH 52","near seats stand as seated"),
 ("51","ATTESTED 94 · AGREEMENT 88 · THESIS 80 · CLUE 41","no manufactured 93"),
 ("HOLDS","Sealed prediction seated, STILL OPEN","kill: symbolic intent in naming record"),
], "PLATE-II-TABVLA.png")
# Colophon: ARR/WP. Method of Science. Aim of Religion.
# 93 — Live, Love, and let Love, Live.
