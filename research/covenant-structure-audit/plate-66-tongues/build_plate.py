#!/usr/bin/env python3
# =====================================================================
# 93 — BUILD_PLATE.PY — THE 66-TONGVES PLATE OF THE COVENANT STRUCTURE
# A Scientific Illuminist build of a plate under the Doctrine.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# VIII day of December, Dies Martis, Sol in Sagittarius,
# Anno V:xii e.n. (2026 e.v.)
# Classification: Enterprise • Educational • Research & Development
# Method of Science, Aim of Religion
# ---------------------------------------------------------------------
# MECHANISM: reads the two bench translation files (batch-a.json,
#   batch-b.json — the benches' returns, byte-preserved), remaps the
#   bench seat keys onto the plate's seat numbering (the post image's
#   own: ENDOWMENT is 01 — see DOCTRINE), audits every string against
#   the candidate faces' cmaps, and draws text in RUNS: each character
#   is drawn by the first face in the tongue's chain that holds its
#   glyph (Familia face, then the script's Noto, then DejaVu Sans) —
#   so digits and punctuation the display faces lack still print, and
#   every substitution is logged in font-audit.json. RTL text is
#   shaped (arabic-reshaper + python-bidi) BEFORE the run split, so
#   the split sees the very codepoints that will be drawn. The master
#   is drawn NATIVELY at 7680x3291 (21:9, 8K UHD — no upscale); the
#   chat render derives FROM the master by Lanczos reduction.
# DOCTRINE: the 66 of record are the Familia's sixty-six BRANCHES —
#   C(12,2) pairings of the twelve tongues (Family-66 architecture of
#   record; Familia Coverage Deep Dive A2 VERIFIED). The plate renders
#   the TWELVE tongues entire and seats the SIXTY-SIX as their matrix,
#   each branch cell carrying the COVENANT word in both its tongues.
#   No sixty-sixth tongue is invented; the coordinate prints on the
#   plate's own footer.
# SEAT NUMBERING: the post's carousel image numbers ENDOWMENT as 01
#   and ACCOUNTING as 07 (visual read of the slides, 2026-12-08). The
#   audit's frozen C-38 seating (ENDOWMENT as unnumbered header; 07
#   garbled in OCR) is CORRECTED at this coordinate — marked, never
#   vanished; the correction prints in the ledger. The benches were
#   briefed under the desk's earlier numbering and returned a working
#   VERIFICATION string for the old 07; that string is NOT seated on
#   the plate and is carried in the ledger as struck working material.
# FACE SEATS (each printed in the ledger): the Familia tongue face is
#   primary for every tongue EXCEPT Arabic body text, where the
#   Familia Arabic face's display-style glyphs are doubtful at text
#   sizes (glyph inspection, 2026-12-08) and Noto Sans Arabic is
#   seated instead; and Glagolitic offices/thesis, which the bench
#   supplied as Church Slavonic in Cyrillic transcription and which
#   are therefore set in the Familia Cyrillic face.
# INPUTS: batch-a.json, batch-b.json, branches of record from
#   lex-stellarrvm-family-66-CORRECTED.json, the Seal
#   (~/workspace/templates/doctrine-logo.png — TVRRIS VERITATIS).
# OUTPUTS: translations.json (the remapped data seat), font-audit.json,
#   PLATE-66-TONGVES-MASTER-7680x3291.png, PLATE-66-TONGVES-CHAT.png.
# TOLERANCES: master exactly 7680x3291; every seated character either
#   glyph-covered by a face in its chain or logged in font-audit.json.
# =====================================================================

import json
import subprocess
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont
from fontTools.ttLib import TTFont
import arabic_reshaper
from bidi.algorithm import get_display

HERE = Path(__file__).resolve().parent
HOME = Path.home()
ARCH = HOME / "workspace/your_files/lex-stellarrvm-family-66-CORRECTED.json"
SEAL = HOME / "workspace/templates/doctrine-logo.png"
FONTS66 = HOME / "workspace/pontifex/fonts/lex-stellarrvm-family-66"

