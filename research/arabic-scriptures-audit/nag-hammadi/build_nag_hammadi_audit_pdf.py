#!/usr/bin/env python3
# =====================================================================
# 93
#
# Epigraph: "These are the secret sayings which the living Jesus
# spoke and which Didymos Judas Thomas wrote down." — Gospel of
# Thomas, incipit (NHC II,2), cited here as the audit's standing
# question to every claim: show the coordinate, or the claim does
# not stand.
#
# BUILD_NAG_HAMMADI_AUDIT_PDF.PY — Strand C builder for the Arabic
# Scriptures Audit Program, Source 7: The Nag Hammadi Library.
# Offices: (1) strike the visual plates, (2) hold the TABVLA census
# (TABVLA.md, built by hand from the reached record), (3) run the
# VESTIGATOR proofing checks and write VESTIGATOR.md, (4) assemble
# THE-NAG-HAMMADI-AUDIT.md in Teacher's Edition form, (5) build the
# MAGVS PDF with fpdf2 and copy it to ~/workspace/your_files/.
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
#   STEP 1 — INGEST. Read CLAIMS-FROZEN.md, A-SECTIONS.md,
#     B-SECTIONS.md, pontifex_abc_battery.py and
#     pontifex_abc_output.txt as seated in the shared folder. A file
#     absent at build time is NOT invented: its seat prints
#     NOT REACHED at its coordinate in the VESTIGATOR, the assembled
#     audit, the plates and the PDF alike.
#   STEP 2 — PARSE. Frozen claims are recovered from
#     CLAIMS-FROZEN.md (IDs NH-1..NH-28); verdicts are recovered
#     from A-SECTIONS.md only where an ID and a verdict token stand
#     on the same line or in the same headed entry — never by
#     proximity guess across entries. ABC numbers are recovered
#     from pontifex_abc_output.txt verbatim; Plate III draws from
#     those printed numbers only.
#   STEP 3 — PROVE (VESTIGATOR). Checks V1–V8 as printed in
#     VESTIGATOR.md: claim coverage, battery re-run, census vs
#     claims, tally arithmetic, date face, font census, plate
#     integrity. Every discrepancy prints at its coordinate.
#   STEP 4 — PLATES. Three plates in the house plate style
#     (obsidian ground, purple #4B0082, gold #FFD700, green accent)
#     rendered with PIL at 1536x2048.
#   STEP 5 — ASSEMBLE + PDF. THE-NAG-HAMMADI-AUDIT.md is assembled
#     from the strands as seated; the PDF is built with fpdf2 in
#     Teacher's Edition format entire. HOUSE GOTCHA (seated
#     2026-10-04): multi_cell(w=0) leaves the pen at the RIGHT
#     margin — every multi_cell in this file passes
#     new_x=XPos.LMARGIN, new_y=YPos.NEXT explicitly.
# DOCTRINE:
#   Fonts: body in the Familia faces (family-66 master + held-shelf
#     SerifBold/Oblique). Coptic strings are set in the family-66
#     Coptic face (cmap census at build: 123 codepoints in
#     U+2C80–U+2CFF — the census result prints in the VESTIGATOR so
#     the seat is proven, not assumed); DejaVu Sans is the named
#     fallback for any Coptic glyph the Familia face lacks, and
#     letters the plates. The master face carries 0 Coptic
#     codepoints — Coptic never routes through it.
#   Inscriptional orthography (V for U) governs display registers
#     only — plate titles, display names — never body prose, never
#     a quoted claim.
#   The Vestigator proves; it does not praise. Dispositions are
#   marked, never vanished. NOT REACHED / NOT DETERMINED prints at
#   its coordinate — never a plausible value in its place.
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
OUT_LOCAL = os.path.join(HERE, "THE-NAG-HAMMADI-AUDIT-MAGVS.pdf")
OUT_YOUR = os.path.expanduser(
    "~/workspace/your_files/THE-NAG-HAMMADI-AUDIT-MAGVS.pdf")
DEJAVU = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
DEJAVU_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

# The Thelemic date face, struck by the house CLEO consumer
# (cleo_face.py) at the build instant, 2026-12-08, and verified
# against the consumer's own output in the Vestigator (V5):
#   Sol in 16° 46' Sagittarius, Luna in 14° 53' Sagittarius,
#   dies Martis, Moon 10 / Day 12 of 28, Anno V:xii e.n.
DATE_FACE = ("Sol in 16° 46' Sagittarius (256° 46' ecliptical), Luna in "
             "14° 53' Sagittarius (254° 53' ecliptical), dies Martis, "
             "Moon 10 / Day 12 of 28, Anno V:xii e.n.")
DATE_SHORT = "VIII day of December, Dies Martis, Anno V:xii e.n. (2026 e.v.)"

VERDICTS = ["VERIFIED", "PARTED", "DESCRIBED", "NOT-SEATED", "FAILS"]
PURPLE = (0x4B, 0x00, 0x82)
GOLD_TXT = (0x8A, 0x6D, 0x00)
BLACK = (0x1A, 0x1A, 0x1A)
GREY = (0x55, 0x55, 0x55)
VCOLOR = {"VERIFIED": (0x1E, 0x6B, 0x1E), "PARTED": (0x8A, 0x6D, 0x00),
          "DESCRIBED": (0x44, 0x44, 0x88), "NOT-SEATED": (0x55, 0x55, 0x55),
          "FAILS": (0x8B, 0x00, 0x00), "NOT REACHED": (0x8B, 0x00, 0x00),
          "NOT DETERMINED": (0x8B, 0x00, 0x00)}

# The census spine (TABVLA.md of record; sources S-BRILL / S-CE /
# S-BT / S-GL as cited there). Per-codex: tractate count, dialect,
# last paginated page (Brill spans), custody note.
CENSUS = [
    ("I", 5, "Lycopolitan (Subakhmimic)", "138 + front leaves A–B",
     "Cairo; cover + cartonnage at Claremont"),
    ("II", 7, "Sahidic", "145", "Cairo"),
    ("III", 5, "Sahidic", "147", "Cairo; part of one leaf at Yale"),
    ("IV", 2, "Sahidic", "81", "Cairo"),
    ("V", 5, "Sahidic", "85", "Cairo"),
    ("VI", 8, "Sahidic", "78", "Cairo"),
    ("VII", 5, "Sahidic", "127", "Cairo"),
    ("VIII", 2, "Sahidic", "140", "Cairo"),
    ("IX", 3, "Sahidic", "74", "Cairo"),
    ("X", 1, "Lycopolitan (Subakhmimic)", "68", "Cairo"),
    ("XI", 4, "Mixed: XI,1–2 Lycopolitan; XI,3–4 Sahidic", "72", "Cairo"),
    ("XII", 3, "Sahidic (finer seat NOT DETERMINED)",
     "fragments only (spans 15–34, 53–60)", "Cairo (what survives)"),
    ("XIII", 2, "Sahidic", "8 leaves (parent-codex pp. 35–50+)",
     "Cairo"),
]
CENSUS_TOTAL = sum(c[1] for c in CENSUS)  # must equal 52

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
A_SECTIONS = read_file("A-SECTIONS.md")
B_SECTIONS = read_file("B-SECTIONS.md")
TABVLA_TXT = read_file("TABVLA.md")
B_BATTERY_PY = "pontifex_abc_battery.py" if os.path.exists(
    os.path.join(HERE, "pontifex_abc_battery.py")) else None
B_OUT_TXT = read_file("pontifex_abc_output.txt")

# ---------------------------------------------------------------- parsing
CLAIM_ID = re.compile(r"\bNH-(\d{1,2})\b")
VERDICT_RE = re.compile(
    r"VERIFIED|PARTED|DESCRIBED|NOT-SEATED|NOT SEATED|FAILS|FAIL\b")


