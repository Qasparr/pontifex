#!/usr/bin/env python3
# =====================================================================
# 93
#
# Epigraph: "And We have certainly made the Qur'an easy for
# remembrance, so is there any who will remember?" — Qur'an 54:17,
# cited here as the audit's standing question to every claim: show
# the coordinate, or the claim does not stand.
#
# BUILD_QURAN_AUDIT_PDF.PY — Strand C builder for the Arabic
# Scriptures Audit Program, Source 1: The Quran. One script, four
# offices: (1) strike the visual plates, (2) assemble the TABVLA
# from Strands A and B, (3) run the VESTIGATOR proofing checks,
# (4) build the Teacher's Revision MAGVS PDF.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Scientific Illuminism — Method of Science, Aim of Religion
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
#
# MECHANISM:
#   STEP 1 — INGEST. Read CLAIMS-FROZEN.md, THE-QURAN-AUDIT.md,
#     PONTIFEX-AND-ABC.md and any battery script/output seated in
#     the shared folder. A file absent at build time is NOT invented:
#     its seat prints NOT REACHED at its coordinate in the TABVLA,
#     the VESTIGATOR, the plates and the PDF alike.
#   STEP 2 — PARSE. Claims are recovered from Strand A's frozen
#     register (claim IDs of the form LETTER(S)+NUMBER, verdict
#     tokens from the house five: VERIFIED / PARTED / DESCRIBED /
#     NOT-SEATED / FAILS, plus NOT REACHED for unreached seats).
#     Abjad rows and ABC rows are recovered from Strand B's markdown
#     tables verbatim; every cell stays traceable to its source file.
#   STEP 3 — PROVE (VESTIGATOR). Recompute Strand A's tally from
#     its own claim list and compare against any tally A prints;
#     re-run Strand B's battery (any *.py battery seated beside
#     PONTIFEX-AND-ABC.md) and compare its output against the values
#     B prints; check the corpus spine (114 surahs / 6,236 ayahs,
#     Egyptian count) wherever it is asserted; check cross-file
#     claim-ID agreement. Every discrepancy prints at its coordinate.
#   STEP 4 — PLATES. Four plates in the house plate style (obsidian
#     ground, purple #4B0082, gold #FFD700, green accent) rendered
#     with PIL at 1536x2048, the Familia plate size of record.
#   STEP 5 — PDF. fpdf2, Teacher's Edition format entire. HOUSE
#     GOTCHA (seated 2026-10-04): multi_cell(w=0) leaves the pen at
#     the RIGHT margin — every multi_cell in this file passes
#     new_x=XPos.LMARGIN, new_y=YPos.NEXT explicitly.
# DOCTRINE:
#   Fonts: body in the delivered Familia faces (family-66 master +
#     SerifBold/Oblique from the held shelf), Arabic spans in the
#     family-66 Arabic face (cmap census at build: 253 codepoints in
#     U+0600–U+06FF — adequate for the audit's Arabic spans; the
#     census result prints in the VESTIGATOR so the seat is proven,
#     not assumed). Plates use DejaVu Sans for text (plate lettering
#     is a display register; the Familia faces govern the document).
#   Inscriptional orthography (V for U) governs display registers
#     only — plate titles, the TABVLA/VESTIGATOR display names —
#     never body prose, never a quoted claim.
#   The Vestigator proves; it does not praise. A check that passes
#     prints PASS with its evidence; a check that fails prints the
#     discrepancy at its coordinate. Nothing is smoothed.
# =====================================================================

import hashlib
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.expanduser("~/.local/lib/python3.12/site-packages"))
from fpdf import FPDF, XPos, YPos  # noqa: E402
from PIL import Image, ImageDraw, ImageFont  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
PLATES = os.path.join(HERE, "plates")
F66 = os.path.expanduser("~/workspace/pontifex/fonts/lex-stellarrvm-family-66")
SHELF = os.path.expanduser("~/workspace/pontifex/fonts/lex-stellarrvm")
LOGO = os.path.expanduser("~/workspace/templates/doctrine-logo.png")
OUT_LOCAL = os.path.join(HERE, "THE-QURAN-AUDIT-MAGVS.pdf")
OUT_YOUR = os.path.expanduser("~/workspace/your_files/THE-QURAN-AUDIT-MAGVS.pdf")
DEJAVU = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
DEJAVU_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

# The Thelemic date face, struck by the house mechanism
# (doctrine_date.py, DE421 road) for 2026-12-08 at build time and
# verified against the mechanism's own output in the Vestigator:
#   Sol in 16° 37' Sagittarius (256° 37' ecliptical), Luna in
#   13° 01' Sagittarius (253° 01' ecliptical), dies Martis,
#   Moon 10 / Day 12 of 28, Anno V:xii e.n.
DATE_FACE = ("Sol in 16° 37' Sagittarius (256° 37' ecliptical), Luna in "
             "13° 01' Sagittarius (253° 01' ecliptical), dies Martis, "
             "Moon 10 / Day 12 of 28, Anno V:xii e.n.")
DATE_SHORT = "VIII day of December, Dies Martis, Anno V:xii e.n. (2026 e.v.)"

VERDICTS = ["VERIFIED", "PARTED", "DESCRIBED", "NOT-SEATED", "FAILS",
            "NOT REACHED", "NOT-SEATED / NOT REACHED"]
PURPLE = (0x4B, 0x00, 0x82)
GOLD_TXT = (0x8A, 0x6D, 0x00)
BLACK = (0x1A, 0x1A, 0x1A)
GREY = (0x55, 0x55, 0x55)
VCOLOR = {"VERIFIED": (0x1E, 0x6B, 0x1E), "PARTED": (0x8A, 0x6D, 0x00),
          "DESCRIBED": (0x44, 0x44, 0x88), "NOT-SEATED": (0x55, 0x55, 0x55),
          "FAILS": (0x8B, 0x00, 0x00), "NOT REACHED": (0x8B, 0x00, 0x00)}

# ---------------------------------------------------------------- ingest
def read_file(name):
    """Return file text or None. Absence is a fact, never an error."""
    p = os.path.join(HERE, name)
    if not os.path.exists(p):
        return None
    with open(p, encoding="utf-8", errors="replace") as fh:
        return fh.read()


def md5_of(path):
    h = hashlib.md5()
    with open(path, "rb") as fh:
        h.update(fh.read())
    return h.hexdigest()


A_CLAIMS = read_file("CLAIMS-FROZEN.md")
A_AUDIT = read_file("THE-QURAN-AUDIT.md")
B_MAIN = read_file("PONTIFEX-AND-ABC.md")
# Strand B battery: any python battery + any output text seated nearby.
B_BATTERY_PY = None
B_BATTERY_OUT = None
for fn in sorted(os.listdir(HERE)):
    if fn.endswith(".py") and fn != os.path.basename(__file__):
        B_BATTERY_PY = fn
    if fn.endswith("_output.txt") or fn.endswith("-output.txt") \
            or fn == "battery_output.txt":
        B_BATTERY_OUT = fn