W, H = 7680, 3291  # 21:9, 8K UHD — drawn natively at this size

BG     = (24, 4, 44)
PANEL  = (43, 12, 74)
PANEL2 = (54, 17, 90)
GOLD   = (255, 215, 0)
GOLD_D = (198, 160, 32)
CREAM  = (245, 237, 214)
DIM    = (196, 178, 222)
GREEN  = (64, 205, 130)
THESIS_C = (232, 214, 160)

EN_SEATS = [
    ("01", "ENDOWMENT",    "Dedicated resources"),
    ("02", "ENSHRINEMENT", "Protected principles and rights"),
    ("03", "ARK",          "Safekeeping of entrusted property"),
    ("04", "TOKEN",        "Evidence of a recorded right"),
    ("05", "COVENANT",     "Binding and lawful obligations"),
    ("06", "OATH",         "Faithful performance of office"),
    ("07", "ACCOUNTING",   "Verification of principal and proceeds"),
    ("08", "DISCHARGE",    "Lawful satisfaction of obligations"),
    ("09", "SETTLEMENT",   "Documented resolution"),
]
EN_THESIS = ("The essential distinction is that custody does not "
             "necessarily confer ownership, and delegated authority "
             "does not confer unrestricted beneficial entitlement.")

REMAP = {"01": "02", "02": "03", "03": "04", "04": "05", "05": "06",
         "06": "07", "08": "08", "09": "09"}

TONGUES = [
    ("Greek", "GREEK"), ("Hebrew", "HEBREW"), ("Arabic", "ARABIC"),
    ("Latin", "LATIN"), ("Japanese", "JAPANESE"), ("Geez", "GE'EZ"),
    ("Armenian", "ARMENIAN"), ("Coptic", "COPTIC"),
    ("Georgian", "GEORGIAN"), ("Russian", "CYRILLIC"),
    ("Glagolitic", "GLAGOLITIC"), ("Korean", "KOREAN"),
]
BRANCH_NAME = {"Greek": "Greek", "Hebrew": "Hebrew", "Arabic": "Arabic",
               "Latin": "Latin", "Japanese": "Japanese", "Geez": "Ge'ez",
               "Armenian": "Armenian", "Coptic": "Coptic",
               "Georgian": "Georgian", "Russian": "Cyrillic",
               "Glagolitic": "Glagolitic", "Korean": "Korean"}
RTL = {"Hebrew", "Arabic"}

DEJAVU = Path("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf")
DEJAVU_B = Path("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf")
SERIF = Path("/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf")
SERIF_B = Path("/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf")
DISPLAY = FONTS66 / "LexStellarrvm-Latin.ttf"

def noto(script_word, style="Regular"):
    out = subprocess.run(
        ["fc-match", "-f", "%{file}",
         f"Noto Sans {script_word}:style={style}"],
        capture_output=True, text=True).stdout.strip()
    return Path(out) if out else None

NOTO = {w: noto(w) for w in ["Hebrew", "Arabic", "Ethiopic", "Armenian",
                             "Coptic", "Georgian", "Glagolitic", "Greek"]}
NOTO["CJK"] = noto("CJK JP") or noto("CJK SC")
NOTO["Hangul"] = noto("CJK KR")
NOTO["Cyrillic"] = noto("Display")  # Noto Sans Display covers Cyrillic

SCRIPT_NOTO = {"Greek": "Greek", "Hebrew": "Hebrew", "Arabic": "Arabic",
               "Geez": "Ethiopic", "Armenian": "Armenian",
               "Coptic": "Coptic", "Georgian": "Georgian",
               "Japanese": "CJK", "Korean": "Hangul",
               "Russian": "Cyrillic", "Glagolitic": "Glagolitic",
               "Latin": "Greek"}