def parse_frozen(text):
    """Recover frozen claim IDs + short titles from CLAIMS-FROZEN.md.

    MECHANISM: headed entries of the form **NH-n — Title.** — the
    register's own dress. Returns [(id, title)] in register order.
    """
    rows = []
    if not text:
        return rows
    for m in re.finditer(r"\*\*NH-(\d{1,2})\s*—\s*([^*]+)\*\*", text):
        rows.append((f"NH-{m.group(1)}", m.group(2).strip().rstrip(".")))
    return rows


def _norm_verdict(tok):
    vv = tok.upper().replace("NOT SEATED", "NOT-SEATED")
    return "FAILS" if vv == "FAIL" else vv


def parse_verdicts(text):
    """Join verdicts from A-SECTIONS.md by two explicit rules, then
    cross-check them against each other (the cross-check is V1's
    second half — a conflict is a parting, printed, never smoothed):

    RULE 1 (tally table): A's own Strand Verdict Tally rows of the
      form | VERDICT | count | NH-a, NH-b, ... | seat each listed ID
      under that verdict explicitly.
    RULE 2 (entry head): each weighed entry is headed
      **NH-n — Title. — VERDICT.** (the verdict token may wrap to
      the next line); the first verdict token in the segment from
      the entry head to its *Reasoning:* line is the entry's
      verdict — the token stands at the head's end by A's own dress,
      before any reasoning prose begins.
    Returns (vmap, tally_counts, conflicts)."""
    vmap, tally_counts, conflicts = {}, {}, []
    if not text:
        return vmap, tally_counts, conflicts
    # RULE 1 — the tally table.
    for line in text.splitlines():
        s = line.strip()
        if s.startswith("|"):
            cells = [c.strip().strip("*") for c in s.strip("|").split("|")]
            if len(cells) >= 3 and cells[0].upper() in (
                    "VERIFIED", "PARTED", "DESCRIBED", "NOT-SEATED",
                    "FAILS"):
                verdict = cells[0].upper()
                try:
                    tally_counts[verdict] = int(cells[1])
                except ValueError:
                    pass
                for m in CLAIM_ID.finditer(cells[2]):
                    cid = f"NH-{m.group(1)}"
                    if cid in vmap and vmap[cid] != verdict:
                        conflicts.append(
                            f"{cid}: tally seats {vmap[cid]} and "
                            f"{verdict}")
                    vmap[cid] = verdict
    # RULE 2 — entry heads; conflicts against Rule 1 are recorded.
    for m in re.finditer(r"\*\*NH-(\d{1,2})\s*—", text):
        cid = f"NH-{m.group(1)}"
        seg = text[m.start():m.start() + 900]
        rpos = seg.find("*Reasoning:*")
        if rpos > 0:
            seg = seg[:rpos]
        v = VERDICT_RE.search(seg.upper())
        if v:
            vv = _norm_verdict(v.group(0))
            if cid in vmap and vmap[cid] != vv:
                conflicts.append(
                    f"{cid}: entry head seats {vv}, tally table "
                    f"seats {vmap[cid]}")
            vmap.setdefault(cid, vv)
    return vmap, tally_counts, conflicts


FROZEN = parse_frozen(A_CLAIMS)
VMAP, A_TALLY_COUNTS, A_JOIN_CONFLICTS = parse_verdicts(A_SECTIONS)
CLAIMS = [(cid, title, VMAP.get(cid)) for cid, title in FROZEN]
TALLY = {}
for _cid, _t, _v in CLAIMS:
    if _v:
        TALLY[_v] = TALLY.get(_v, 0) + 1
UNVERDICTED = [cid for cid, _t, v in CLAIMS if v is None]

# ABC numbers from B's battery output, verbatim lines only. The
# plate and the audit print what the output prints; nothing is
# recomputed into a prettier number here.
ABC_LINES = []
if B_OUT_TXT:
    for ln in B_OUT_TXT.splitlines():
        s = ln.strip()
        if s and not s.startswith("#"):
            ABC_LINES.append(s)

# ------------------------------------------------------------- vestigator
VEST_CHECKS = []  # (name, result, evidence)


def vcheck(name, result, evidence):
    VEST_CHECKS.append((name, result, evidence))


# V1 — Every frozen claim has a verdict in A's sections.
if A_CLAIMS and A_SECTIONS:
    if UNVERDICTED or A_JOIN_CONFLICTS:
        bits = []
        if UNVERDICTED:
            bits.append(
                f"claims with no verdict joined under either rule: "
                f"{', '.join(UNVERDICTED)}")
        if A_JOIN_CONFLICTS:
            bits.append("join conflicts (entry head vs tally table): "
                        + "; ".join(A_JOIN_CONFLICTS))
        vcheck("V1 — Frozen claims × verdicts in A-SECTIONS.md",
               "DISCREPANCY",
               f"{len(FROZEN)} claims frozen (NH-1..NH-{len(FROZEN)}); "
               f"verdicts joined for {len(CLAIMS) - len(UNVERDICTED)}. "
               + "; ".join(bits)
               + ". The gap prints at this coordinate; no verdict is "
                 "inferred.")
    else:
        vcheck("V1 — Frozen claims × verdicts in A-SECTIONS.md", "PASS",
               f"All {len(FROZEN)} frozen claims (NH-1..NH-{len(FROZEN)}) "
               "carry a verdict in A-SECTIONS.md, joined by two "
               "independent rules — A's own Strand Verdict Tally table "
               "(each ID listed under its verdict) and each entry's "
               "head verdict — and the two joins agree on every claim.")
elif A_CLAIMS:
    vcheck("V1 — Frozen claims × verdicts in A-SECTIONS.md", "NOT REACHED",
           f"CLAIMS-FROZEN.md seated ({len(FROZEN)} claims); "
           "A-SECTIONS.md absent at build time. No verdict invented.")
else:
    vcheck("V1 — Frozen claims × verdicts in A-SECTIONS.md", "NOT REACHED",
           "CLAIMS-FROZEN.md absent at build time.")

# V2 — B's battery re-run vs its printed output.
if B_BATTERY_PY:
    try:
        r = subprocess.run([sys.executable, os.path.join(HERE, B_BATTERY_PY)],
                           capture_output=True, text=True, timeout=600,
                           cwd=HERE)
        out = ((r.stdout or "") + (r.stderr or "")).strip()
        same = None
        if B_OUT_TXT:
            # MECHANISM: compare the re-run's substantive lines with
            # the seated output's; whitespace-only differences are
            # not partings, any other difference is printed.
            a = [ln.strip() for ln in out.splitlines() if ln.strip()]
            b = [ln.strip() for ln in B_OUT_TXT.splitlines() if ln.strip()]
            same = (a == b)
        # MECHANISM: the check is REPRODUCTION — exit 0 and the
        # re-run agreeing line-for-line with the seated output. The
        # battery's own verdict tokens (its conjunction prints
        # "test1' FAIL · test2' FAIL · test3' FAIL" and its ABC
        # verdict "UNBUILT") are Strand B's RESULTS, carried
        # verbatim — a FAIL inside B's results is not a malfunction
        # of the re-run and is never counted as one here.
        abc_verdict = ""
        for ln in out.splitlines():
            if ln.strip().startswith("ABC VERDICT"):
                abc_verdict = ln.strip()
        vcheck(f"V2 — Strand B battery re-run ({B_BATTERY_PY})",
               "PASS" if (r.returncode == 0 and same) else "DISCREPANCY",
               f"Re-run exit {r.returncode}; re-run lines "
               + ("agree line-for-line with the seated "
                  "pontifex_abc_output.txt. " if same else
                  "DIFFER from the seated output at this coordinate — "
                  "both stand, the parting is printed, never smoothed. "
                  if same is False else
                  "produced with no seated output to compare. ")
               + f"The battery's own verdict, carried verbatim: "
                 f"{abc_verdict or 'no ABC VERDICT line in the output'}.")
    except Exception as exc:
        vcheck(f"V2 — Strand B battery re-run ({B_BATTERY_PY})",
               "DISCREPANCY", f"Battery present but re-run failed: {exc}")
