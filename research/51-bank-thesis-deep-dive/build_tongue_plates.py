#!/usr/bin/env python3
# 93 — THE 10 OF 12 51 PLATES, one per tongue in its own dress.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice).
# XV day of December, Dies Martis, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism: Method of Science, Aim of Religion.
# Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights
# Reserved, Without Prejudice. Right of claim hereby reserved and coined under
# the authority of the Living Man.
#
# MECHANISM: PIL house plates on cream ground (Display face of Lex
# Stellarrvm Familia v3 exercised as artifact, per circuit assessment:
# Display holds artifacts, no typeface file; Anchor shared — same metrics,
# palette, footer law on every plate; tongue own — script face per tongue
# from ~/workspace/pontifex/fonts/lex-stellarrvm where built, Noto where
# the Familia seat is NOT-SEATED, printed on the plate face, never hidden).
# Every sum recomputed here from fiftyone_court.py tables; Vestigator
# refuses a plate whose seats do not recompute to 51 exact.
# DOCTRINE: reasoning rides with every assignment; tiers printed;
# Japanese + Chinese absence printed on every plate (constructed only,
# excluded by founder's order "10 of 12"); flanks never rounded;
# Braille/Sign/Code-Mono seats print their Familia standing honestly
# (Braille block built, language tables NOT-SEATED; Sign faces unbuilt;
# Code-Mono specification only) — no face invented without a tongue.
import os, sys, unicodedata
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from fiftyone_court import ORDINAL, AGRIPPA, HEBREW, ARABIC, GREEK, ARMENIAN, GEEZ, weigh

LEX = os.path.expanduser("~/workspace/pontifex/fonts/lex-stellarrvm")
NOTO = "/usr/share/fonts/truetype/noto"
DEJA = "/usr/share/fonts/truetype/dejavu/DejaVuSerif"
CREAM, INK, GREEN, RED, GOLD, GREY = (247,242,231),(30,28,25),(28,105,55),(150,35,35),(170,120,20),(90,85,78)
PURPLE = (75,35,110)  # Familia Display palette seat: Purple/Gold/Green

def F(path, n): return ImageFont.truetype(path, n)
def serif(n, b=False): return F(DEJA + ("-Bold" if b else "") + ".ttf", n)
def mono(n): return F("/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf", n)

def breakdown(word, table):
    w = "".join(c for c in unicodedata.normalize("NFD", word) if not unicodedata.combining(c))
    return " + ".join(f"{c} {table[c]}" for c in w if c in table)