FAMILIA = {k: FONTS66 / f"LexStellarrvm-{n}.ttf" for k, n in [
    ("Greek", "Greek"), ("Hebrew", "Hebrew"), ("Arabic", "Arabic"),
    ("Latin", "Latin"), ("Japanese", "Japanese"), ("Geez", "Geez"),
    ("Armenian", "Armenian"), ("Coptic", "Coptic"),
    ("Georgian", "Georgian"), ("Russian", "Cyrillic"),
    ("Glagolitic", "Glagolitic"), ("Korean", "Korean")]}

def chain(key, kind="body"):
    """The face chain for a tongue. kind: body | name | office."""
    if key == "Arabic":
        # Familia Arabic face: display-style glyphs, doubtful at text
        # sizes — Noto Sans Arabic is the seated body face (ledger).
        return [NOTO["Arabic"], FAMILIA["Arabic"], DEJAVU]
    if key == "Glagolitic" and kind in ("office", "thesis"):
        return [FAMILIA["Russian"], NOTO["Cyrillic"], DEJAVU]
    ch = [FAMILIA[key]]
    n = NOTO.get(SCRIPT_NOTO[key])
    if n:
        ch.append(n)
    ch.append(DEJAVU)
    return [c for c in ch if c]

_cmaps = {}
def cmap_of(path):
    if str(path) not in _cmaps:
        try:
            _cmaps[str(path)] = TTFont(str(path)).getBestCmap()
        except Exception:
            _cmaps[str(path)] = {}
    return _cmaps[str(path)]

_fonts = {}
def font(path, size):
    k = (str(path), size)
    if k not in _fonts:
        _fonts[k] = ImageFont.truetype(str(path), size)
    return _fonts[k]

img = Image.new("RGB", (W, H), BG)
dr = ImageDraw.Draw(img)

GAPLOG = []
def runs(s, ch, log=True):
    """Split s into (text, face) runs by chain coverage. Measuring
    passes call with log=False — only drawn runs may log a gap."""
    out, cur, cur_face = [], "", None
    for c in s:
        face = next((p for p in ch if ord(c) in cmap_of(p)), None)
        if face is None:
            face = ch[-1]
            if log:
                GAPLOG.append({"char": c,
                               "codepoint": hex(ord(c))})
        if face == cur_face:
            cur += c
        else:
            if cur:
                out.append((cur, cur_face))
            cur, cur_face = c, face
    if cur:
        out.append((cur, cur_face))
    return out

def width(s, ch, size):
    return sum(dr.textlength(t, font=font(p, size))
               for t, p in runs(s, ch, log=False))

def draw_runs(x, y, s, ch, size, fill=CREAM, right=None):
    """Draw s in runs. If right is given, the line ends at right."""
    rs = runs(s, ch)
    total = sum(dr.textlength(t, font=font(p, size)) for t, p in rs)
    cx = (right - total) if right is not None else x
    for t, p in rs:
        dr.text((cx, y), t, font=font(p, size), fill=fill)
        cx += dr.textlength(t, font=font(p, size))
    return total

def fit_size(s, ch, size, max_w, min_size=18):
    while size > min_size and width(s, ch, size) > max_w:
        size -= 1
    return size

def wrap(s, ch, size, max_w, cjk=False):
    fnt_units = list(s) if cjk else s.split(" ")
    lines, cur = [], ""
    for u in fnt_units:
        trial = u if not cur else (cur + u if cjk else cur + " " + u)
        if width(trial, ch, size) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = u
    if cur:
        lines.append(cur)
    return lines

def shape(key, s):
    if key == "Arabic":
        return s  # Arabic is drawn UNSHAPED via libraqm (see a_draw)
    if key == "Hebrew":
        s = get_display(s)
    return s

# --- Arabic via libraqm: PIL shapes and orders the text itself ------
AR_PATH = NOTO["Arabic"]
def a_width(s, size):
    return dr.textlength(s, font=font(AR_PATH, size), direction="rtl",
                         language="ar")