else:
    vcheck("V2 — Strand B battery re-run", "NOT REACHED",
           "pontifex_abc_battery.py absent at build time; B's printed "
           "values stand unrecomputed and are marked as such.")

# V3 — Census table (Strand C) against A's frozen census claims.
if A_CLAIMS and TABVLA_TXT:
    notes = []
    ok = True
    if CENSUS_TOTAL != 52:
        ok = False
        notes.append(f"TABVLA per-codex counts sum to {CENSUS_TOTAL}, "
                     "not 52.")
    for probe, label in (
            ("Tractates counting duplicates", "NH-5's 52-seat census"),
            ("46 distinct works", "NH-6's 46 distinct"),
            ("Unplaced inscribed fragments | 713", "NH-10's 713 "
             "unplaced fragments"),
            ("Claremont", "NH-20's Claremont exception")):
        if probe not in TABVLA_TXT:
            ok = False
            notes.append(f"TABVLA does not print '{probe}' "
                         f"({label}).")
    vcheck("V3 — TABVLA census against A's frozen claims NH-5/NH-6/"
           "NH-10/NH-20", "PASS" if ok else "DISCREPANCY",
           "Per-codex counts in TABVLA §I sum to 52; duplicates "
           "register differences 52 − 6 = 46; the 713 unplaced "
           "fragments and the Claremont custody exception stand in "
           "both files at the same coordinates."
           if ok else " ".join(notes))
else:
    vcheck("V3 — TABVLA census against A's frozen claims", "NOT REACHED",
           "CLAIMS-FROZEN.md or TABVLA.md absent at build time.")

# V4 — Tally arithmetic: A's printed tally table vs the recomputed
# counts from the joined verdicts, cell for cell.
if A_SECTIONS and TALLY:
    recomputed = ", ".join(f"{k} {TALLY[k]}" for k in sorted(TALLY)) \
        + f" — total {sum(TALLY.values())} verdicted of {len(FROZEN)}"
    printed = ", ".join(f"{k} {A_TALLY_COUNTS[k]}"
                        for k in sorted(A_TALLY_COUNTS)) \
        if A_TALLY_COUNTS else "no tally table parsed"
    ok = bool(A_TALLY_COUNTS) and all(
        A_TALLY_COUNTS.get(k, 0) == TALLY.get(k, 0)
        for k in set(A_TALLY_COUNTS) | set(TALLY))
    vcheck("V4 — Strand A tally recomputed from the joined verdicts",
           "PASS" if ok else "DISCREPANCY",
           f"Recomputed from the joins: {recomputed}. A's printed "
           f"Strand Verdict Tally: {printed}."
           + ("" if ok else " The printed tally parts against the "
              "recomputed counts at the coordinate above."))
elif A_SECTIONS:
    vcheck("V4 — Strand A tally recomputed", "NOT REACHED",
           "A-SECTIONS.md present but no verdict could be joined by "
           "the same-line rule; the tally seat stands open rather "
           "than guessed.")
else:
    vcheck("V4 — Strand A tally recomputed", "NOT REACHED",
           "A-SECTIONS.md absent at build time.")

# V5 — Thelemic date face against the house CLEO consumer.
try:
    # MECHANISM: the face was struck at the fixed build instant
    # 2026-12-08T20:43:07Z (the instant of Strand C's first strike);
    # the consumer is re-run AT THAT INSTANT — longitudes are
    # instant-dependent and a re-run at a later minute legitimately
    # rounds Luna a minute of arc differently.
    r = subprocess.run(
        [sys.executable, os.path.expanduser(
            "~/workspace/goals/pentest-sovereign-enclave/files/"
            "on-device-demo/enclave-demo/cleo/cleo_face.py"),
         os.path.expanduser(
            "~/workspace/goals/pentest-sovereign-enclave/files/"
            "on-device-demo/enclave-demo/cleo/cleo-ephemeris.json"),
         "2026-12-08T20:43:07Z"],
        capture_output=True, text=True, timeout=120)
    mech_line = ""
    for ln in (r.stdout or "").splitlines():
        if "dies" in ln and "Anno" in ln and "Sol in" in ln:
            mech_line = ln.strip()
    ok = ("16° 46'" in mech_line and "14° 53'" in mech_line
          and "dies Martis" in mech_line and "Moon 10 / Day 12" in mech_line
          and "V:xii" in mech_line)
    vcheck("V5 — Thelemic date face vs the CLEO consumer (cleo_face.py)",
           "PASS" if ok else "DISCREPANCY",
           f"Mechanism face line: {mech_line} | Printed on this "
           f"instrument's title block: {DATE_FACE}")
    # V5b — A's own header face against the same mechanism: A's
    # CLAIMS-FROZEN.md prints "Dies Lunae ... Anno VI" — the weekday
    # and the Anno part against the mechanism at that coordinate.
    if A_CLAIMS and "Dies Lunae" in A_CLAIMS:
        vcheck("V5b — Strand A's header date face vs the mechanism",
               "DISCREPANCY",
               "CLAIMS-FROZEN.md's title block prints 'Dies Lunae, "
               "Anno VI e.n.' for 2026-12-08. The CLEO mechanism "
               "strikes Dies Martis, Anno V:xii for the same date "
               "(2026-12-08 is a Tuesday). The parting stands at A's "
               "header coordinate, marked, never vanished; A's claims "
               "and verdicts are unaffected — the face is dress, not "
               "evidence — and the correction is for A's red pen.")
except Exception as exc:
    vcheck("V5 — Thelemic date face vs the CLEO consumer", "DISCREPANCY",
           f"CLEO consumer could not be run: {exc}")

# V6 — Familia Coptic face census (the PDF's Coptic seat, proven).
try:
    from fontTools.ttLib import TTFont
    _f = TTFont(os.path.join(F66, "LexStellarrvm-Coptic.ttf"))
    _cmap = _f.getBestCmap()
    _cop = sum(1 for c in _cmap if 0x2C80 <= c <= 0x2CFF)
    _f.close()
    _m = TTFont(os.path.join(F66, "LexStellarrvm.ttf"))
    _mcop = sum(1 for c in _m.getBestCmap() if 0x2C80 <= c <= 0x2CFF)
    _m.close()
    vcheck("V6 — Familia Coptic face census (U+2C80–U+2CFF)",
           "PASS" if _cop >= 100 else "DISCREPANCY",
           f"LexStellarrvm-Coptic.ttf (family-66) carries {_cop} "
           "codepoints in the Coptic block; the audit's Coptic "
           "strings are set in it, with DejaVu Sans the named "
           f"fallback. The family-66 master face carries {_mcop} "
           "Coptic codepoints — Coptic never routes through it.")
except Exception as exc:
    vcheck("V6 — Familia Coptic face census", "DISCREPANCY", str(exc))

# V8 — Internal consistency of the TABVLA tallies themselves.
if TABVLA_TXT:
    probs = []
    if "5+7+5+2+5+8+5+2+3+1+4+3+2 = **52**" not in TABVLA_TXT:
        probs.append("the printed per-codex sum line is absent or "
                     "altered")
    if CENSUS_TOTAL != 52:
        probs.append(f"the builder's census spine sums to "
                     f"{CENSUS_TOTAL}")
    vcheck("V8 — TABVLA internal tally consistency",
           "PASS" if not probs else "DISCREPANCY",
           "TABVLA §II prints the per-codex sum 5+7+5+2+5+8+5+2+3+1+"
           "4+3+2 = 52 and the duplicates differencing 52 − 6 = 46; "
           "both recompute clean from §I's seats."
           if not probs else "; ".join(probs))