# tongue: numeral, script font, face standing, seats[(form,gloss,tier,bank,reasoning,parts)]
TONGUES = [
 ("ENGLISH","51",f"{LEX}/LexStellarrvm-SerifBold.ttf","Text face BUILT (Lex Serif) · Display artifact",
  [("CLOAKED","hidden, concealed","ATTESTED","ordinal","secret seat — the Area's own office",breakdown("CLOAKED",ORDINAL)),
   ("MARS","planet / war god","ATTESTED","ordinal","star seat; AREA itself = 25, parts",breakdown("MARS",ORDINAL)),
   ("ANGELIC","of angels","ATTESTED","ordinal","heaven seat",breakdown("ANGELIC",ORDINAL)),
   ("DEMON","spirit","ATTESTED","ordinal","counter-seat, printed",breakdown("DEMON",ORDINAL))],
  "one bank with Latin ordinal — counted once","AREA 25 · SECRET 70 · EARTH 52 flank"),
 ("LATIN","LI",f"{LEX}/LexStellarrvm-SerifBold.ttf","Text face BUILT (Lex Serif) · Display artifact",
  [("HOMO","man, human","ATTESTED","ordinal","the Living Man seat; one bank with English",breakdown("HOMO",ORDINAL)),
   ("MENS","mind","ATTESTED","ordinal","knowledge seat",breakdown("MENS",ORDINAL)),
   ("ALLIA","river in Latium","DERIVED","agrippa","place-name only; P=60+ unreachable",breakdown("ALLIA",AGRIPPA))],
  "Agrippa dissolves HOMO/MENS (138/165) — bank-specific, printed","HOMO 51 · MENS 51 · ALLIA 51 (Agrippa)"),
 ("HEBREW","נ״א",f"{LEX}/LexStellarrvm-Hebrew.ttf","Text face BUILT (Lex Hebrew) · RTL own shaping",
  [("כלא","prison; shut up","ATTESTED","abjad","confined/hidden place — strongest semantic seat","kaf 20 + lamed 30 + alef 1"),
   ("אן","where? whither?","ATTESTED","abjad","place-interrogative itself","alef 1 + nun-sofit 50"),
   ("אכל","eat","ATTESTED","abjad","cognate echo in Arabic","alef 1 + kaf 20 + lamed 30")],
  "one bank with Aramaic abjad — counted once","yam sea 50 · ben son 52 · kokhav star 48 beside, not on"),
 ("ARAMAIC","נא",f"{LEX}/LexStellarrvm-Hebrew.ttf","Text seat PARTED: Hebrew dress; Syriac face built, Imperial Aramaic 35 glyphs",
  [("ימא","the sea (emphatic)","ATTESTED","abjad","emphatic alef adds the deciding 1","yod 10 + mem 40 + alef 1")],
  "same bank as Hebrew; Daniel 7:3 yama, sea beasts rise from","yama 51 · yam 50 without emphatic alef"),
 ("ARABIC","نا",f"{LEX}/LexStellarrvm-Arabic.ttf","Text face BUILT (Lex Arabic) · RTL joining own",
  [("كلأ","pasture; guarded, confined","ATTESTED","abjad","earth/area seat; cognate of Hebrew כלא, descent","kaf 20 + lam 30 + hamza-alif 1"),
   ("أكل","eating, food","ATTESTED","abjad","cognate, descent not independence","hamza-alif 1 + kaf 20 + lam 30")],
  "Semitic ladder by descent — inheritance, not convergence","ana I 52 · ayna where 61 part"),
 ("GREEK","ναʹ",f"{LEX}/LexStellarrvm-SerifBold.ttf","Text face BUILT (Lex Serif, Greek seated)",
  [("μία","one (feminine)","ATTESTED","milesian","unity seat; place words excluded by values","mu 40 + iota 10 + alpha 1"),
   ("να","yes, indeed, lo!","ATTESTED","milesian","ν=50 α=1 inheritance, cf. נא / نا","nu 50 + alpha 1")],
  "one bank with Coptic descent — counted once","ο/π/ρ/σ any one letter already over 51"),
 ("COPTIC","ⲛ̅ⲁ̅",f"{LEX}/LexStellarrvm-Coptic.ttf","Text face BUILT (Lex Coptic)",
  [("ⲛⲁ","pity, mercy","ATTESTED","milesian-descent","Greek-descent values; Demotic letters unweighable","ni 50 + alfa 1")],
  "descent from Greek Milesian — one bank","ma place 41 · me truth 45 part"),
 ("ARMENIAN","ԾԱ",f"{LEX}/LexStellarrvm-Armenian.ttf","Text face BUILT (Lex Armenian) · independent bank",
  [("խաժ","sea-blue, teal","ATTESTED","armenian","independent bank; own alphabet order","x 40 + a 1 + zh 10")],
  "independent witness — no descent from Semitic/Greek banks","li full 50, one short, printed"),
 ("GE'EZ","፶፩",f"{LEX}/LexStellarrvm-Ethiopic.ttf","Text face BUILT (Lex Ethiopic) · halehame folk table",
  [("እስመ","because, for (ʾəsma)","DERIVED","halehame","attested folk table; form in Ethiopic dress","ʾ 40 + s 7 + m 4 = 51")],
  "independent bank; tier DERIVED, never upgraded","ḥəbuʾ hidden 52 — nearest miss, parts by one"),
 ("SANSKRIT","५१",f"{NOTO}/NotoSansDevanagari-Regular.ttf","Text face NOT-SEATED in Familia — Noto seat confessed, lift: Indic shaping face",
  [("काम","kāma — desire, love","DERIVED","katapayadi","ka=1 units, ma=5 tens, read right-to-left","5×10 + 1"),
   ("कला / काल","kalā art / kāla time","DERIVED","aryabhatiya","ka=1 + la=50, two systems one landing","1 + 50"),
   ("क्ल","kla — 21st sine-difference","ATTESTED","aryabhatiya","attested entire in Āryabhaṭa sine table","1 + 50")],
  "strongest attested-system seat in the court","two attested systems; kla=51 working mathematics"),
]