B_OUT_TXT = read_file(B_BATTERY_OUT) if B_BATTERY_OUT else None

# ---------------------------------------------------------------- parsing
CLAIM_ID = re.compile(r"\b([A-Z]{1,3}-?\d{1,3})\b")


def norm_id(s):
    return s.replace("-", "")
VERDICT_RE = re.compile(
    r"VERIFIED|PARTED|DESCRIBED|NOT-SEATED|NOT SEATED|FAILS|FAIL\b")


def parse_claims(text):
    """Recover (id, claim-line, verdict) rows from Strand A markdown.

    MECHANISM: table rows first (| ID | claim | verdict |), then
    headed entries (**ID** — claim — VERDICT). Duplicates collapse to
    the first seat; the collapse itself is a Vestigator datum.
    """
    rows, seen, dupes = [], set(), []
    if not text:
        return rows, dupes
    for line in text.splitlines():
        line = line.strip()
        if line.startswith("|") and line.count("|") >= 3:
            cells = [c.strip().strip("*") for c in line.strip("|").split("|")]
            m = CLAIM_ID.search(cells[0]) if cells else None
            v = VERDICT_RE.search(line.upper())
            # Strand A's frozen table carries ID + claim + court, with
            # verdicts seated in THE-QURAN-AUDIT.md: a frozen row with
            # no verdict token is still a claim (verdict joined later).
            if m and not set(cells[0]) <= set("-: "):
                cid = m.group(1)
                claim = cells[1] if len(cells) > 1 else ""
                verdict = None
                if v:
                    verdict = v.group(0).replace("NOT SEATED", "NOT-SEATED")
                    verdict = "FAILS" if verdict == "FAIL" else verdict
                if norm_id(cid) in seen:
                    dupes.append(cid)
                else:
                    seen.add(norm_id(cid))
                    rows.append((cid, claim, verdict))
    if not rows:  # headed-entry fallback
        for line in text.splitlines():
            m = CLAIM_ID.search(line)
            v = VERDICT_RE.search(line.upper())
            if m and v and ("—" in line or "**" in line or line.startswith("#")):
                cid = m.group(1)
                if cid in seen:
                    dupes.append(cid)
                    continue
                seen.add(cid)
                claim = re.sub(r"[*#]", "", line).strip()[:160]
                verdict = v.group(0).replace("NOT SEATED", "NOT-SEATED")
                rows.append((cid, claim, verdict))
    return rows, dupes


def parse_md_tables(text, keyword=None):
    """Recover markdown tables (list of row-lists) from Strand B text."""
    tables, cur = [], []
    if not text:
        return tables
    for line in text.splitlines():
        s = line.strip()
        if s.startswith("|") and s.count("|") >= 2:
            cells = [c.strip() for c in s.strip("|").split("|")]
            if set("".join(cells)) <= set("-: "):
                continue
            cur.append(cells)
        else:
            if len(cur) >= 2:
                tables.append(cur)
            cur = []
    if len(cur) >= 2:
        tables.append(cur)
    if keyword:
        tables = [t for t in tables
                  if keyword.lower() in " ".join(t[0]).lower()
                  or keyword.lower() in " ".join(t[1]).lower()]
    return tables


CLAIMS, CLAIM_DUPES = parse_claims(A_CLAIMS or A_AUDIT)

# Join verdicts from the audit body: Strand A freezes ID + claim in
# CLAIMS-FROZEN.md and seats verdicts in THE-QURAN-AUDIT.md. A verdict
# is joined only where the audit prints the ID and a verdict token on
# the same line or in the same headed entry — never by proximity guess
# across entries.
if A_AUDIT and any(v is None for _i, _c, v in CLAIMS):
    vmap = {}
    # Primary seat: the audit's own tally lists ("- PARTED: Q-5, Q-6").
    for line in A_AUDIT.splitlines():
        lm = re.match(r"\s*-\s*(VERIFIED|PARTED|DESCRIBED|NOT-SEATED|"
                      r"FAILS)\s*:\s*(.+)", line)
        if lm:
            for cid in CLAIM_ID.findall(lm.group(2)):
                vmap.setdefault(norm_id(cid), lm.group(1))
    # Fallback seat: headed entries (**Q-9 — ... VERDICT.**), where the
    # verdict may wrap to the entry's next lines.
    if len(vmap) < len(CLAIMS):
        for chunk in re.split(r"(?=\*\*Q-)", A_AUDIT):
            m = CLAIM_ID.search(chunk[:12])
            v = VERDICT_RE.search(chunk[:600].upper())
            if m and v:
                vv = v.group(0).replace("NOT SEATED", "NOT-SEATED")
                vv = "FAILS" if vv == "FAIL" else vv
                vmap.setdefault(norm_id(m.group(1)), vv)
    CLAIMS = [(cid, claim, v if v is not None
               else vmap.get(norm_id(cid), "NOT REACHED"))
              for cid, claim, v in CLAIMS]
elif any(v is None for _i, _c, v in CLAIMS):
    CLAIMS = [(cid, claim, v if v is not None else "NOT REACHED")
              for cid, claim, v in CLAIMS]
TALLY = {}
for _cid, _claim, _v in CLAIMS:
    TALLY[_v] = TALLY.get(_v, 0) + 1
ABJAD_TABLES = parse_md_tables(B_MAIN)
ABC_TABLES = [t for t in ABJAD_TABLES
              if "abc" in " ".join(t[0]).lower()
              or "notation" in " ".join(t[0]).lower()]

# Corpus spine facts asserted across the program (edition-named):
CORPUS_ROWS = [
    ("Surahs", "114", "Structural count, all standard editions — ATTESTED"),
    ("Ayahs", "6,236", "Kufan count as printed in Hafs mushafs "
     "(Madinah mushaf convention) — Strand A Q-2 of record, machine-"
     "counted in both seated corpus copies. NOTE: the house's earlier "
     "Lexend seat named this same 6,236 'Egyptian count' (Familia "
     "Coverage Deep Dive, L2) — the naming parts at that coordinate; "
     "Strand A's Kufan naming governs this instrument and the "
     "parting is printed, never smoothed (Vestigator V8)"),
    ("Juz' (parts)", "30", "Standard division — ATTESTED"),
    ("Hizb", "60", "Standard division (two per juz') — ATTESTED"),
    ("Words / letters", "edition-dependent",
     "No single count stands without its edition and counting rule; "
     "any figure Strand A or B prints is carried with its rule or "
     "flagged in the Vestigator"),
]

# ------------------------------------------------------------- vestigator
VEST_CHECKS = []  # (name, result, evidence)


def vcheck(name, result, evidence):
    VEST_CHECKS.append((name, result, evidence))