def a_draw(right, y, s, size, fill=CREAM):
    w = a_width(s, size)
    dr.text((right - w, y), s, font=font(AR_PATH, size), fill=fill,
            direction="rtl", language="ar")
    return w
def a_draw_left(x, y, s, size, fill=CREAM):
    dr.text((x, y), s, font=font(AR_PATH, size), fill=fill,
            direction="rtl", language="ar")
    return a_width(s, size)
def a_fit(s, size, max_w, min_size=18):
    while size > min_size and a_width(s, size) > max_w:
        size -= 1
    return size
def a_wrap(s, size, max_w):
    lines, cur = [], ""
    for u in s.split(" "):
        trial = u if not cur else cur + " " + u
        if a_width(trial, size) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = u
    if cur:
        lines.append(cur)
    return lines

def text(x, y, s, fnt, fill=CREAM, anchor="la"):
    dr.text((x, y), s, font=fnt, fill=fill, anchor=anchor)

# --- Load benches, remap ----------------------------------------------
data = {}
for bf in ["batch-a.json", "batch-b.json"]:
    data.update(json.loads((HERE / bf).read_text(encoding="utf-8")))
tongues = {}
struck = {}
for key, label in TONGUES:
    src = data[key]
    seats = {"01": {"name": src["endowment"],
                    "office": src["endowment_office"]}}
    for bk, pk in REMAP.items():
        seats[pk] = src["seats"][bk]
    tongues[key] = {"label": label, "native_name": src["native_name"],
                    "script": src["script"],
                    "covenant_word": src["covenant_word"],
                    "seats": seats, "thesis": src["thesis"],
                    "notes": src["notes"]}
    struck[key] = src["seats"]["07"]
(HERE / "translations.json").write_text(
    json.dumps(tongues, ensure_ascii=False, indent=1), encoding="utf-8")

# --- Font audit (on the strings AS DRAWN: shaped where RTL) -----------
audit = {"tongues": {}, "struck_working_strings": struck,
         "face_seats": {
             "Arabic": "Noto Sans Arabic seated for body (Familia "
                       "Arabic face display-style, doubtful at text "
                       "sizes — glyph inspection 2026-12-08)",
             "Glagolitic offices/thesis": "Familia Cyrillic face "
                       "(bench supplied Church Slavonic in Cyrillic "
                       "transcription)"}}
for key, _ in TONGUES:
    rows = []
    strings = [("native_name", tongues[key]["native_name"], "name"),
               ("covenant_word", tongues[key]["covenant_word"], "name"),
               ("thesis", tongues[key]["thesis"], "thesis")]
    for num, s in tongues[key]["seats"].items():
        strings.append((f"seat {num} name", s["name"], "name"))
        strings.append((f"seat {num} office", s["office"], "office"))
    for label_s, s, kind in strings:
        drawn = s if key == "Arabic" else shape(key, s)
        ch = [AR_PATH, DEJAVU] if key == "Arabic" else chain(key, kind)
        fam_gaps = sorted({c for c in drawn
                           if ord(c) not in cmap_of(FAMILIA[key])})
        chain_gaps = sorted({c for c in drawn
                             if not any(ord(c) in cmap_of(p) for p in ch)})
        rows.append({"string": label_s, "familia_gaps": fam_gaps,
                     "chain_gaps": chain_gaps})
    audit["tongues"][key] = rows
(HERE / "font-audit.json").write_text(
    json.dumps(audit, ensure_ascii=False, indent=1), encoding="utf-8")