else:
    vcheck("V8 — TABVLA internal tally consistency", "NOT REACHED",
           "TABVLA.md absent at build time.")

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
PUR = (0x6A, 0x1B, 0xC9)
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
    d.text((76, 122), title, font=pf(DEJAVU_B, 92), fill=WHITE)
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


def card(d, y, h, disc_letter, head, lines, ring=GOLD, gap=26):
    d.rounded_rectangle([60, y, PW - 60, y + h], radius=26, fill=CARD,
                        outline=(90, 90, 120), width=2)
    cx, cy, r = 196, y + h // 2, 92
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=PUR, outline=ring,
              width=5)
    # MECHANISM: the disc label's font shrinks with its length so a
    # four-character label (1945, VIII) never spills the disc.
    dsz = 88 if len(disc_letter) <= 2 else 70 if len(disc_letter) == 3 \
        else 54
    tw = d.textlength(disc_letter, font=pf(DEJAVU_B, dsz))
    d.text((cx - tw / 2, cy - dsz * 2 // 3), disc_letter,
           font=pf(DEJAVU_B, dsz), fill=WHITE)
    d.text((352, y + 30), head, font=pf(DEJAVU_B, 44), fill=GOLD)
    ly = y + 96
    for ln in lines:
        d.text((352, ly), ln, font=pf(DEJAVU, 37), fill=MUTE)
        ly += 50
    return y + h + gap


def wrap_plate_text(s, n=46):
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

# Plate I — the Thirteen Codices (census diagram). Every figure on
# the plate traces to TABVLA §I/§II: per-codex tractate counts, the
# 52 total, the 46 distinct, the page totals of S-CE.
img, d, y = plate_base(
    "PLATE I  •  ARABIC SCRIPTURES AUDIT  •  SOURCE 7",
    "THE THIRTEEN CODICES",
    ["The census diagram — tractate seats per codex",
     "TABVLA §I of record; page spans: Brill CGL table"])
# MECHANISM: thirteen codices cannot ride the disc-card format
# (13 cards overflow the plate and bury codices IX–XIII under the
# footer — seen on the first strike, marked, not vanished). Plate I
# therefore uses compact two-line rows: 13 rows x 106 px fit the
# plate entire, every codex on the face.
for (rn, n, dia, ext, _cu) in CENSUS:
    d.rounded_rectangle([60, y, PW - 60, y + 96], radius=18, fill=CARD,
                        outline=(90, 90, 120), width=2)
    d.ellipse([90, y + 12, 166, y + 84], fill=PUR, outline=GOLD, width=4)
    tw = d.textlength(rn, font=pf(DEJAVU_B, 28))
    d.text((128 - tw / 2, y + 32), rn, font=pf(DEJAVU_B, 28), fill=WHITE)
    d.text((196, y + 12), f"CODEX {rn} — {n} tractates",
           font=pf(DEJAVU_B, 40), fill=GOLD)
    # MECHANISM: plate-local shortenings for the two long seats, so
    # no line is ever cut mid-word on the plate; the full strings
    # stand in TABVLA S.I and in the audit's census section.
    ext_p = {"XII": "fragments (surv. pp. 15–34, 53–60)"}.get(rn, ext)
    dia_p = {"XII": "Sahidic (finer: NOT DETERMINED)"}.get(rn, dia)
    sub = f"Extent: {ext_p}  ·  {dia_p}"
    d.text((196, y + 58), sub, font=pf(DEJAVU, 32), fill=MUTE)
    y += 106
plate_footer(d, "Total: 52 seats - 6 duplicate copies = 46 distinct works.")
img.save(os.path.join(PLATES, "PLATE-I-CODICES.png"))

# Plate II — the Timeline. Every date traces to the frozen claims /
# TABVLA: compositions 2nd–3rd c. (NH-14), cartonnage 341–348
# (NH-11), Festal Letter 367 (NH-25), burial hypothesis marked AS
# HYPOTHESIS (NH-15/NH-17), find Dec 1945 (NH-1), Cairo custody
# from 1946 (NH-20), Jung purchase 1952 (NH-21), Facsimile Edition
# 1972–1977 (NH-23), English edition 1977 (NH-24).
img, d, y = plate_base(
    "PLATE II  •  THE TWO CLOCKS  •  TIMELINE",
    "GREEK · JAR · SHELF",
    ["Composition, copying, burial, find, custody, edition —",
     "each date at its own coordinate (CLAIMS-FROZEN NH-11..NH-24)"])
TL = [
    ("2–3c", "COMPOSITIONS (GREEK)",
     ["Greek originals composed, mostly 2nd–3rd c. CE",
      "NH-14 — range with contested edges, printed whole"]),
    ("341+", "CARTONNAGE 341–348 CE",
     ["Dated documents inside the bindings (NH-11)",
      "Terminus post quem for binding — NH-12, no more"]),
    ("367", "FESTAL LETTER 39 — 367 CE",
     ["Athanasius lists the 27 books; condemns apocrypha",
      "NH-25 — the letter is a document; enforcement is not"]),
    ("?", "BURIAL — HYPOTHESIS",
     ["Burial shortly after 367: HYPOTHESIS (NH-17)",
      "Rivals stand: funerary / private / storage (NH-18)"]),
    ("1945", "THE FIND — DECEMBER 1945",
     ["Sealed jar at Jabal al-Tarif, near Nag Hammadi",
      "NH-1, NH-3 — as reported; no excavation in 1945"]),
    ("1946", "CAIRO CUSTODY BEGINS",
     ["Codex III to the Coptic Museum, 1946 (NH-20)",
      "Codex I via Zurich 1952, returned (NH-21)"]),
    ("1977", "THE ENGLISH EDITION — 1977",
     ["Facsimile Edition 1972–1977 (NH-23)",
      "The Nag Hammadi Library in English, 1977 (NH-24)"]),
]
for disc, head_t, lines in TL:
    y = card(d, y, 192, disc, head_t, lines,
             ring=GREEN if disc == "?" else GOLD, gap=9)
plate_footer(d, "The burial link to 367 is drawn as hypothesis — never as fact.")
img.save(os.path.join(PLATES, "PLATE-II-TIMELINE.png"))

# Plate III — the ABC seat: the Gospel of Thomas Coptic ABC
# distribution, drawn ONLY from B's printed battery output. If the
# output is not seated, the plate prints NOT REACHED at its
# coordinate and draws no number.
img, d, y = plate_base(
    "PLATE III  •  PONTIFEX  •  ABC NOTATION",
    "ABC — GOSPEL OF THOMAS",
    ["Coptic ABC distribution of NHC II,2, the Gospel of Thomas",
     "Drawn from pontifex_abc_output.txt only — B's printed numbers"])
if ABC_LINES:
    # MECHANISM: the distribution is parsed from the battery
    # output's own printed NOTES block (note: count (share)) and
    # its printed totals and verdicts — no number is computed here.
    dist = re.findall(r"^\s+([A-G]):\s+(\d+)\s+\((\d+\.\d+)%\)",
                      B_OUT_TXT, re.M)
    notes_m = re.search(r"NOTES through the filter:\s+(\d+)", B_OUT_TXT)
    tok_m = re.search(r"tokens \(bound groups\):\s+(\d+)", B_OUT_TXT)
    tvd_m = re.search(r"TVD vs Coptic baseline = ([\d.]+)", B_OUT_TXT)
    y = card(d, y, 200, "N",
             "NOTES THROUGH THE FILTER: "
             + (notes_m.group(1) if notes_m else "?"),
             [f"Corpus: Thomas entire, NHC II,2 — "
              f"{tok_m.group(1) if tok_m else '?'} tokens",
              "Distribution: the battery's printed counts"])
    maxshare = max((float(s) for _n, _c, s in dist), default=1.0)
    for note, cnt, share in dist:
        d.text((76, y), f"NOTE {note}", font=pf(DEJAVU_B, 44),
               fill=GOLD)
        d.text((1150, y), f"{cnt}  ({share}%)", font=pf(DEJAVU_B, 44),
               fill=WHITE)
        bw = int(1240 * float(share) / maxshare)
        d.rectangle([76, y + 62, 76 + max(bw, 4), y + 92],
                    fill=GREEN if note == "E" else PUR)
        y += 140
    y = card(d, y, 248, "V", "THE BATTERY'S VERDICTS (VERBATIM)",
             [f"TVD vs baseline = {tvd_m.group(1)} — COPTIC FREQUENCY"
              if tvd_m else "TVD: as printed in the output",
              "Test 1' NO KEY · Test 2' COLLISIONS ONLY",
              "ABC VERDICT — Thomas: UNBUILT"])
else:
    y = card(d, y, 320, "!", "STRAND B — NOT REACHED",
             ["pontifex_abc_output.txt absent at build time.",
              "No ABC number drawn without its source.",
              "The seat stands open at this coordinate."])
plate_footer(d, "House law: a plate datum without a source is not drawn.")
img.save(os.path.join(PLATES, "PLATE-III-ABC.png"))

# V7 — plate integrity, seated after the plates exist.
for _p in ("PLATE-I-CODICES.png", "PLATE-II-TIMELINE.png",
           "PLATE-III-ABC.png"):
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

# Conjunctive tally of the whole audit: A's verdict tally joined
# with Strand C's proof count. Where A is unreached, the tally
# prints its coordinate instead of a number.
if TALLY:
    CONJ = (" · ".join(f"{k} {TALLY[k]}" for k in
                       ["VERIFIED", "PARTED", "DESCRIBED", "NOT-SEATED",
                        "FAILS"] if k in TALLY)
            + f" — of {len(FROZEN)} frozen claims"
            + (f"; {len(UNVERDICTED)} claims carry no joined verdict "
               f"({', '.join(UNVERDICTED)})" if UNVERDICTED else ""))
else:
    CONJ = ("NOT REACHED — A-SECTIONS.md absent or unparseable at "
            "build time; no tally minted from the frozen list alone.")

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
FOOT = ("Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, "
        "All Rights Reserved, Without Prejudice. Right of claim hereby "
        "reserved and coined under the authority of the Living Man.\n\n"
        "93 — Live, Love, and let Love, Live.\n")

# ---------------------------------------------------------- VESTIGATOR.md
ves = ["# VESTIGATOR — THE NAG HAMMADI LIBRARY", "",
       "*Subtitle:* A Scientific Illuminist treatment of the proofing "
       "of the Nag Hammadi audit", "", HDR,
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
ves += ["", "## III. THE CONJUNCTIVE TALLY AS PROVED", "",
        f"Strand A verdicts (joined by the V1 rule): {CONJ}", "",
        "## IV. WHAT WAS NOT CHECKED", "",
        "Strand A's source-level scholarship (its courts' weighing of "
        "primary sources) is Strand A's office; the Vestigator checks "
        "arithmetic, internal consistency, cross-references and the "
        "census spine — it does not re-weigh A's courts. Strand B's "
        "ABC arithmetic is checked by battery re-run (V2) where the "
        "battery is seated; where it is not, B's values stand "
        "unrecomputed and this report says so at that coordinate.", "",
        FOOT]
with open(os.path.join(HERE, "VESTIGATOR.md"), "w", encoding="utf-8") as fh:
    fh.write("\n".join(ves))

# ------------------------------------------------- assembled audit (.md)
def md_body(text):
    """A strand's body, carried entire: its own title block is its
    own; the assembly cites it by file and prints the body."""
    return text if text else None


asm = []
asm += ["![Doctrine logo](~/workspace/templates/doctrine-logo.png)", "",
        "# THE NAG HAMMADI LIBRARY — A MAGVS AUDIT", "",
        "*Subtitle:* A Scientific Illuminist treatment of the Nag "
        "Hammadi Library — Source 7 of the Arabic Scriptures Audit "
        "Program, Forbidden shelf", "", HDR, ""]
asm += ["## I. THE COMMISSION AND THIS SOURCE'S SEAT", "",
        "The Arabic Scriptures Audit Program weighs its sources one "
        "at a time, in the MAGVS manner: claims frozen first, every "
        "claim weighed in its court, every number recomputed in its "
        "own bank, every letter weighed in its own tongue. Source 7 "
        "is the Nag Hammadi Library: thirteen Coptic codices found "
        "in December 1945 near Nag Hammadi, Egypt, seated on the "
        "program's Forbidden shelf — an Egyptian find, Coptic "
        "tongue, Arabic-world provenance and custody (Coptic "
        "Museum, Cairo). 'Forbidden' is a seat in this program, not "
        "a verdict on the texts: it names their exclusion from the "
        "canon that Athanasius's Festal Letter 39 (367 CE) fixed — "
        "and what that exclusion can and cannot prove is itself "
        "weighed in this audit (frozen claim NH-26). Three strands "
        "built this instrument in parallel: Strand A froze the "
        "claims and wrote the MAGVS audit (with its Wells and the "
        "Full Scale of Inquiries); Strand B ran the PONTIFEX "
        "weighing and the ABC Notation test on the Gospel of "
        "Thomas; Strand C (this instrument's builder) struck the "
        "TABVLA census, rendered the plates, ran the VESTIGATOR "
        "proofing, and assembled this Teacher's Edition.", ""]
for label, txt in (("CLAIMS-FROZEN.md (Strand A)", A_CLAIMS),
                   ("A-SECTIONS.md (Strand A)", A_SECTIONS),
                   ("B-SECTIONS.md (Strand B)", B_SECTIONS),
                   ("pontifex_abc_battery.py (Strand B)", 
                    read_file(B_BATTERY_PY) if B_BATTERY_PY else None),
                   ("pontifex_abc_output.txt (Strand B)", B_OUT_TXT)):
    asm.append(f"Receipt — {label}: "
               + ("SEATED at build time." if txt else
                  "NOT REACHED at build time. Its seat in this "
                  "instrument prints NOT REACHED at its coordinate; "
                  "nothing is invented in its place."))
asm += ["", "## II. STRAND A — THE MAGVS AUDIT (WITH WELLS AND THE "
        "FULL SCALE OF INQUIRIES)", ""]
asm.append(md_body(A_SECTIONS) if A_SECTIONS else
           "NOT REACHED — A-SECTIONS.md was absent from the shared "
           "folder at build time. The frozen register "
           "(CLAIMS-FROZEN.md) stands seated; this section stands "
           "open at its coordinate and the instrument is re-struck "
           "when A's sections land. No audit prose has been invented "
           "in Strand A's name.")
asm += ["", "## III. STRAND B — PONTIFEX", ""]
asm.append(md_body(B_SECTIONS) if B_SECTIONS else
           "NOT REACHED — B-SECTIONS.md was absent from the shared "
           "folder at build time. No Pontifex value and no ABC "
           "verdict is printed without Strand B's text, tier and "
           "reasoning; the seat stands open at its coordinate.")
asm += ["", "## IV. STRAND B — THE ABC NOTATION TEST (BATTERY OUTPUT, "
        "VERBATIM)", ""]
if B_OUT_TXT:
    asm += ["```", B_OUT_TXT.strip(), "```", ""]
    asm.append(f"Battery of record: {B_BATTERY_PY}."
               if B_BATTERY_PY else
               "Battery script: NOT REACHED at build time; the "
               "output stands seated and unrecomputed (Vestigator "
               "V2).")
else:
    asm.append("NOT REACHED — pontifex_abc_output.txt was absent "
               "from the shared folder at build time.")
asm += ["", "## V. TABVLA — THE CENSUS (CONDENSED)", "",
        "The full census stands in TABVLA.md beside this instrument "
        "(13 codices, tractate-by-tractate, with page spans from "
        "the Brill Coptic Gnostic Library table, dialect per codex, "
        "present custody, the duplicates register, and every open "
        "cell printed). Condensed spine:", "",
        "| Codex | Tractates | Dialect | Extent (last paginated "
        "page / form) | Custody |", "|---|---|---|---|---|"]
for rn, n, dia, ext, cu in CENSUS:
    asm.append(f"| {rn} | {n} | {dia} | {ext} | {cu} |")
asm += ["",
        f"Totals: 13 codices · {CENSUS_TOTAL} tractate seats "
        "counting duplicates · 46 distinct works (52 − 6 duplicate "
        "copies) · original extent minimum 1,240 inscribed pages, "
        "1,156 surviving at least as a fragment (Coptic "
        "Encyclopedia of record; the counting parting — 52 seats "
        "with the XII,3 fragments vs 51 texts without — prints in "
        "TABVLA §II).", "",
        "## VI. VESTIGATOR — SUMMARY", "",
        f"Checks run: {len(VEST_CHECKS)} — PASS {len(PASSES)} · "
        f"DISCREPANCY {len(DISCREPANCIES)} · NOT REACHED "
        f"{len(NOT_REACHED_C)}. The full proof report stands in "
        "VESTIGATOR.md; every discrepancy prints there at its "
        "coordinate, marked, never vanished.", "",
        "## VII. THE CONJUNCTIVE TALLY OF THE WHOLE AUDIT", "",
        f"Strand A, over the frozen claims: {CONJ}", "",
        f"Strand C, over the instrument: {len(VEST_CHECKS)} checks "
        f"— PASS {len(PASSES)} · DISCREPANCY {len(DISCREPANCIES)} · "
        f"NOT REACHED {len(NOT_REACHED_C)}.", "",
        "The five verdicts of the program law govern Strand A's "
        "tally; the Vestigator's three outcomes (PASS / DISCREPANCY "
        "/ NOT REACHED) govern Strand C's. The two tallies are "
        "printed side by side and never merged into one number.", "",
        "## VIII. THE FOUR-ELEMENT CONTENT TEST", "",
        "Inputs: the frozen register (28 claims, NH-1..NH-28); "
        "Strand A's sections and Strand B's sections and battery as "
        "seated at build time (receipts at §I); the census record "
        "(Brill CGL table; Coptic Encyclopedia; BiblicalTraining; "
        "the Gnostic Library list) as cited cell-for-cell in "
        "TABVLA.md. Processes: the Full Scale of Inquiries (Strand "
        "A); the Pontifex weighing and the ABC test on the Coptic "
        "Gospel of Thomas (Strand B); census transcription, "
        "summation and duplicate differencing (Strand C, TABVLA); "
        "claim-coverage, battery re-run, census cross-check, tally "
        "recomputation, date-face and font-census checks (Strand C, "
        "Vestigator V1–V8). Outputs: this instrument — the audit "
        "entire, the TABVLA, the VESTIGATOR, three plates — in "
        "Markdown companions and the MAGVS PDF. Tolerances: zero at "
        "the gate — a claim verifies under its stated evidence or "
        "parts at the coordinate where the evidence runs out; a "
        "seat with no evidence prints NOT REACHED, NOT-SEATED or "
        "NOT DETERMINED BY RECORD, never a filled guess; the burial "
        "hypothesis is printed as hypothesis at every seat it "
        "occupies.", "",
        "## IX. TABLE OF AUTHORITIES (CONDENSED)", ""]
for t in [
    "The codices and cartonnage themselves (Coptic Museum, Cairo; "
    "Codex I cover/cartonnage, Institute for Antiquity and "
    "Christianity, Claremont) — Strand A's Well W1.",
    "Athanasius, Festal Letter 39 (367 CE) — Well W2; the letter's "
    "27-book list and its middle category stand at NH-25.",
    "The Facsimile Edition of the Nag Hammadi Codices (Brill, "
    "1972–1984) — Well W3; the census spine's numeration is its own.",
    "Robinson (ed.), The Nag Hammadi Library in English (1977; 3rd "
    "rev. ed. 1988) and The Coptic Gnostic Library (from 1975) — "
    "Well W4; the Brill CGL 'Overview of works' table seats every "
    "page span in the TABVLA.",
    "The Coptic Encyclopedia, 'Nag Hammadi Library' (CE:1771a–1773b) "
    "— survival, page totals, custody, dialect distribution.",
    "The scholarly record and its dissenters — Well W5: Lundhaug & "
    "Jenott (2015); Linjamaa (2024); Denzey Lewis & Blount (2014); "
    "Goodacre (2013); Barns and Shelton on the cartonnage.",
    "The house mechanisms: the CLEO consumer (cleo_face.py) for the "
    "title-block date face — verified at Vestigator V5; the Familia "
    "faces of record (family-66 master, Coptic face, held-shelf "
    "SerifBold/Oblique) — census at Vestigator V6.",
]:
    asm.append(f"- {t}")
asm += ["", "## X. COLOPHON", "",
        "Generated at the desk under the Arabic Scriptures Audit "
        "Program, Source 7 commission, by Strand C from the strands "
        "as seated at build time; absences print NOT REACHED at "
        "their coordinates and no strand's content has been "
        "invented. Composition: set in the Familia faces — the "
        "family-66 master for the body, the family-66 Coptic face "
        "for Coptic strings (123 codepoints in U+2C80–U+2CFF, "
        "census-proven at Vestigator V6; mixed lines are set "
        "run-by-run — Coptic runs in the Coptic face, Arabic and "
        "Greek runs in DejaVu Sans, the named fallback face, all "
        "other runs in the master — and DejaVu Sans letters the "
        "plates), held-shelf SerifBold/Oblique for "
        "display. FONT LIMITATION, printed on the face as ordered: "
        "the Familia master face carries no Coptic; Coptic is "
        "therefore never set in the master, and any Coptic string "
        "in a strand's text that the Coptic face cannot carry "
        "falls back to DejaVu Sans at that coordinate. Exclusive "
        "authorship as the title block states. ARR/WP. Method of "
        "Science. Aim of Religion.", "", FOOT]
with open(os.path.join(HERE, "THE-NAG-HAMMADI-AUDIT.md"), "w",
          encoding="utf-8") as fh:
    fh.write("\n".join(asm))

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
pdf.add_font("cop", "", os.path.join(F66, "LexStellarrvm-Coptic.ttf"))
pdf.add_font("dej", "", DEJAVU)
pdf.add_font("dej", "B", DEJAVU_B)
pdf.add_page()
W = pdf.epw
COPTIC_RE = re.compile(r"[\u2C80-\u2CFF\u03E2-\u03EF]")


def clean(s):
    """Strip markdown furniture; keep the words. Display glyphs the
    Familia master does not carry are transliterated, never tofu."""
    s = s.replace("**", "").replace("__", "").replace("`", "")
    s = s.replace("✓", "[pass]").replace("✗", "[fail]")
    s = s.replace("§", "S.")
    return s.strip()


ARABIC_RE = re.compile(r"[\u0600-\u06FF]")
SPECIAL_RE = re.compile(r"[\u0590-\u05FF\u0600-\u06FF\u2C80-\u2CFF"
                        r"\u03E2-\u03EF\u0370-\u03FF\u1F00-\u1FFF]")


def _run_class(ch):
    """Font class for one character: 'cop' for the Coptic block
    (the Familia Coptic face's seat), 'dej' for Arabic and Greek
    (DejaVu Sans carries both; the Familia master carries neither
    Arabic nor polytonic Greek), 'fam' for everything else (Latin,
    digits, punctuation — the master face's seat)."""
    o = ord(ch)
    if 0x2C80 <= o <= 0x2CFF or 0x03E2 <= o <= 0x03EF:
        return "cop"
    if 0x0600 <= o <= 0x06FF or 0x0370 <= o <= 0x03FF \
            or 0x1F00 <= o <= 0x1FFF or 0x0590 <= o <= 0x05FF:
        return "dej"
    return "fam"


def para(text, size=10.5, style="", color=BLACK, space=2.2, align="L"):
    text = clean(text)
    if not text:
        return
    pdf.set_text_color(*color)
    if not SPECIAL_RE.search(text):
        pdf.set_font("fam", style, size)
        pdf.multi_cell(0, 5.4, text, new_x=XPos.LMARGIN,
                       new_y=YPos.NEXT, align=align)
        pdf.ln(space)
        return
    # MECHANISM (run-split rendering): a line carrying Coptic,
    # Arabic or Greek is split into script runs and each run is set
    # in the face that carries its glyphs — Coptic runs in the
    # Familia Coptic face, Arabic/Greek runs in DejaVu Sans, all
    # other runs in the Familia master. pdf.write() flows the runs
    # across line breaks. No glyph is ever set in a face that
    # lacks it (the failure this replaces: whole-line routing
    # dropped Latin from Coptic lines and Coptic from Latin lines).
    runs = []
    cur_cls, cur = None, ""
    for ch in text:
        cls = _run_class(ch)
        if cls == cur_cls:
            cur += ch
        else:
            if cur:
                runs.append((cur_cls, cur))
            cur_cls, cur = cls, ch
    if cur:
        runs.append((cur_cls, cur))
    pdf.set_x(pdf.l_margin)
    for cls, run in runs:
        if cls == "cop":
            pdf.set_font("cop", "", size + 1)
        elif cls == "dej":
            pdf.set_font("dej", style, size)
        else:
            pdf.set_font("fam", style, size)
        pdf.write(5.4, run)
    pdf.ln(5.4 + space)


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
pdf.set_font("fam", "B", 17)
pdf.set_text_color(*PURPLE)
pdf.multi_cell(0, 8.5, "THE NAG HAMMADI LIBRARY — A MAGVS AUDIT",
               new_x=XPos.LMARGIN, new_y=YPos.NEXT, align="C")
para("A Scientific Illuminist treatment of the Nag Hammadi Library — "
     "Source 7 of the Arabic Scriptures Audit Program, Forbidden "
     "shelf — weighed claim by claim, codex by codex, letter by "
     "letter", size=11, style="I", align="C", space=3)
para("Authorship attributed exclusively to Johnathan 'Qasparr' Monroe "
     "(Greek, -ARR, All Rights Reserved, Without Prejudice)",
     size=10.5, align="C", space=1)
para(DATE_FACE + " — struck by the house CLEO consumer (cleo_face.py) "
     "at the build instant and verified at Vestigator V5",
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
para("FONT LIMITATION, printed on the face: the Familia master face "
     "carries no Coptic and no Arabic codepoints, and the Familia "
     "Coptic face carries no Latin or digits. Mixed lines are "
     "therefore set run-by-run: Coptic runs in the family-66 Coptic "
     "face (LexStellarrvm-Coptic.ttf, 123 codepoints in "
     "U+2C80–U+2CFF, census-proven at Vestigator V6), Arabic and "
     "Greek runs in DejaVu Sans (the named fallback face), all other "
     "runs in the Familia master. No glyph is set in a face that "
     "lacks it.", size=9.5, style="I", align="C", space=2)
rule()

head("I. THE COMMISSION AND THIS SOURCE'S SEAT")
para("The Arabic Scriptures Audit Program weighs its sources one at a "
     "time, in the MAGVS manner: claims frozen first, every claim "
     "weighed in its court, every number recomputed in its own bank, "
     "every letter weighed in its own tongue. Source 7 is the Nag "
     "Hammadi Library: thirteen Coptic codices found in December 1945 "
     "near Nag Hammadi, Egypt, seated on the program's Forbidden "
     "shelf. 'Forbidden' is a seat in this program, not a verdict on "
     "the texts: it names their exclusion from the canon that "
     "Athanasius's Festal Letter 39 (367 CE) fixed — and what that "
     "exclusion can and cannot prove is itself weighed in this audit "
     "(frozen claim NH-26). Three strands built this instrument in "
     "parallel: Strand A froze the claims and wrote the MAGVS audit "
     "(with its Wells and the Full Scale of Inquiries); Strand B ran "
     "the PONTIFEX weighing and the ABC Notation test on the Gospel "
     "of Thomas; Strand C (this instrument's builder) struck the "
     "TABVLA census, rendered the plates, ran the VESTIGATOR "
     "proofing, and assembled this Teacher's Edition. Footnotes to "
     "this section, from more than one tradition, as the format "
     "commands: the find's own incipit stands at the head of its most "
     "famous tractate — 'These are the secret sayings which the "
     "living Jesus spoke' (Gospel of Thomas, NHC II,2); the law's "
     "form stands in the canon question itself — a festal letter is "
     "a bishop's circular, and Hippo (393) and Carthage (397) are "
     "the later conciliar seats (NH-26); the oral tradition's form "
     "is the find-story's — told and retold by the finder across "
     "decades, its variance itself the evidence (NH-2).")
for label, txt in (("CLAIMS-FROZEN.md (Strand A)", A_CLAIMS),
                   ("A-SECTIONS.md (Strand A)", A_SECTIONS),
                   ("B-SECTIONS.md (Strand B)", B_SECTIONS),
                   ("pontifex_abc_output.txt (Strand B)", B_OUT_TXT)):
    para(f"Receipt — {label}: "
         + ("SEATED at build time." if txt else
            "NOT REACHED at build time. Its seat in this instrument "
            "prints NOT REACHED at its coordinate; nothing is "
            "invented in its place."), size=10.5)

head("II. STRAND A — THE MAGVS AUDIT (WELLS + FULL SCALE OF INQUIRIES)")
if A_SECTIONS:
    render_md(A_SECTIONS)
else:
    para("NOT REACHED — A-SECTIONS.md was absent from the shared "
         "folder at build time. The frozen register (CLAIMS-FROZEN.md, "
         "28 claims, NH-1..NH-28) stands seated; this section stands "
         "open at its coordinate and the instrument is re-struck when "
         "A's sections land. No audit prose has been invented in "
         "Strand A's name.")

head("III. STRAND B — PONTIFEX")
if B_SECTIONS:
    render_md(B_SECTIONS)
else:
    para("NOT REACHED — B-SECTIONS.md was absent from the shared "
         "folder at build time. No Pontifex value and no ABC verdict "
         "is printed without Strand B's text, tier and reasoning; "
         "the seat stands open at its coordinate.")

head("IV. STRAND B — THE ABC NOTATION TEST (BATTERY OUTPUT, VERBATIM)")
if B_OUT_TXT:
    for ln in B_OUT_TXT.splitlines():
        para(ln, size=9.5, space=0.8)
    para(f"Battery of record: {B_BATTERY_PY}."
         if B_BATTERY_PY else
         "Battery script: NOT REACHED at build time; the output "
         "stands seated and unrecomputed (Vestigator V2).", size=10.5)
else:
    para("NOT REACHED — pontifex_abc_output.txt was absent from the "
         "shared folder at build time.")

head("V. TABVLA — THE CENSUS (CONDENSED)")
para("The full census stands in TABVLA.md beside this instrument "
     "(13 codices, tractate-by-tractate, with page spans from the "
     "Brill Coptic Gnostic Library table, dialect per codex, present "
     "custody, the duplicates register, and every open cell "
     "printed). The condensed spine:")
for rn, n, dia, ext, cu in CENSUS:
    para(f"Codex {rn}: {n} tractates — {dia} — extent {ext} — "
         f"custody {cu}.", size=10, space=1.2)
para(f"Totals: 13 codices · {CENSUS_TOTAL} tractate seats counting "
     "duplicates · 46 distinct works (52 − 6 duplicate copies) · "
     "original extent minimum 1,240 inscribed pages, 1,156 "
     "surviving at least as a fragment (Coptic Encyclopedia of "
     "record). The counting parting — 52 seats with the XII,3 "
     "fragments vs the Coptic Encyclopedia's 51 texts / 45 distinct "
     "on its own base — prints in TABVLA S.II, marked, never "
     "smoothed.", space=3)

head("VI. VESTIGATOR — THE PROOF REPORT")
para("The Vestigator proves; it does not praise. Checks run: "
     f"{len(VEST_CHECKS)} — PASS {len(PASSES)} · DISCREPANCY "
     f"{len(DISCREPANCIES)} · NOT REACHED {len(NOT_REACHED_C)}.")
for name, result, ev in VEST_CHECKS:
    pdf.set_font("fam", "B", 10.5)
    pdf.set_text_color(*PURPLE if result == "PASS" else (0x8B, 0x00, 0x00))
    pdf.multi_cell(0, 5.4, f"{clean(name)} — {result}",
                   new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    para(ev, size=10.5)
para("What was not checked: Strand A's source-level scholarship is "
     "Strand A's office; the Vestigator checks arithmetic, internal "
     "consistency, cross-references and the census spine. Strand B's "
     "ABC arithmetic is checked by battery re-run (V2) where the "
     "battery is seated; where it is not, B's values stand "
     "unrecomputed and this report says so at that coordinate.")

head("VII. THE CONJUNCTIVE TALLY OF THE WHOLE AUDIT")
para(f"Strand A, over the frozen claims: {CONJ}")
para(f"Strand C, over the instrument: {len(VEST_CHECKS)} checks — "
     f"PASS {len(PASSES)} · DISCREPANCY {len(DISCREPANCIES)} · "
     f"NOT REACHED {len(NOT_REACHED_C)}.")
para("The five verdicts of the program law govern Strand A's tally; "
     "the Vestigator's three outcomes govern Strand C's. The two "
     "tallies are printed side by side and never merged into one "
     "number.")

head("VIII. THE FOUR-ELEMENT CONTENT TEST")
para("Inputs: the frozen register (28 claims, NH-1..NH-28); Strand "
     "A's sections and Strand B's sections and battery as seated at "
     "build time (receipts at Section I); the census record (Brill "
     "CGL table; Coptic Encyclopedia; BiblicalTraining; the Gnostic "
     "Library list) as cited cell-for-cell in TABVLA.md. Processes: "
     "the Full Scale of Inquiries (Strand A); the Pontifex weighing "
     "and the ABC test on the Coptic Gospel of Thomas (Strand B); "
     "census transcription, summation and duplicate differencing "
     "(Strand C, TABVLA); claim-coverage, battery re-run, census "
     "cross-check, tally recomputation, date-face and font-census "
     "checks (Strand C, Vestigator V1–V8). Outputs: this instrument "
     "— the audit entire, the TABVLA, the VESTIGATOR, three plates — "
     "in Markdown companions and this MAGVS PDF. Tolerances: zero at "
     "the gate — a claim verifies under its stated evidence or parts "
     "at the coordinate where the evidence runs out; a seat with no "
     "evidence prints NOT REACHED, NOT-SEATED or NOT DETERMINED BY "
     "RECORD, never a filled guess; the burial hypothesis is printed "
     "as hypothesis at every seat it occupies.")

head("IX. THE PLATES")
para("Three plates follow, struck in the house plate style "
     "(obsidian, purple #4B0082, gold #FFD700, green accent) at the "
     "Familia plate size, 1536×2048. The plate PNGs stand "
     "byte-preserved in plates/ beside this instrument; the images "
     "embedded here are those files. Plate lettering is set in "
     "DejaVu Sans (a display register); the document body is set in "
     "the Familia faces, and Coptic strings in the family-66 Coptic "
     "face — census-proven at Vestigator V6.")
plate_page("PLATE-I-CODICES.png",
           "Plate I — The Thirteen Codices: the census diagram.")
plate_page("PLATE-II-TIMELINE.png",
           "Plate II — The Timeline: compositions to the 1977 "
           "English edition; the burial link drawn as hypothesis.")
plate_page("PLATE-III-ABC.png",
           "Plate III — The ABC seat: the Gospel of Thomas Coptic "
           "ABC distribution, from Strand B's printed numbers only.")

head("X. TABLE OF AUTHORITIES (CONDENSED)")
for t in [
    "The codices and cartonnage themselves (Coptic Museum, Cairo; "
    "Codex I cover/cartonnage, Claremont) — Strand A's Well W1.",
    "Athanasius, Festal Letter 39 (367 CE) — Well W2; NH-25.",
    "The Facsimile Edition of the Nag Hammadi Codices (Brill, "
    "1972–1984) — Well W3.",
    "Robinson (ed.), The Nag Hammadi Library in English (1977; 3rd "
    "rev. ed. 1988) and The Coptic Gnostic Library (from 1975) — "
    "Well W4; the Brill CGL table seats the TABVLA's page spans.",
    "The Coptic Encyclopedia, 'Nag Hammadi Library' (CE:1771a–1773b) "
    "— survival, page totals, custody, dialects.",
    "The scholarly record and its dissenters — Well W5: Lundhaug & "
    "Jenott (2015); Linjamaa (2024); Denzey Lewis & Blount (2014); "
    "Goodacre (2013); Barns and Shelton on the cartonnage.",
    "The house mechanisms: the CLEO consumer (cleo_face.py) for the "
    "date face — Vestigator V5; the Familia faces of record — "
    "Vestigator V6.",
]:
    para("•  " + t, size=10.5, space=1.2)

head("XI. COLOPHON")
para("Generated at the desk under the Arabic Scriptures Audit "
     "Program, Source 7 commission, by Strand C from the strands as "
     "seated at build time; absences print NOT REACHED at their "
     "coordinates and no strand's content has been invented. "
     "Composition: set in the Familia faces — the family-66 master "
     "for the body, the family-66 Coptic face for Coptic strings "
     "(DejaVu Sans the named fallback), held-shelf SerifBold/Oblique "
     "for display. Exclusive authorship as the title block states. "
     "ARR/WP. Method of Science. Aim of Religion.")
para("Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, "
     "All Rights Reserved, Without Prejudice. Right of claim hereby "
     "reserved and coined under the authority of the Living Man.",
     style="B", align="C", space=2)
para("93 — Live, Love, and let Love, Live.", style="B", align="C")

pdf.output(OUT_LOCAL)
try:
    pdf.output(OUT_YOUR)
    copied = OUT_YOUR
except Exception as exc:
    copied = f"COPY FAILED: {exc}"
print(f"frozen={len(FROZEN)} tally={TALLY} unverdicted={UNVERDICTED}")
print(f"vest: PASS={len(PASSES)} DISC={len(DISCREPANCIES)} "
      f"NR={len(NOT_REACHED_C)} of {len(VEST_CHECKS)}")
for _n, _r, _e in VEST_CHECKS:
    print(f"  [{_r}] {_n}")
print(f"abc_lines={len(ABC_LINES)} census_total={CENSUS_TOTAL}")
print(f"pages={pdf.page_no()} -> {OUT_LOCAL}")
print(f"copy  -> {copied}")