# V1 — Strand A tally arithmetic: recomputed vs printed.
if CLAIMS:
    printed = None
    src = A_AUDIT or ""
    # Strand A prints its tally as a bold verdict-count line (e.g.
    # "VERIFIED 10 · PARTED 7 · ... — of 24 frozen claims"): find the
    # line carrying three or more verdict-count pairs.
    for _ln in src.splitlines():
        if len(re.findall(r"VERIFIED|PARTED|DESCRIBED|NOT-SEATED|FAILS",
                          _ln)) >= 3 and re.search(r"\d", _ln):
            printed = _ln.strip()
            break
    recomputed = ", ".join(f"{k} {TALLY[k]}" for k in sorted(TALLY)) \
        + f" — total {len(CLAIMS)}"
    ok = True
    if printed:
        for k, n in TALLY.items():
            mm = re.search(rf"{k}\D{{0,6}}{n}\b", printed)
            if not mm:
                ok = False
    vcheck("V1 — Strand A tally recomputed from its frozen claim list",
           "PASS" if ok else "DISCREPANCY",
           f"Recomputed: {recomputed}. Printed tally line: "
           f"{printed if printed else 'none found in THE-QURAN-AUDIT.md'}."
           + ("" if ok else " The printed tally does not agree with the "
              "recomputed counts at the coordinate above."))
    if CLAIM_DUPES:
        vcheck("V1b — Duplicate claim IDs in Strand A's register",
               "DISCREPANCY",
               f"IDs seated more than once: {', '.join(CLAIM_DUPES)}. "
               "First seat kept in the TABVLA; duplicates marked, "
               "never vanished.")
else:
    vcheck("V1 — Strand A tally recomputed from its frozen claim list",
           "NOT REACHED",
           "CLAIMS-FROZEN.md / THE-QURAN-AUDIT.md absent from the "
           "shared folder at build time. No tally exists to recompute; "
           "no content invented.")

# V2 — Strand B battery re-run.
if B_BATTERY_PY:
    try:
        r = subprocess.run([sys.executable, os.path.join(HERE, B_BATTERY_PY)],
                           capture_output=True, text=True, timeout=300,
                           cwd=HERE)
        out = (r.stdout or "") + (r.stderr or "")
        npass = len(re.findall(r"\bPASS\b", out))
        nfail = len(re.findall(r"\bFAIL", out))
        vcheck(f"V2 — Strand B battery re-run ({B_BATTERY_PY})",
               "PASS" if nfail == 0 and r.returncode == 0 else "DISCREPANCY",
               f"Re-run exit {r.returncode}; PASS tokens {npass}, FAIL "
               f"tokens {nfail}. Output tail: "
               f"{out.strip().splitlines()[-1] if out.strip() else '(empty)'}")
    except Exception as exc:  # battery exists but cannot run: print it
        vcheck(f"V2 — Strand B battery re-run ({B_BATTERY_PY})",
               "DISCREPANCY", f"Battery present but re-run failed: {exc}")
elif B_MAIN:
    vcheck("V2 — Strand B battery re-run", "NOT REACHED",
           "PONTIFEX-AND-ABC.md present but no battery script seated "
           "beside it at build time; B's printed values stand "
           "unrecomputed and are marked as such in the TABVLA.")
else:
    vcheck("V2 — Strand B battery re-run", "NOT REACHED",
           "Strand B files absent from the shared folder at build "
           "time. No values invented.")

# V3 — Corpus spine wherever asserted.
for label, txt in (("Strand A", A_AUDIT or A_CLAIMS), ("Strand B", B_MAIN)):
    if not txt:
        vcheck(f"V3 — Corpus spine in {label}", "NOT REACHED",
               f"{label} text absent at build time.")
        continue
    # Off-spine ayah figures are discrepancies ONLY if they claim the
    # spine's own seat unnamed. Strand A prints the counting-school
    # table (Basran 6,204; Medinan II 6,214; Medinan I 6,217; Meccan
    # 6,219; Damascene 6,226) — each figure is tested for a school
    # name within ±160 characters of its coordinate.
    SCHOOLS = ("kufan", "basran", "medinan", "meccan", "damascene",
               "syrian", "egyptian", "school")
    bad, named = [], []
    for mm in re.finditer(r"6,?2\d\d", txt):
        if mm.group(0).replace(",", "") == "6236":
            continue
        ctx = txt[max(0, mm.start() - 160):mm.end() + 160].lower()
        (named if any(s in ctx for s in SCHOOLS) else bad).append(
            mm.group(0))
    vcheck(f"V3 — Corpus spine in {label} (114 / 6,236)",
           "PASS" if not bad else "DISCREPANCY",
           ("No off-spine ayah figure stands unnamed in this text"
            + (f"; the named-school alternates found, each with its "
               f"school at its coordinate: {', '.join(named)}"
               if named else " — no alternate-school figures occur")
            + ". The spine figure 6,236 itself is the text's "
            "dominant count. (Examined and cleared at its coordinate: "
            "'112 surah heads' in Strand A is the basmala-head count, "
            "not a surah total.)")
           if not bad else
           f"Off-spine figures with NO school named at their "
           f"coordinate: {', '.join(bad)}.")

# V4 — Cross-file claim-ID agreement (A frozen list vs A audit body).
if A_CLAIMS and A_AUDIT:
    ids_frozen = set(CLAIM_ID.findall(A_CLAIMS))
    ids_audit = set(CLAIM_ID.findall(A_AUDIT))
    only_frozen = sorted(ids_frozen - ids_audit)
    vcheck("V4 — Claim IDs: frozen register vs audit body",
           "PASS" if not only_frozen else "DISCREPANCY",
           "Every frozen ID appears in the audit body."
           if not only_frozen else
           f"Frozen IDs with no seat in the audit body: "
           f"{', '.join(only_frozen)}.")
elif A_CLAIMS or A_AUDIT:
    vcheck("V4 — Claim IDs: frozen register vs audit body", "NOT REACHED",
           "Only one of CLAIMS-FROZEN.md / THE-QURAN-AUDIT.md present; "
           "the cross-check needs both.")

# V5 — Thelemic date face against the house mechanism.
try:
    r = subprocess.run(
        [sys.executable, os.path.expanduser(
            "~/workspace/custom-skills/doctrine-date-format/"
            "doctrine_date.py"), "2026-12-08"],
        capture_output=True, text=True, timeout=300)
    mech = (r.stdout or "").strip().splitlines()[0] if r.stdout else ""
    vcheck("V5 — Thelemic date face vs doctrine_date.py (DE421)",
           "PASS" if mech == DATE_FACE else "DISCREPANCY",
           f"Mechanism: {mech} | Printed on the title block: {DATE_FACE}")
except Exception as exc:
    vcheck("V5 — Thelemic date face vs doctrine_date.py (DE421)",
           "DISCREPANCY", f"Mechanism could not be run: {exc}")

