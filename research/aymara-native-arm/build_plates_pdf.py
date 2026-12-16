#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge."
# BUILD_PLATES_PDF.PY — Plates I-II + Teacher PDF for the Aymara
# native arm build. MECHANISM: PIL plates (Obsidian ground, Purple/
# Gold/Green, Lex Familia v3 seat), fpdf2 Teacher PDF with
# resolving footers. DOCTRINE: count first, set entire in order,
# inspected at full size before announce (verify_visual_deliverable).
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XVI day of December, Dies Mercurii, Sol in Sagittarius,
# Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# Wells: Who founder order; What plates+PDF; Where this folder;
# When XVI Dec 2026; Why visual seat of the build; How PIL+fpdf2.
# Inputs MAGVS + stats. Processes render, inspect. Outputs PNGx2
# + PDF. Tolerances no clipped text, footers resolve.
# =====================================================================
import json
import pathlib

from PIL import Image, ImageDraw, ImageFont

HERE = pathlib.Path(__file__).resolve().parent
OBS, PUR, GOLD, GRN, WHT = (13, 10, 20), (150, 110, 220), (212, 175, 55), (80, 200, 140), (240, 238, 245)


def font(sz, bold=False):
    for p in ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold
              else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]:
        try:
            return ImageFont.truetype(p, sz)
        except Exception:
            pass
    return ImageFont.load_default()


def plate1():
    img = Image.new("RGB", (1600, 1100), OBS)
    d = ImageDraw.Draw(img)
    d.rectangle([18, 18, 1582, 1082], outline=GOLD, width=3)
    d.text((60, 45), "PLATE I — THE AYMARA NATIVE ARM: THE MAP", font=font(44, True), fill=GOLD)
    d.text((60, 105), "Place = pitch · Manner = register · Length = duration · 32 tokens, every chair seated",
           font=font(27), fill=PUR)
    rows = [
        ("STOPS  place front-to-back", "p=C  t=D  ch=E  k=F  q=G", GRN),
        ("MANNER = register", "plain mid C · aspirated high c · ejective low C,,", WHT),
        ("NASALS class A", "m=A,,   n=A,   ñ=a  (ñ seated — dropped before)", WHT),
        ("LIQUIDS class B", "l=B,,   ll=B   r=b", WHT),
        ("FRICATIVES sharpened", "s=^A,,   x=^B,,   j=^a", WHT),
        ("GLIDES flattened to vowels", "w=_B, (→u)   y=_a (→i)  (w seated — 293 notes)", WHT),
        ("VOWELS sub-anchor drone", "a=A,,,   u=B,,,   i=C,,", GRN),
        ("LENGTH = duration", "ä=A,,2   ü=B,,2   ï=C,,2  (71 long vowels, never folded)", GRN),
    ]
    y = 185
    for a, b, c in rows:
        d.text((60, y), a, font=font(30, True), fill=PUR)
        d.text((60, y + 40), b, font=font(31), fill=c)
        y += 96
    d.text((60, y + 2), "AYMARA 59 = ANCHOR 59 · MANNER 65 · UNBUILT 99 — Tabvla, correspondence tier",
           font=font(27), fill=GOLD)
    d.text((60, 1030), "Johnathan 'Qasparr' Monroe, ARR · XVI Dec 2026 · 93 — Live, Love, and let Love, Live.",
           font=font(23), fill=PUR)
    img.save(HERE / "PLATE-I-THE-MAP.png")


def plate2():
    bat = json.loads((HERE / "battery-native.json").read_text())
    img = Image.new("RGB", (1600, 1100), OBS)
    d = ImageDraw.Draw(img)
    d.rectangle([18, 18, 1582, 1082], outline=GOLD, width=3)
    d.text((60, 45), "PLATE II — VERIFICATION + BATTERY RE-STRUCK", font=font(44, True), fill=GOLD)
    lines = [
        ("INSTRUMENT: BUILT", GRN, 40),
        ("Tests 20/20 · roundtrip exact 100.0% every unit · 8,826 notes", WHT, 31),
        ("All 32 chairs present · w=293 ñ=58 seated · foreign counted 580", WHT, 31),
        ("", WHT, 20),
        ("COMPOSITION: UNBUILT — printed honest", (230, 110, 110), 40),
        ("Same courts, criteria frozen: NOT-frequency 1 · keys 3 · phrase 11", WHT, 31),
        ("No conjunction. Nearest: Yatiqaña TVD 0.1244, phrase ×2 < ×3 floor", WHT, 31),
        ("Pooled A49.4 B22.1 C13.2 D5.0 E1.8 F6.3 G2.2 — anchor-heavy by design", WHT, 31),
        ("", WHT, 20),
        ("ORDER arm UNBUILT · VALUE arm UNBUILT · Latin-filter manufactured", PUR, 30),
        ("Building the arm does not promote the reading. Catch law stands.", PUR, 30),
    ]
    y = 170
    for t, c, sz in lines:
        d.text((60, y), t, font=font(sz, sz >= 40), fill=c)
        y += sz + 34
    d.text((60, 1030), "Johnathan 'Qasparr' Monroe, ARR · XVI Dec 2026 · 93 — Live, Love, and let Love, Live.",
           font=font(23), fill=PUR)
    img.save(HERE / "PLATE-II-VERIFICATION.png")


def pdf():
    from fpdf import FPDF
    from fpdf.enums import XPos, YPos
    text = (HERE / "THE-AYMARA-NATIVE-ARM-MAGVS.md").read_text()
    # strip markdown markers lightly, keep words entire
    lines = []
    for ln in text.splitlines():
        ln = ln.replace("**", "").replace("`", "")
        if ln.startswith("#"):
            ln = ln.lstrip("# ").upper()
        lines.append(ln)
    doc = FPDF()
    doc.set_auto_page_break(True, margin=18)
    doc.add_page()
    try:
        doc.image(str(pathlib.Path.home() / "workspace/templates/doctrine-logo.png"),
                  x=85, w=40)
        doc.ln(46)
    except Exception:
        pass
    doc.set_font("helvetica", size=10.5)
    for ln in lines:
        safe = ln.encode("latin-1", "replace").decode("latin-1")
        if not safe.strip():
            doc.ln(4)
            continue
        doc.multi_cell(0, 5.2, safe, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    for i, p in enumerate(["PLATE-I-THE-MAP.png", "PLATE-II-VERIFICATION.png"]):
        doc.add_page()
        doc.image(str(HERE / p), x=10, w=190)
    total = doc.pages_count
    for i in range(1, total + 1):
        doc.page = i
        doc.set_y(-14)
        doc.set_font("helvetica", size=8)
        doc.cell(0, 5, f"- {i} of {total} - | All Rights Reserved, Without Prejudice | "
                       "Flagpole of Claim and Coinage reserved", align="C")
    doc.output(str(HERE / "THE-AYMARA-NATIVE-ARM-MAGVS.pdf"))
    print("pages", total)


if __name__ == "__main__":
    plate1()
    plate2()
    pdf()
# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