# =====================================================================
# HEAD
# =====================================================================
seal = Image.open(SEAL).convert("RGB").resize((470, 470), Image.LANCZOS)
img.paste(seal, (105, 78))
dr.rectangle([100, 73, 585, 558], outline=GOLD, width=4)
cx = 660
text(cx, 84, "THE COVENANT STRUCTURE", font(DISPLAY, 148), GOLD)
text(cx, 252, "—  WASHINGTON MELVIN  —", font(SERIF_B, 80), CREAM)
text(cx, 352,
     "From his post of 7 December 2026 · \u201cThe complete covenant "
     "structure\u201d · Foundational principle for Royal Publishing",
     font(SERIF, 42), DIM)
text(cx, 428, "OZ×DUTY + TRVVTH", font(DISPLAY, 96), GOLD)
text(cx, 536,
     "The OZ Formal Expression — every right asserted is multiplied "
     "by its duty (Oz×Duty, not Oz+Duty);", font(SERIF, 38), CREAM)
text(cx, 580,
     "all work is plotted on the alethic axis (TRVVTH). Office "
     "charter of 2026-09-27 (IDENTITY.md; Gazetteer of Oz §III).",
     font(SERIF, 38), CREAM)
fx = 7570
flag = ("Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, "
        "ARR, All Rights Reserved, Without Prejudice. Right of claim "
        "hereby reserved and coined under the authority of the "
        "Living Man.")
fy = 92
for line in wrap(flag, [SERIF], 34, 1490):
    text(fx, fy, line, font(SERIF, 34), DIM, anchor="ra")
    fy += 44
fy += 16
for line in ["All Rights Reserved without Prejudice.",
             "Under the Authority of the Living Man,",
             "standing in his Reservation."]:
    text(fx, fy, line, font(SERIF_B, 36), GOLD_D, anchor="ra")
    fy += 46
text(fx, fy + 8, "The structure is the author's; the renderings and",
     font(SERIF, 32), DIM, anchor="ra")
text(fx, fy + 50, "the plate are the house's.", font(SERIF, 32), DIM,
     anchor="ra")
dr.line([105, 640, 7575, 640], fill=GOLD, width=4)

# =====================================================================
# THE NINE SEATS — ENGLISH OF RECORD
# =====================================================================
text(105, 664, "THE NINE SEATS · ENGLISH OF RECORD",
     font(DISPLAY, 54), GOLD)
col_w = (7680 - 210 - 8 * 18) // 9
for i, (num, name, office) in enumerate(EN_SEATS):
    x = 105 + i * (col_w + 18)
    text(x, 736, num, font(DEJAVU_B, 40), GOLD_D)
    text(x, 782, name, font(SERIF_B, 50), GOLD)
    oy = 848
    for line in wrap(office, [SERIF], 37, col_w)[:3]:
        text(x, oy, line, font(SERIF, 37), CREAM)
        oy += 46
text(105, 1006, "THE THESIS — §1, the post's own sentence:",
     font(SERIF_B, 40), GOLD_D)