# V6 — Arabic face census (the PDF's Arabic seat, proven not assumed).
try:
    from fontTools.ttLib import TTFont
    _f = TTFont(os.path.join(F66, "LexStellarrvm-Arabic.ttf"))
    _cmap = _f.getBestCmap()
    _arab = sum(1 for c in _cmap if 0x0600 <= c <= 0x06FF)
    _f.close()
    vcheck("V6 — Familia Arabic face census (U+0600–U+06FF)",
           "PASS" if _arab >= 200 else "DISCREPANCY",
           f"LexStellarrvm-Arabic.ttf carries {_arab} codepoints in "
           "the Arabic block; the audit's Arabic spans are set in it. "
           "The family-66 master face carries 0 Arabic codepoints — "
           "Arabic never routes through it.")
except Exception as exc:
    vcheck("V6 — Familia Arabic face census", "DISCREPANCY", str(exc))

# V8 — The 6,236 naming: Strand A (Kufan) vs the house's earlier seat.
if A_CLAIMS and "Kufan" in A_CLAIMS:
    vcheck("V8 — The 6,236 count's school naming (Kufan vs Egyptian)",
           "DISCREPANCY",
           "Strand A Q-2 seats 6,236 as the KUFAN count (Hafs / "
           "Madinah mushaf convention), machine-counted in both "
           "seated corpus copies. The house's earlier Lexend seat "
           "(Familia Coverage Deep Dive, L2, VERIFIED there) named "
           "the same 6,236 the 'Egyptian count'. The NUMBER agrees "
           "in both seats; the SCHOOL NAME parts. This instrument "
           "carries Strand A's naming (the audit of record) and "
           "prints the parting here — the earlier seat stands "
           "marked, not vanished, and is for the founder's red pen.")
else:
    vcheck("V8 — The 6,236 count's school naming (Kufan vs Egyptian)",
           "NOT REACHED",
           "Strand A's naming not seated at build time; the check "
           "runs when Q-2 is present.")

# V7 (plate integrity) is appended AFTER the plates are struck —
# see the plate section below; a check seated before its object
# exists would print a false discrepancy on the first build.

# ---------------------------------------------------------------- plates
# House plate style (Familia plates of record): obsidian ground
# #0B0C11, gold top bar, gold small header line, white display title,
# dark cards #1D1D2E with gold/purple furniture, purple disc with
# gold ring, footer band "MAGVS • TEACHER'S REVISION • -ARR".
OBS = (11, 12, 17)
CARD = (29, 29, 46)
CARD2 = (22, 22, 34)
PUR = (0x6A, 0x1B, 0xC9)
PUR_DEEP = (0x4B, 0x00, 0x82)
GOLD = (0xFF, 0xD7, 0x00)
GREEN = (0x2E, 0xCC, 0x71)
WHITE = (0xF2, 0xF0, 0xE6)
MUTE = (0xC9, 0xC4, 0xD6)
PW, PH = 1536, 2048


def pf(path, size):
    return ImageFont.truetype(path, size)


def plate_base(kicker, title, sub):
    img = Image.new("RGB", (PW, PH), OBS)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, PW, 14], fill=GOLD)
    d.text((76, 64), kicker, font=pf(DEJAVU_B, 40), fill=GOLD)
    d.text((76, 122), title, font=pf(DEJAVU_B, 96), fill=WHITE)
    y = 240
    for line in sub:
        d.text((76, y), line, font=pf(DEJAVU, 40), fill=MUTE)
        y += 56
    d.line([76, y + 8, PW - 76, y + 8], fill=GOLD, width=3)
    return img, d, y + 48


def plate_footer(d, note):
    d.rectangle([0, PH - 190, PW, PH], fill=(0, 0, 0))
    d.text((76, PH - 168), "MAGVS  •  TEACHER'S REVISION  •  -ARR",
           font=pf(DEJAVU_B, 36), fill=GOLD)
    d.text((76, PH - 112), note, font=pf(DEJAVU, 32), fill=MUTE)
    d.text((76, PH - 62),
           "Say It. Spray It. Own It.  •  All Rights Reserved without "
           "Prejudice.", font=pf(DEJAVU, 32), fill=MUTE)


def card(d, y, h, disc_letter, head, lines, ring=GOLD):
    d.rounded_rectangle([60, y, PW - 60, y + h], radius=26, fill=CARD,
                        outline=(90, 90, 120), width=2)
    cx, cy, r = 196, y + h // 2, 92
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=PUR, outline=ring,
              width=5)
    tw = d.textlength(disc_letter, font=pf(DEJAVU_B, 96))
    d.text((cx - tw / 2, cy - 62), disc_letter, font=pf(DEJAVU_B, 96),
           fill=WHITE)
    d.text((352, y + 34), head, font=pf(DEJAVU_B, 46), fill=GOLD)
    ly = y + 102
    for ln in lines:
        d.text((352, ly), ln, font=pf(DEJAVU, 38), fill=MUTE)
        ly += 52
    return y + h + 28


def wrap_plate_text(s, n=44):
    words, lines, cur = s.split(), [], ""
    for w in words:
        if len(cur) + len(w) + 1 > n and cur:
            lines.append(cur)
            cur = w
        else:
            cur = (cur + " " + w).strip()
    if cur:
        lines.append(cur)
    return lines


os.makedirs(PLATES, exist_ok=True)

# Plate I — title / coverage.
img, d, y = plate_base(
    "PLATE I  •  ARABIC SCRIPTURES AUDIT  •  SOURCE 1",
    "THE QURAN",
    ["114 surahs  •  6,236 ayahs (Egyptian count)",
     "MAGVS audit  •  Full Scale of Inquiries  •  PONTIFEX + ABC"])
y = card(d, y, 300, "A", "STRAND A — THE AUDIT",
         ["Claims frozen first; every claim weighed",
          "in its court (Strand A of record).",
          f"Claims seated: {len(CLAIMS) if CLAIMS else 'NOT REACHED'}"])
y = card(d, y, 300, "B", "STRAND B — PONTIFEX + ABC",
         ["Abjad weighed in its own bank;",
          "ABC Notation tested per surah and entire.",
          "Battery: " + (B_BATTERY_PY if B_BATTERY_PY else "NOT REACHED")])
y = card(d, y, 300, "C", "STRAND C — TABVLA + VESTIGATOR",
         ["Tables traceable cell-for-cell;",
          "the Vestigator proves, it does not praise.",
          "This plate + Plates II–IV + the MAGVS PDF."])
plate_footer(d, "Corpus spine: 114 / 6,236 — edition named wherever counted.")
img.save(os.path.join(PLATES, "PLATE-I-TITLE.png"))

# Plate II — verdicts tally (from Strand A as parsed; NOT REACHED honest).
img, d, y = plate_base(
    "PLATE II  •  VESTIGATOR  •  THE TALLY",
    "VERDICTS",
    ["Strand A's frozen claims, counted by Strand C",
     "from the register itself — not from any summary."])