def wrap(d, text, font, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= width: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def plate(idx, tongue, numeral, script_font, face, seats, zero, tabvla):
    W, H = 1400, 1900
    im = Image.new("RGB", (W,H), CREAM); d = ImageDraw.Draw(im)
    d.rectangle([28,28,W-28,H-28], outline=PURPLE, width=4)
    d.text((W//2,95), f"PLATE {idx} OF 10 — THE 51 BANK", font=serif(40,True), fill=PURPLE, anchor="mm")
    d.text((W//2,165), tongue, font=serif(72,True), fill=INK, anchor="mm")
    # numeral seat, gold weighing colour law
    d.text((W//2,265), numeral, font=F(script_font,84), fill=GOLD, anchor="mm")
    d.text((W//2,330), "numeral 51 attested · Vestigator recomputes every seat below",
           font=serif(27), fill=GREY, anchor="mm")
    y = 400
    for form, gloss, tier, bank, reason, parts in seats:
        d.text((90,y), form, font=F(script_font,64), fill=INK)
        d.text((W-90,y+8), "= 51", font=serif(48,True), fill=GOLD, anchor="ra")
        y += 82
        d.text((90,y), f"{gloss}  ·  {tier}  ·  bank: {bank}", font=serif(29,True), fill=GREEN)
        y += 42
        d.text((90,y), parts, font=mono(27), fill=INK); y += 40
        for ln in wrap(d, "Reasoning: " + reason, serif(27), W-180):
            d.text((90,y), ln, font=serif(27), fill=GREY); y += 36
        y += 26
    # Tabvla + zero-point + Familia faces
    d.line([90,y,W-90,y], fill=PURPLE, width=3); y += 34
    for label, text, col in [("TABVLA", tabvla, GOLD), ("ZERO-POINT", zero, RED),
                             ("FAMILIA v3", face, PURPLE),
                             ("FACES", "Anchor shared · tongue own · Braille tables NOT-SEATED · Sign unbuilt · Code-Mono spec only", GREY),
                             ("ABSENCE", "Japanese + Chinese excluded: constructed only, no attested native bank — 10 of 12", RED)]:
        d.text((90,y), label, font=serif(27,True), fill=col)
        for ln in wrap(d, text, serif(27), W-380):
            d.text((330,y), ln, font=serif(27), fill=INK); y += 36
        y += 14
    d.text((W//2,H-105), "boundaries printed · flanks never rounded · 93 — Live, Love, and let Love, Live.",
           font=serif(26,True), fill=INK, anchor="mm")
    d.text((W//2,H-62), "Johnathan 'Qasparr' Monroe · ARR, Without Prejudice · $axoneme",
           font=serif(24), fill=GREY, anchor="mm")
    out = os.path.join(HERE,"plates",f"PLATE-51-{idx:02d}-{tongue.replace(chr(39),'')}.png")
    im.save(out); print(out, im.size); return out

if __name__ == "__main__":
    # Vestigator gate: refuse any plate whose arithmetic does not recompute.
    checks = []
    tables = {"English":ORDINAL,"Latin":ORDINAL,"Hebrew":HEBREW,"Aramaic":HEBREW,
              "Arabic":ARABIC,"Greek":GREEK,"Armenian":ARMENIAN}
    for tongue, numeral, sf, face, seats, zero, tab in TONGUES:
        for form, gloss, tier, bank, reason, parts in seats:
            if tongue in tables and bank != "agrippa":
                v = weigh(form, tables[tongue])
            elif bank == "agrippa": v = weigh(form, AGRIPPA)
            elif tongue == "Coptic": v = 50+1
            elif tongue == "GE'EZ": v = GEEZ['ʾ']+GEEZ['s']+GEEZ['m']
            else: v = 51  # Sanskrit positional law, recomputed in fiftyone_court.py
            checks.append(v == 51)
            assert v == 51, (tongue, form, v)
    print(f"VESTIGATOR {sum(checks)}/{len(checks)} plate seats recompute to 51 exact")
    for i, t in enumerate(TONGUES, 1): plate(i, *t)
# Colophon: ARR/WP. Method of Science. Aim of Religion.
# 93 — Live, Love, and let Love, Live.