tsz = fit_size(EN_THESIS, [SERIF], 47, 7470)
tw_total = width(EN_THESIS, [SERIF], tsz)
draw_runs((7680 - tw_total) // 2, 1056, EN_THESIS, [SERIF], tsz, CREAM)
dr.line([105, 1168, 7575, 1168], fill=GOLD, width=4)

# =====================================================================
# THE TWELVE TONGUES
# =====================================================================
text(105, 1190, "THE TWELVE TONGVES OF RECORD · RENDERED ENTIRE",
     font(DISPLAY, 54), GOLD)
PX, PY = 105, 1272
PW = (7680 - 210 - 5 * 22) // 6
PH = 492
for idx, (key, label) in enumerate(TONGUES):
    t = tongues[key]
    x = PX + (idx % 6) * (PW + 22)
    y = PY + (idx // 6) * (PH + 22)
    dr.rectangle([x, y, x + PW, y + PH], fill=PANEL, outline=GOLD_D,
                 width=2)
    text(x + 22, y + 14, label, font(DEJAVU_B, 40), GOLD)
    nn = shape(key, t["native_name"])
    nch = chain(key, "name")
    if key == "Arabic":
        nsz = a_fit(nn, 44, PW - 380)
        a_draw(x + PW - 22, y + 12, nn, nsz, CREAM)
    elif key in RTL:
        nsz = fit_size(nn, nch, 44, PW - 380)
        draw_runs(0, y + 12, nn, nch, nsz, CREAM, right=x + PW - 22)
    else:
        nsz = fit_size(nn, nch, 44, PW - 380)
        draw_runs(x + 330, y + 12, nn, nch, nsz, CREAM)
    ly = y + 76
    step = 33 if key == "Glagolitic" else 37
    for num, _, _ in EN_SEATS:
        s = t["seats"][num]
        numw = dr.textlength(num + " ", font=font(DEJAVU_B, 28))
        if key == "Arabic":
            # Noto Sans Arabic holds no em/en dash (cmap-checked);
            # the hyphen is the separator this face can print.
            line = f"{s['name']} - {s['office']}"
            lsz = a_fit(line, 30, PW - 44 - numw)
            a_draw(x + PW - 22, ly, line, lsz, CREAM)
            text(x + 22, ly + 2, num, font(DEJAVU_B, 28), GOLD_D)
        elif key in RTL:
            line = shape(key, f"{s['name']} — {s['office']}")
            lch = chain(key)
            lsz = fit_size(line, lch, 30, PW - 44 - numw)
            draw_runs(0, ly, line, lch, lsz, CREAM, right=x + PW - 22)
            text(x + 22, ly + 2, num, font(DEJAVU_B, 28), GOLD_D)
        else:
            name_ch = chain(key, "name")
            off_ch = chain(key, "office")
            line = f"{s['name']} — {s['office']}"
            lsz = fit_size(line, name_ch if key != "Glagolitic"
                           else off_ch, 30, PW - 44 - numw)
            text(x + 22, ly + 2, num, font(DEJAVU_B, 28), GOLD_D)
            nx = x + 22 + numw + 6
            nw = draw_runs(nx, ly, shape(key, s["name"]), name_ch,
                           lsz, CREAM)
            draw_runs(nx + nw, ly, shape(key, f" — {s['office']}"),
                      off_ch, lsz, CREAM)
        ly += step
    if key == "Glagolitic":
        text(x + 22, ly + 2,
             "Offices & thesis: Church Slavonic, Cyrillic "
             "transcription — ledger.", font(DEJAVU, 20), GREEN)
    th = shape(key, t["thesis"])
    tch = chain(key, "thesis")
    cjk = key in ("Japanese", "Korean")
    if key == "Arabic":
        tsz = a_fit(th, 25, PW - 44, min_size=19)
        lines = a_wrap(th, tsz, PW - 44)[:3]
        ty = y + PH - 8 - 30 * len(lines)
        for line in lines:
            a_draw(x + PW - 22, ty, line, tsz, THESIS_C)
            ty += 30
    else:
        tsz = fit_size(th, tch, 25, PW - 44, min_size=19)
        lines = wrap(th, tch, tsz, PW - 44, cjk=cjk)[:3]
        ty = y + PH - 8 - 30 * len(lines)
        for line in lines:
            if key in RTL:
                draw_runs(0, ty, line, tch, tsz, THESIS_C,
                          right=x + PW - 22)
            else:
                draw_runs(x + 22, ty, line, tch, tsz, THESIS_C)
            ty += 30
    if key == "Arabic":
        text(x + 22, y + 412,
             "Set in Noto Sans Arabic (libraqm shaping) — Familia "
             "face is display-style; ledger.", font(DEJAVU, 20), GREEN)

dr.line([105, 2352, 7575, 2352], fill=GOLD, width=4)

# =====================================================================
# THE SIXTY-SIX BRANCHES
# =====================================================================
text(105, 2374,
     "THE SIXTY-SIX BRANCHES · C(12,2) = 66 · EVERY CELL CARRIES THE "
     "COVENANT WORD IN BOTH TONGVES OF ITS PAIRING",
     font(DISPLAY, 50), GOLD)
arch = json.loads(ARCH.read_text(encoding="utf-8"))
cov = {BRANCH_NAME[k]: (k, tongues[k]["covenant_word"])
       for k, _ in TONGUES}
MX, MY = 105, 2444
MW = (7680 - 210 - 5 * 18) // 6
MH = 52
for i, b in enumerate(arch["branches_66"]):
    x = MX + (i % 6) * (MW + 18)
    y = MY + (i // 6) * 60
    dr.rectangle([x, y, x + MW, y + MH], fill=PANEL2, outline=GOLD_D,
                 width=1)
    ka, wa = cov[b["tongue_a"]]
    kb, wb = cov[b["tongue_b"]]
    head = f"{b['branch_id']} {b['tongue_a'].upper()} × {b['tongue_b'].upper()}"
    text(x + 14, y + 13, head, font(DEJAVU_B, 24), GOLD_D)
    head_w = dr.textlength(head, font=font(DEJAVU_B, 24))
    pair = f"{shape(ka, wa)}  ·  {shape(kb, wb)}"
    pch = chain(ka, "name")
    wx = x + 14 + head_w + 26
    psz = fit_size(pair, pch, 30, x + MW - 14 - wx, min_size=19)
    # draw the two words with their own faces, dot between
    if ka == "Arabic":
        wx += a_draw_left(wx, y + 4, wa, psz, CREAM)
    else:
        wx += draw_runs(wx, y + 10, shape(ka, wa), chain(ka, "name"),
                        psz, CREAM)
    text(wx + 4, y + 10, "·", font(DEJAVU, psz), GOLD_D)
    wx += dr.textlength("·", font=font(DEJAVU, psz)) + 8
    if kb == "Arabic":
        a_draw_left(wx, y + 4, wb, psz, CREAM)
    else:
        draw_runs(wx, y + 10, shape(kb, wb), chain(kb, "name"), psz,
                  CREAM)

# =====================================================================
# FOOTER
# =====================================================================
fy = 3118
foot = [
    "THE 66 OF RECORD: the Familia's sixty-six branches — C(12,2) "
    "pairings of the twelve tongues (Family-66 architecture of record, "
    "lex-stellarrvm-family-66-CORRECTED.json; Coverage Deep Dive A2 "
    "VERIFIED). The twelve are rendered entire; the sixty-six stand "
    "as their matrix. No sixty-sixth tongue is invented.",
    "SEAT NUMBERING: the post's image numbers ENDOWMENT as 01 and "
    "ACCOUNTING as 07 (carousel visual read, 2026-12-08). The audit's "
    "frozen C-38 seating — ENDOWMENT as unnumbered header, 07 garbled "
    "in OCR — is corrected at this coordinate, marked not vanished; "
    "see the ledger.",
    "MASTER PLATE 7680 × 3291 px · 21:9 · 8K UHD · drawn natively at "
    "this size, no upscale · Seal: TVRRIS VERITATIS "
    "(templates/doctrine-logo.png) · 93 — Live, Love, and let "
    "Love, Live.",
]
for line in foot:
    lsz = fit_size(line, [SERIF], 33, 7470, min_size=24)
    lw = width(line, [SERIF], lsz)
    draw_runs((7680 - lw) // 2, fy, line, [SERIF], lsz, DIM)
    fy += 44

MASTER = HERE / "PLATE-66-TONGVES-MASTER-7680x3291.png"
img.save(MASTER)
chat = img.resize((1920, 823), Image.LANCZOS)
chat.save(HERE / "PLATE-66-TONGVES-CHAT.png")
print("master:", MASTER, img.size)
print("uncovered chars during draw:", len(GAPLOG), GAPLOG[:12])
# 93 — Live, Love, and let Love, Live.