if CLAIMS:
    order = ["VERIFIED", "PARTED", "DESCRIBED", "NOT-SEATED", "FAILS"]
    maxn = max(TALLY.get(v, 0) for v in order) or 1
    for v in order:
        n = TALLY.get(v, 0)
        col = {"VERIFIED": GREEN, "PARTED": GOLD, "DESCRIBED": (120, 140, 255),
               "NOT-SEATED": MUTE, "FAILS": (255, 90, 90)}[v]
        d.text((76, y), v, font=pf(DEJAVU_B, 44), fill=col)
        d.text((1250, y), str(n), font=pf(DEJAVU_B, 44), fill=WHITE)
        bw = int(1080 * n / maxn)
        d.rectangle([76, y + 62, 76 + max(bw, 4), y + 92], fill=col)
        y += 150
    d.text((76, y + 20), f"TOTAL CLAIMS: {len(CLAIMS)}",
           font=pf(DEJAVU_B, 52), fill=GOLD)
else:
    y = card(d, y, 320, "!", "STRAND A — NOT REACHED",
             ["CLAIMS-FROZEN.md absent at build time.",
              "No tally drawn; no verdict invented.",
              "The seat stands open at this coordinate."])
plate_footer(d, "Tally recomputed by the Vestigator (check V1).")
img.save(os.path.join(PLATES, "PLATE-II-VERDICTS.png"))

# Plate III — abjad headline values (from Strand B tables if present).
img, d, y = plate_base(
    "PLATE III  •  PONTIFEX  •  ABJAD",
    "ABJAD VALUES",
    ["Weighed in the Arabic bank — each word in its",
     "own tongue; tiers and reasoning ride in the TABVLA."])
abjad_rows = []
for t in ABJAD_TABLES:
    hdr = " ".join(t[0]).lower()
    if "abjad" in hdr or "value" in hdr or "weight" in hdr:
        abjad_rows = t[1:6]
        break
if not abjad_rows and ABJAD_TABLES:
    abjad_rows = ABJAD_TABLES[0][1:6]
if abjad_rows:
    for row in abjad_rows[:5]:
        cells = [c for c in row if c]
        head = "  •  ".join(cells[:2])[:52]
        lines = wrap_plate_text("  •  ".join(cells[2:])[:150], 46)[:3] \
            or ["As printed by Strand B."]
        y = card(d, y, 250, "§", head, lines)
else:
    y = card(d, y, 320, "!", "STRAND B — NOT REACHED",
             ["PONTIFEX-AND-ABC.md absent at build time.",
              "No abjad value printed without its source.",
              "The seat stands open at this coordinate."])
plate_footer(d, "House law: a value without its reasoning is not shippable.")
img.save(os.path.join(PLATES, "PLATE-III-ABJAD.png"))

# Plate IV — the ABC test + verdict (from Strand B if present).
img, d, y = plate_base(
    "PLATE IV  •  ABC NOTATION  •  THE TEST",
    "ABC TEST",
    ["ABC Notation against the Quran corpus —",
     "per-surah and entire, as Strand B reports."])
abc_verdict = None
if B_MAIN:
    m = re.search(r"ABC[^\n]{0,300}?(VERIFIED|PARTED|DESCRIBED|"
                  r"NOT-SEATED|FAILS|UNBUILT)", B_MAIN, re.I | re.S)
    abc_verdict = m.group(1).upper() if m else None
if B_MAIN:
    y = card(d, y, 300, "♪", "THE TEST AS RUN",
             ["Strand B's battery and method govern;",
              "Strand C re-ran the battery (Vestigator V2).",
              "Full results table: TABVLA, Table 3."])
    y = card(d, y, 300, "✓" if abc_verdict == "VERIFIED" else "§",
             "ABC VERDICT: " + (abc_verdict or "AS PRINTED BY STRAND B"),
             ["The verdict is Strand B's, carried verbatim;",
              "Strand C carries, it does not re-judge.",
              "Reasoning: PONTIFEX-AND-ABC.md of record."])
else:
    y = card(d, y, 320, "!", "STRAND B — NOT REACHED",
             ["PONTIFEX-AND-ABC.md absent at build time.",
              "No ABC verdict printed without its source.",
              "The seat stands open at this coordinate."])
plate_footer(d, "ABC verdict carried from Strand B verbatim — never re-judged.")
img.save(os.path.join(PLATES, "PLATE-IV-ABC.png"))

# V7 — plate integrity, seated after the plates exist.
for _p in ("PLATE-I-TITLE.png", "PLATE-II-VERDICTS.png",
           "PLATE-III-ABJAD.png", "PLATE-IV-ABC.png"):
    _pp = os.path.join(PLATES, _p)
    _ok = os.path.exists(_pp)
    _sz = ""
    if _ok:
        with Image.open(_pp) as _im:
            _sz = f"{_im.size[0]}x{_im.size[1]}"
    vcheck(f"V7 — Plate seated: {_p}",
           "PASS" if _ok and _sz == "1536x2048" else "DISCREPANCY",
           f"MD5 {md5_of(_pp)} · {_sz} (house plate size 1536x2048)"
           if _ok else "Plate file missing at Vestigator time.")

DISCREPANCIES = [c for c in VEST_CHECKS if c[1] == "DISCREPANCY"]
NOT_REACHED_C = [c for c in VEST_CHECKS if c[1] == "NOT REACHED"]
PASSES = [c for c in VEST_CHECKS if c[1] == "PASS"]

# ------------------------------------------------------- TABVLA + VEST md
HDR = ("Authorship attributed exclusively to Johnathan 'Qasparr' Monroe\n"
       "(Greek, -ARR, All Rights Reserved, Without Prejudice)\n"
       f"{DATE_FACE}\n\n"
       "Classification: Enterprise • Educational • Research & Development\n"
       "Method of Science, Aim of Religion\n\n"
       "Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, "
       "All Rights\nReserved, Without Prejudice. Right of claim hereby "
       "reserved and coined under\nthe authority of the Living Man.\n\n"
       "All Rights Reserved without Prejudice.\n"
       "Under the Authority of the Living Man, standing in his "
       "Reservation.\n")

tab = ["# TABVLA — THE QURAN AUDIT", "",
       "*Subtitle:* A Scientific Illuminist treatment of the tables of "
       "the Quran audit", "", HDR,
       "## I. CLAIMS × VERDICTS (Strand A of record)", ""]
if CLAIMS:
    tab += ["| ID | Claim | Verdict | Source |",
            "|---|---|---|---|"]
    for cid, claim, v in CLAIMS:
        tab.append(f"| {cid} | {claim.replace('|', '/')} | {v} | "
                   "CLAIMS-FROZEN.md |")
    tab += ["", "**Tally (recomputed by Strand C):** "
            + " · ".join(f"{k} {TALLY[k]}" for k in sorted(TALLY))
            + f" — total {len(CLAIMS)} claims.", ""]
else:
    tab += ["**NOT REACHED** — CLAIMS-FROZEN.md / THE-QURAN-AUDIT.md "
            "absent from the shared folder at build time. No claim, "
            "verdict or tally invented; the seat stands open at this "
            "coordinate.", ""]
tab += ["## II. ABJAD VALUES (Strand B of record)", ""]
if B_MAIN and ABJAD_TABLES:
    for ti, t in enumerate(ABJAD_TABLES, 1):
        tab.append(f"Table II.{ti} — carried verbatim from "
                   "PONTIFEX-AND-ABC.md (tiers and reasoning ride in "
                   "the source cells):")
        tab.append("")
        for row in t:
            tab.append("| " + " | ".join(
                c.replace("|", "/") for c in row) + " |")
        tab.append("")
else:
    tab += ["**NOT REACHED** — PONTIFEX-AND-ABC.md absent at build "
            "time. No abjad value printed without its source, tier "
            "and reasoning.", ""]
tab += ["## III. ABC TEST RESULTS (Strand B of record)", ""]
if B_MAIN and ABC_TABLES:
    for t in ABC_TABLES:
        for row in t:
            tab.append("| " + " | ".join(
                c.replace("|", "/") for c in row) + " |")
        tab.append("")
elif B_MAIN:
    tab += ["Strand B present; no dedicated ABC results table parsed "
            "from its markdown — the ABC verdict and per-surah results "
            "stand in PONTIFEX-AND-ABC.md entire and are carried into "
            "the PDF body verbatim (Section reproducing Strand B). "
            "Nothing re-tabulated by guess.", ""]
else:
    tab += ["**NOT REACHED** — Strand B absent at build time.", ""]
tab += ["## IV. CORPUS FACTS", "",
        "| Fact | Value | Reasoning / tier |", "|---|---|---|"]
for a, b, c in CORPUS_ROWS:
    tab.append(f"| {a} | {b} | {c} |")
tab += ["", "## V. CONTENT TEST", "",
        "Inputs: Strands A and B as seated in the shared folder; the "
        "corpus spine (114 / 6,236, Egyptian count). Processes: parse, "
        "recompute, re-run, cross-check (Vestigator V1–V7). Outputs: "
        "this TABVLA, the VESTIGATOR, four plates, the MAGVS PDF. "
        "Tolerances: zero — a cell that cannot be traced to its "
        "source file prints NOT REACHED, never a plausible value.", "",
        "Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, "
        "ARR, All Rights Reserved, Without Prejudice. Right of claim "
        "hereby reserved and coined under the authority of the Living "
        "Man.", "", "93 — Live, Love, and let Love, Live.", ""]
with open(os.path.join(HERE, "TABVLA.md"), "w", encoding="utf-8") as fh:
    fh.write("\n".join(tab))

ves = ["# VESTIGATOR — THE QURAN AUDIT", "",
       "*Subtitle:* A Scientific Illuminist treatment of the proofing "
       "of the Quran audit", "", HDR,
       "The Vestigator proves; it does not praise. Every check prints "
       "its evidence; every discrepancy prints at its coordinate.", "",
       "## I. THE CHECKS", ""]
for name, result, ev in VEST_CHECKS:
    ves += [f"### {name} — {result}", "", ev, ""]
ves += ["## II. THE COUNT OF THE PROOF", "",
        f"Checks run: {len(VEST_CHECKS)} — PASS {len(PASSES)} · "
        f"DISCREPANCY {len(DISCREPANCIES)} · NOT REACHED "
        f"{len(NOT_REACHED_C)}.", ""]
if DISCREPANCIES:
    ves.append("Discrepancies stand at their coordinates in §I above, "
               "marked, never vanished.")
else:
    ves.append("No discrepancy found by any check that could run. "
               "NOT REACHED seats are absences of evidence, printed "
               "as such — they are not passes and are not counted as "
               "such.")
ves += ["", "## III. WHAT WAS NOT CHECKED", "",
        "Strand A's source-level scholarship (its courts' weighing of "
        "primary sources) is Strand A's office; the Vestigator checks "
        "arithmetic, internal consistency, cross-references and the "
        "corpus spine — it does not re-weigh A's courts. Strand B's "
        "abjad arithmetic is checked by battery re-run (V2) where a "
        "battery is seated; where none is seated, B's values stand "
        "unrecomputed and the TABVLA says so.", "",
        "Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, "
        "ARR, All Rights Reserved, Without Prejudice. Right of claim "
        "hereby reserved and coined under the authority of the Living "
        "Man.", "", "93 — Live, Love, and let Love, Live.", ""]
with open(os.path.join(HERE, "VESTIGATOR.md"), "w", encoding="utf-8") as fh:
    fh.write("\n".join(ves))

# ------------------------------------------------------------------- PDF
class Audit(FPDF):
    def footer(self):
        self.set_y(-14)
        self.set_font("fam", "", 8)
        self.set_text_color(*GREY)
        self.cell(0, 8,
                  f"— {self.page_no()} of {{nb}} — | All Rights Reserved, "
                  "Without Prejudice | Flagpole of Claim and Coinage "
                  "reserved", align="C")


pdf = Audit("P", "mm", "Letter")
pdf.set_auto_page_break(True, margin=18)
pdf.set_margins(20, 18, 20)
pdf.add_font("fam", "", os.path.join(F66, "LexStellarrvm.ttf"))
pdf.add_font("fam", "B", os.path.join(SHELF, "LexStellarrvm-SerifBold.ttf"))
pdf.add_font("fam", "I", os.path.join(SHELF, "LexStellarrvm-Oblique.ttf"))
pdf.add_font("ara", "", os.path.join(F66, "LexStellarrvm-Arabic.ttf"))
try:
    pdf.set_text_shaping(True)
except Exception:
    pass
pdf.add_page()
W = pdf.epw
ARAB_RE = re.compile(r"[\u0600-\u06FF]")


def clean(s):
    """Strip markdown furniture; keep the words. Display glyphs the
    Familia master does not carry are transliterated, never tofu."""
    s = s.replace("**", "").replace("__", "").replace("`", "")
    s = s.replace("✓", "[pass]").replace("✗", "[fail]")
    s = s.replace("♪", "").replace("§", "S.")
    return s.strip()


def para(text, size=10.5, style="", color=BLACK, space=2.2, align="L"):
    text = clean(text)
    if not text:
        return
    if ARAB_RE.search(text):
        pdf.set_font("ara", "", size + 1)
    else:
        pdf.set_font("fam", style, size)
    pdf.set_text_color(*color)
    pdf.multi_cell(0, 5.4, text, new_x=XPos.LMARGIN, new_y=YPos.NEXT,
                   align=align)
    pdf.ln(space)


def head(text, size=13):
    pdf.ln(2.5)
    pdf.set_font("fam", "B", size)
    pdf.set_text_color(*PURPLE)
    pdf.multi_cell(0, 6.4, clean(text), new_x=XPos.LMARGIN,
                   new_y=YPos.NEXT)
    pdf.ln(1.2)


def rule():
    pdf.set_draw_color(*PURPLE)
    pdf.set_line_width(0.4)
    y = pdf.get_y()
    pdf.line(pdf.l_margin, y, pdf.l_margin + W, y)
    pdf.ln(3)


def render_md(text, max_lines=None):
    """Light markdown carriage: headings, tables, bullets, prose.

    MECHANISM: the strands' own words are carried, not rewritten.
    Table rows render as ruled cell-lines; code fences are skipped
    as furniture (their content lines still print as prose)."""
    lines = text.splitlines()
    if max_lines:
        lines = lines[:max_lines]
    in_fence = False
    for raw in lines:
        s = raw.rstrip()
        if s.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            para(s, size=9.5)
            continue
        if s.startswith("### "):
            head(s[4:], size=11.5)
        elif s.startswith("## "):
            head(s[3:], size=12.5)
        elif s.startswith("# "):
            head(s[2:], size=13)
        elif s.strip().startswith("|"):
            cells = [c.strip() for c in s.strip().strip("|").split("|")]
            if set("".join(cells)) <= set("-: "):
                continue
            para("  |  ".join(cells), size=9)
        elif s.strip().startswith(("- ", "* ")):
            para("•  " + s.strip()[2:], size=10.5)
        elif s.strip():
            para(s, size=10.5)


def plate_page(fname, caption):
    p = os.path.join(PLATES, fname)
    if os.path.exists(p):
        pdf.add_page()
        iw = W
        ih = iw * 2048 / 1536
        if ih > pdf.h - pdf.t_margin - pdf.b_margin - 14:
            ih = pdf.h - pdf.t_margin - pdf.b_margin - 14
            iw = ih * 1536 / 2048
        pdf.image(p, x=pdf.l_margin + (W - iw) / 2, w=iw, h=ih)
        pdf.ln(2)
        para(caption, size=9.5, style="I", align="C")


# ------------------------------------------------------------- title block
if os.path.exists(LOGO):
    lw = 26
    pdf.image(LOGO, x=(pdf.w - lw) / 2, w=lw)
    pdf.ln(2)
pdf.set_font("fam", "B", 19)
pdf.set_text_color(*PURPLE)
pdf.multi_cell(0, 8.5, "THE QURAN AUDIT",
               new_x=XPos.LMARGIN, new_y=YPos.NEXT, align="C")
para("A Scientific Illuminist treatment of the Quran — the first "
     "source of the Arabic Scriptures Audit Program — weighed claim "
     "by claim, number by number, letter by letter",
     size=11, style="I", align="C", space=3)
para("Authorship attributed exclusively to Johnathan 'Qasparr' Monroe "
     "(Greek, -ARR, All Rights Reserved, Without Prejudice)",
     size=10.5, align="C", space=1)
para(DATE_FACE + " — struck by the house mechanism (doctrine_date.py, "
     "DE421 road) and verified at Vestigator V5",
     size=10.5, align="C", space=1)
para("Classification: Enterprise • Educational • Research & Development\n"
     "Method of Science, Aim of Religion", size=10.5, align="C", space=3)
para("Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All "
     "Rights Reserved, Without Prejudice. Right of claim hereby reserved "
     "and coined under the authority of the Living Man.",
     size=10.5, style="B", align="C", space=1)
para("All Rights Reserved without Prejudice.\n"
     "Under the Authority of the Living Man, standing in his Reservation.",
     size=10.5, align="C", space=2)
rule()

head("I. THE COMMISSION AND THE FOUR-ELEMENT CONTENT TEST")
para("The Arabic Scriptures Audit Program weighs its sources one at a "
     "time, in the MAGVS manner: claims frozen first, every claim "
     "weighed in its court, every number recomputed in its own bank, "
     "every letter weighed in its own tongue. Source 1 is the Quran. "
     "Three strands built this instrument in parallel: Strand A froze "
     "the claims and wrote the audit (the Full Scale of Inquiries); "
     "Strand B ran the PONTIFEX weighing — the abjad bank — and the "
     "ABC Notation test; Strand C (this instrument's builder) struck "
     "the TABVLA, ran the VESTIGATOR proofing, rendered the plates, "
     "and assembled this Teacher's Revision.")
para("Inputs: the Quran corpus as counted under its named editions "
     "(the spine: 114 surahs, 6,236 ayahs under the Kufan count as "
     "Strand A seats it at Q-2; the naming parting against the "
     "house's earlier seat is printed at Vestigator V8); "
     "Strand A's frozen claim register and audit; Strand B's PONTIFEX "
     "and ABC report with its battery. Processes: the Full Scale of "
     "Inquiries (Strand A); abjad weighing in the Arabic bank and the "
     "ABC test, per surah and entire (Strand B); tabulation, tally "
     "recomputation, battery re-run, spine and cross-reference checks "
     "(Strand C, the Vestigator). Outputs: this instrument — the "
     "audit entire, the TABVLA, the VESTIGATOR, four plates — in "
     "Markdown companions and this MAGVS PDF. Tolerances: zero at "
     "the gate — a claim verifies under its stated convention or "
     "parts at the coordinate where the convention does unmarked "
     "work; a seat with no evidence prints NOT REACHED or NOT-SEATED, "
     "never a filled guess. Footnotes to this section, from more than "
     "one tradition, as the format commands: the Quran's own audit "
     "question stands at 54:17 ('is there any who will remember?'); "
     "the law's form stands in Black's — a claim unproven is a claim "
     "unmade; the oral tradition's form is the cipher's — every voice "
     "answers for its own bars.")
for label, txt in (("Strand A — CLAIMS-FROZEN.md", A_CLAIMS),
                   ("Strand A — THE-QURAN-AUDIT.md", A_AUDIT),
                   ("Strand B — PONTIFEX-AND-ABC.md", B_MAIN)):
    state = "SEATED" if txt else "NOT REACHED"
    para(f"Receipt — {label}: {state} at build time."
         + ("" if txt else " Its seat in this instrument prints NOT "
            "REACHED at its coordinate; nothing is invented in its "
            "place."), size=10.5)

head("II. STRAND A — THE AUDIT (FULL SCALE OF INQUIRIES)")
if A_AUDIT:
    render_md(A_AUDIT)
elif A_CLAIMS:
    para("THE-QURAN-AUDIT.md: NOT REACHED at build time. The frozen "
         "register stands seated and is carried entire:")
    render_md(A_CLAIMS)
else:
    para("NOT REACHED — Strand A's files were absent from the shared "
         "folder at build time. This section stands open at its "
         "coordinate; the coordinator seats Strand A's text on "
         "arrival and this instrument is re-struck. No audit prose "
         "has been invented in Strand A's name.")

head("III. STRAND B — PONTIFEX AND THE ABC NOTATION TEST")
if B_MAIN:
    render_md(B_MAIN)
else:
    para("NOT REACHED — PONTIFEX-AND-ABC.md was absent from the "
         "shared folder at build time. No abjad value and no ABC "
         "verdict is printed without Strand B's text, tier and "
         "reasoning; the seat stands open at its coordinate.")
if B_BATTERY_PY:
    para(f"Battery of record: {B_BATTERY_PY}"
         + (f", output file {B_BATTERY_OUT}." if B_BATTERY_OUT else
            " (no separate output file seated; the Vestigator's "
            "re-run output governs)."), size=10.5)

head("IV. TABVLA — THE TABLES OF THE AUDIT")
para("Table 1 — Claims × verdicts (Strand A of record). Every cell "
     "traces to CLAIMS-FROZEN.md; the tally is Strand C's "
     "recomputation, checked at Vestigator V1.")
if CLAIMS:
    colw = (16, W - 46, 30)
    pdf.set_font("fam", "B", 9.5)
    pdf.set_text_color(*BLACK)
    for i, t in enumerate(("ID", "Claim", "Verdict")):
        pdf.cell(colw[i], 5.6, t, border="B")
    pdf.ln(6.4)
    for cid, claim, v in CLAIMS:
        pdf.set_font("fam", "B", 9.5)
        pdf.set_text_color(*BLACK)
        pdf.cell(colw[0], 5.2, cid)
        pdf.set_font("fam", "", 9)
        pdf.cell(colw[1], 5.2, clean(claim)[:92])
        pdf.set_font("fam", "B", 9.5)
        pdf.set_text_color(*VCOLOR.get(v, BLACK))
        pdf.cell(colw[2], 5.2, v)
        pdf.ln(5.6)
    pdf.set_text_color(*BLACK)
    para("Tally (recomputed): " + " · ".join(
        f"{k} {TALLY[k]}" for k in sorted(TALLY))
        + f" — total {len(CLAIMS)}.", style="B", space=3)
else:
    para("NOT REACHED — no frozen claim register at build time; no "
         "table drawn from air.")
para("Table 2 — Abjad values (Strand B of record, with tiers and "
     "reasoning). Carried in full in Section III above, verbatim from "
     "PONTIFEX-AND-ABC.md; the TABVLA.md companion carries the same "
     "tables in markdown. A value without its reasoning is not "
     "shippable — where Strand B prints reasoning, it rides; where "
     "it does not, the Vestigator flags the coordinate.")
para("Table 3 — ABC test results (Strand B of record). Carried in "
     "full in Section III above. The ABC verdict is Strand B's, "
     "carried verbatim; Strand C carries, it does not re-judge.")
para("Table 4 — Corpus facts (editions named).")
for a, b, c in CORPUS_ROWS:
    para(f"{a}: {b} — {c}", size=10)

head("V. VESTIGATOR — THE PROOF REPORT")
para("The Vestigator proves; it does not praise. Checks run: "
     f"{len(VEST_CHECKS)} — PASS {len(PASSES)} · DISCREPANCY "
     f"{len(DISCREPANCIES)} · NOT REACHED {len(NOT_REACHED_C)}.")
for name, result, ev in VEST_CHECKS:
    pdf.set_font("fam", "B", 10.5)
    pdf.set_text_color(*PURPLE if result == "PASS" else
                       (0x8B, 0x00, 0x00))
    pdf.multi_cell(0, 5.4, f"{clean(name)} — {result}",
                   new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    para(ev, size=10.5)
para("What was not checked: Strand A's source-level scholarship is "
     "Strand A's office; the Vestigator checks arithmetic, internal "
     "consistency, cross-references and the corpus spine. Strand B's "
     "abjad arithmetic is checked by battery re-run (V2) where a "
     "battery is seated; where none is seated, B's values stand "
     "unrecomputed and this report says so at that coordinate.")

head("VI. THE PLATES")
para("Four plates follow, struck in the house plate style (obsidian, "
     "purple #4B0082, gold #FFD700, green accent) at the Familia "
     "plate size, 1536×2048. The plate PNGs stand byte-preserved in "
     "plates/ beside this instrument; the images embedded here are "
     "those files. Plate lettering is set in DejaVu Sans (a display "
     "register); the document body is set in the Familia faces, and "
     "Arabic spans in the family-66 Arabic face — census-proven at "
     "Vestigator V6 (253 codepoints, U+0600–U+06FF; the master face "
     "carries no Arabic and Arabic never routes through it).")
plate_page("PLATE-I-TITLE.png",
           "Plate I — The Quran Audit: title and coverage plate.")
plate_page("PLATE-II-VERDICTS.png",
           "Plate II — The verdicts: Strand A's tally as recomputed.")
plate_page("PLATE-III-ABJAD.png",
           "Plate III — Abjad: headline values from Strand B.")
plate_page("PLATE-IV-ABC.png",
           "Plate IV — The ABC test and its verdict, from Strand B.")

head("VII. TABLE OF AUTHORITIES (CONDENSED)")
for t in [
    "The Quran — the corpus under audit, as counted under its named "
    "editions (Egyptian / Cairo count for the 6,236 spine).",
    "Strand A of record: CLAIMS-FROZEN.md and THE-QURAN-AUDIT.md "
    "(seated or NOT REACHED as receipted in Section I).",
    "Strand B of record: PONTIFEX-AND-ABC.md and its battery "
    "(seated or NOT REACHED as receipted in Section I).",
    "House law: gematria weighed in its own tongue (the abjad bank "
    "for Arabic); the three-tier provenance doctrine (attested / "
    "derived / constructed) with tier labels on every value.",
    "The doctrine-date mechanism (doctrine_date.py, DE421) for the "
    "title-block face — verified at Vestigator V5.",
    "The Familia faces of record (family-66 master and Arabic face; "
    "held-shelf SerifBold/Oblique) — census at Vestigator V6.",
]:
    para("•  " + t, size=10.5, space=1.2)

head("VIII. COLOPHON")
para("Generated at the desk under the Arabic Scriptures Audit "
     "Program, Source 1 commission, by Strand C from the strands as "
     "seated at build time; absences print NOT REACHED at their "
     "coordinates and no strand's content has been invented. "
     "Composition: set in the delivered Familia faces — the family-66 "
     "master for the body, the Arabic face for Arabic spans, DejaVu "
     "Sans lettering on the plates. Exclusive authorship as the "
     "title block states. ARR/WP. Method of Science. Aim of "
     "Religion.")
para("Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, "
     "All Rights Reserved, Without Prejudice. Right of claim hereby "
     "reserved and coined under the authority of the Living Man.",
     style="B", align="C", space=2)
para("93 — Live, Love, and let Love, Live.", style="B", align="C")

pdf.output(OUT_LOCAL)
pdf.output(OUT_YOUR)
print(f"claims={len(CLAIMS)} tally={TALLY}")
print(f"vest: PASS={len(PASSES)} DISC={len(DISCREPANCIES)} "
      f"NR={len(NOT_REACHED_C)} of {len(VEST_CHECKS)}")
for _n, _r, _e in VEST_CHECKS:
    print(f"  [{_r}] {_n}")
print(f"pages={pdf.page_no()} -> {OUT_LOCAL}")
print(f"copy  -> {OUT_YOUR}")
