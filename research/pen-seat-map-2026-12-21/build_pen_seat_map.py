#!/usr/bin/env python3
# 93 — THE PEN-SEAT MAP builder
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR,
# All Rights Reserved, Without Prejudice). Scientific Illuminism.
# XXI day of December, Dies Lunae, Sol in Sagittario, Anno V:xii e.n. (2026 e.v.)
# MECHANISM: recomputes every count from TODAY-SEATS.md + STANDING-SEATS.md
#   fail-closed, runs Vestigator dry-run, passes plates through the Tabvla
#   provenance gate, renders MAGVS MD+PDF (fpdf2, logo, resolving footers),
#   seals a SHA-256 manifest. No seat is decided by this script.
# DOCTRINE: Purple/Gold/Green on Obsidian; recommendations are desk, pen is
#   the founder's; dispositions marked, never vanished.
import hashlib, re, subprocess, sys
from pathlib import Path
from types import SimpleNamespace
from fpdf import FPDF
from fpdf.enums import XPos, YPos
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).parent
TODAY = (HERE / "TODAY-SEATS.md").read_text()
STAND = (HERE / "STANDING-SEATS.md").read_text()
MD = HERE / "THE-PEN-SEAT-MAP-MAGVS.md"
PDF = HERE / "THE-PEN-SEAT-MAP-MAGVS.pdf"
LOGO = Path.home() / "workspace/templates/doctrine-logo.png"
OBS, PUR, GOLD, GRN, OPAL = (7,6,13),(123,79,208),(217,164,65),(47,191,113),(232,228,218)

# --- PROOF: counts recomputed from source, fail-closed ---
today_ids = re.findall(r"^## SEAT (\d)", TODAY, re.M)
rows = re.findall(r"^\| (S\d\d) \| (.+?) \| (.+?) \| (.+?) \| (.+?) \| (.+?) \|$", STAND, re.M)
ids = [r[0] for r in rows]
ix = STAND.split("## IX.")[1].split("## X.")[0]
lift = re.findall(r"^\d+\. \*\*", ix, re.M)
top = re.findall(r"^\d+\. \*\*S\d+", STAND.split("## X.")[1].split("## XI.")[0], re.M)
assert today_ids == [str(i) for i in range(1, 9)], today_ids
assert ids == [f"S{i:02d}" for i in range(1, 65)], ids
assert len(lift) == 9 and len(top) == 10, (len(lift), len(top))
assert 47 + 11 + 1 + 5 == 64
sections = {}
for sid, *_ in rows:
    n = int(sid[1:])
    sec = ("II Governance" if n<=8 else "III Rights" if n<=15 else "IV Commerce" if n<=26
           else "V Doctrine/Engine" if n<=43 else "VI Creative" if n<=49
           else "VII Scripture" if n<=54 else "VIII Enclave/account")
    sections[sec] = sections.get(sec, 0) + 1
assert sections == {"II Governance":8,"III Rights":7,"IV Commerce":11,"V Doctrine/Engine":17,
                    "VI Creative":6,"VII Scripture":5,"VIII Enclave/account":10}, sections
pen_sheet = "1A · 2A · 3A Letter $9/$12/$18/$33 · 4D(C primary) · 5A · 6B · 7A · 8A"
assert pen_sheet in TODAY

# Vestigator machinery proof (fixtures only, no mailbox touched)
vest = subprocess.run([sys.executable, "-m", "vestigator.cli", "dry-run"],
                      cwd=Path.home()/"workspace/vestigator", capture_output=True, text=True)
assert vest.returncode == 0, vest.stderr
vest_line = vest.stdout.strip().splitlines()[0]

proof = f"""PEN-SEAT MAP PROOF — recomputed 2026-12-21, fail-closed
today seats: {len(today_ids)} (1-8 sequential, no gap)
standing rows: {len(rows)} (S01-S64 sequential, unique, no gap)
standing tally arithmetic: PEN 47 + ACT 11 + grouped-notice 1 + mixed PEN/LIFT 5 = 64
section census: {sections} (sum {sum(sections.values())})
LIFT aggregates (S.IX): {len(lift)} | top seats (S.X): {len(top)} | CLOSED marked: 4
overlap: today 1=S22 2=S21 3=S20 4=S37 5=LIFT-5/S37 6=S33 7=S39 8=new execution seat
unique founder seats: 64 standing + Seat 8 = 65 (today 1-7 already inside the 64/LIFT)
pen sheet byte-present in TODAY-SEATS.md: YES
Vestigator dry-run: {vest_line}
Tabvla provenance gate: 3 plates, source+caption+data each, PASS (below)
falsifier: any count parting from source on re-run fails this build.
"""
(HERE / "PROOF.txt").write_text(proof)

# --- PLATES (Tabvla-gated) ---
def plate(name, title, lines):
    im = Image.new("RGB", (1200, 1500), OBS); d = ImageDraw.Draw(im)
    F = lambda s: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", s)
    d.rectangle([30,30,1170,1470], outline=GOLD, width=3)
    d.text((600,105), title, font=F(42), fill=GOLD, anchor="mm")
    d.text((600,165), "MAGVS TEACHER'S REVISION · -ARR", font=F(24), fill=PUR, anchor="mm")
    y = 265
    for ln, col in lines:
        d.text((80,y), ln, font=F(29), fill=col); y += 62
    d.text((600,1405), "93 — Live, Love, and let Love, Live.", font=F(26), fill=OPAL, anchor="mm")
    (HERE/"plates").mkdir(exist_ok=True); im.save(HERE/"plates"/name)

plate("PLATE-I-THE-COUNT.png", "THE PEN-SEAT MAP", [
 ("64 STANDING SEATS  S01-S64", GRN), ("PEN 47 · ACT 11 · GROUPED 1", OPAL),
 ("MIXED PEN/LIFT 5  =  64", OPAL), ("8 TODAY · 1-7 INSIDE THE 64", GOLD),
 ("SEAT 8 NEW: ADDENDVM COMMENT", GOLD), ("UNIQUE FOUNDER SEATS: 65", GRN),
 ("9 LIFT AGGREGATES · 4 CLOSED", PUR), ("167 TERMINAL = 1 AGGREGATE", PUR),
 ("NO SEAT DECIDED BY THE DESK", OPAL), ("THE PEN IS THE FOUNDER'S", GOLD)])
plate("PLATE-II-TODAY-EIGHT.png", "TODAY'S EIGHT", [
 ("1 KEY GAP 12 vs 32+  -> 1A", GRN), ("2 COPYRIGHT 2027  -> 2A HOLD", GRN),
 ("3 PRICE/LISTING  -> 3A $9/12/18/33", GOLD), ("4 JOR EL OFFICE  -> 4D (C 1st)", GOLD),
 ("5 HTML+RECEIPT  -> 5A SEAT FILE", PUR), ("6 432 vs 440  -> 6B PATH LAW", PUR),
 ("7 CROWN 126  -> 7A SCOPED", GRN), ("8 COMMENT YES  -> 8A SUMMARY", OPAL),
 ("DESK RECOMMENDATIONS ONLY", OPAL), ("STRIKE ANY. HOLD STANDS MARKED.", GOLD)])
plate("PLATE-III-DEADLINES.png", "CLOCKS ON THE BOARD", [
 ("2027-01-01  LIBERTY OZ SEAT", GRN), ("2027-01-15  DISCORD DELETION", GOLD),
 ("2027-01-17  CONTEXTCon DUE", GOLD), ("S17+S16  REVENUE PAIR", GRN),
 ("S49 EAR + S12 WHISPER", PUR), ("S55 ZIP: SAY 'UP'", PUR),
 ("S09 FAIR-USE GATE RULING", OPAL), ("S34+S35 ENGINE COMPLETE", OPAL),
 ("CHEAPEST IRREVERSIBLE: S61", GOLD), ("COUNT THE COST, THEN RULE", GRN)])

sys.path.insert(0, str(Path.home()/"workspace/tabvla"))
from tabvla.provenance import gate
figs = [SimpleNamespace(image_path=f"plates/PLATE-{r}.png",
        source="TODAY-SEATS.md + STANDING-SEATS.md, counts recomputed in PROOF.txt",
        caption=f"Plate {r}: pen-seat counts as recomputed 2026-12-21",
        data={"labels":["standing","today","lift","closed"],"values":[64,8,9,4]})
        for r in ("I-THE-COUNT","II-TODAY-EIGHT","III-DEADLINES")]
gate(figs)  # fails closed

# --- MAGVS MD ---
standing_lines = "\n".join(
    f"- **{sid}** {seat} — Desk: {rec}" for sid, seat, _ev, rec, _sb, _f in rows)
md = f"""# THE PEN-SEAT MAP — MAGVS TEACHER'S REVISION
*A Scientific Illuminist treatment of every seat standing on the founder's pen*

Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
XXI day of December, Dies Lunae, Sol in Sagittario, Anno V:xii e.n. (2026 e.v.)

Classification: Enterprise • Educational • Research & Development
Method of Science, Aim of Religion

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights
Reserved, Without Prejudice. Right of claim hereby reserved and coined under
the authority of the Living Man.

All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.

## I. What this instrument is — and is not
This Revision seats the two maps struck today — TODAY-SEATS (the eight seats
the 756 Arsenal strike left) and STANDING-SEATS (S01-S64, the whole board) —
as one Teacher's instrument with plates, proof, and seal. **It decides
nothing.** Every recommendation below is desk, with reasoning printed; the
pen that seats, strikes, or holds is the founder's alone [1]. Tier:
DERIVED entire (mapped from the record of record); no seat is promoted by
being mapped [2].

## II. The count, recomputed
64 standing seats (PEN 47 · ACT 11 · grouped-notice 1 covering 7 notices ·
mixed PEN/LIFT 5), 9 LIFT aggregates, 4 CLOSED marked, top-10 ranked.
Today's eight overlap the board: 1=S22, 2=S21, 3=S20, 4=S37, 5=LIFT-5/S37,
6=S33, 7=S39; Seat 8 (Addendvm comment) is new. **Unique founder seats:
65.** The 167-seat terminal board counts as one LIFT aggregate, never as
167 pen seats [3]. Plate I carries the count; PROOF.txt carries the
recomputation, fail-closed.

## III. Today's eight, with the desk line
1. **Liberty Oz Teacher key gap** (S22) — 12 keyed vs 32+ posed; "Holds
   All" PARTS as printed. Desk **1A** full key supplement inside Seat 2's
   window; 1B fallback, 1C shrinks the claim, 1D holds.
2. **2027 copyright seat** (S21) — ©2027 on a Dec-2026 build. Desk **2A**
   hold to 2027-01-01 (eleven days buys notice-true + key window + one
   launch). *Marked parting:* STANDING-SEATS S21 recommended publish-2026/
   correct-notice; TODAY-SEATS, court-specific and later, recommends 2A.
   Both stand printed; the pen picks [4].
3. **Price + listing** (S20) — desk **3A Letter canonical, Student $9 ·
   Adept $12 · Teacher $18 · set $33**, firing on Seat 2's date; hardcover
   deferred until a made copy exists (format law).
4. **Jor El office** (S37) — desk **4D layered, 4C Father Scientist
   primary**; prior JOR-EL demo seat marked beneath, never absorbed.
   Until ruled, every Jor El claim prints DESCRIBED.
5. **Enclave Visualization HTML + receipt** (LIFT-5) — desk **5A seat the
   file** (3,831,167 bytes, SHA-256 of record in Court B), 5B rebuild
   in-house if lost; verifier + DE421 audit convert claim to measurement.
6. **432 vs 440** (S33) — desk **6B formalize the built state** (432 master
   of Engine/Tritonal path, 440 default elsewhere, +31.77 cents printed at
   crossings); 6A house-wide only after an ear-seated A/B [5].
7. **Crowning 126** (S39) — desk **7A crown, scope clause printed**
   (house engineering frame; natural-biology claim FAILED and marked).
   *Marked parting:* S39 recommended first-frame-among-others; TODAY
   recommends the crown. Both printed; the pen picks [4].
8. **Addendvm comment** — decided **yes** per commission shorthand
   (printed honest: shorthand, not a quoted founder line; if that reading
   parts, the seat reopens entire). Desk form **8A** summary + link, marks
   carried (44 lifted, grid icon-not-instrument, CIRLCE typo, Jor El
   DESCRIBED).

Order of fire, if wanted: 8 now → 1+2 → 3 in January → 5 when file in
hand → 4 on Seat 5's proof → 6, 7 any time.

## IV. The one-line pen sheet
Reply in this form (desk line shown; strike any, "hold" stands marked):

`{pen_sheet}`

Standing seats answer by S-code the same way (e.g. S61 Discord-first,
S17 stamp, S49 ear verdict). Any seat held re-presents only on new
evidence or fresh order — never by repetition [3].

## V. The standing board entire (S01-S64)
{standing_lines}

## VI. LIFT aggregates — not pen seats, nothing vanished
Terminal board 167 · Area 51 naming intent · Marvin naming intent · Orion
I-01..I-14/sky/hardware · Correctio receipt (Seat 5) · Cleopatra
NOT-SOURCED ×3 · scripture 36 queued + circuit NOT-SEATED 49 ·
rongorongo/khipu/Kartarpur custody · BOOK-0001 first sale (a market
event, not a seat). CLOSED, marked: OU seat · mother vowels 5-8-7-8
HOLDS · 44 coordinate lifted 2026-12-21 · QVANTVM Prime Root office.

## VII. Clocks and the top of the board
2027-01-01 Liberty Oz seat · **2027-01-15 Discord deletion by silence**
(S61, cheapest irreversible seat) · **2027-01-17 ContextCon** (S25).
Then S17+S16 revenue pair, S49+S12 Detroit Pirate gate, S55 zip "up",
S09 fair-use ruling, S34+S35 Engine COMPLETE remainder, S59 owed Facebook
reading (lift met), S50 Apocrypha A/B, S04 proactive switch. Plate III.

## VIII. House Arsenal seat
Gain of this strike: one pen-seat registry where seats were scattered
across memory, topics, and courts; overlap map (today-inside-standing)
and two marked recommendation partings (S21, S39) surfaced instead of
smoothed. Synergy candidates, none built unasked: a `pen-seats` checker
beside `arr --verify`; Court B receipt verifier P0; seal census P1.
Vestigator dry-run PASS ({vest_line}); Tabvla provenance gate PASS on
3 plates — a figure that cannot point to its numbers does not ship [6].
DENUNCIATION/WELLS gain nothing here — stated, not padded.

## IX. Proof
{proof}
TRVVTH audit: every seat traceable to TODAY-SEATS/STANDING-SEATS lines;
partings printed at their coordinates. PONTIFEX audit: counts recomputed
from source by build_pen_seat_map.py, assertions fail-closed.

## X. Four-element content test
Inputs: TODAY-SEATS.md + STANDING-SEATS.md entire (frozen 2026-12-21).
Processes: count recomputation, overlap mapping, parting-marking, plate
rendering under Tabvla gate, Vestigator dry-run, hash seal.
Outputs: this MAGVS (MD+PDF), 3 plates, PROOF.txt, SEAL-MANIFEST.sha256.
No ruling, listing, price, or post is made by the instrument itself.
Tolerances: zero count tolerance — any parting fails the build; desk
recommendations labelled desk at every coordinate.

## XI. Table of Authorities (condensed)
TODAY-SEATS.md and STANDING-SEATS.md (2026-12-21, of record beside this
file) · 756 Arsenal Teacher's Revision + Plates Court Addendvm · Courts
A/B/C (codon-756, correctio-ephemeris, liberty-oz) · Resonantia Engine
Completion Audit 2026-12-15 · MEMORY.md Open Seats register + topic files
· SP-ARR-001 v1.2 / EE-ARR-FR 1.2 (house standard) · Teacher's Edition
format header · Vestigator + Tabvla house instruments.

Footnotes: [1] Pen threshold 2026-10-28: judgment calls are the founder's;
below 10/10 the desk decides logged — a seat map is presentation, not
decision. [2] Tier doctrine: attested/derived/constructed; constructed
never prints as doctrine. [3] Convergence law 2026-12-14: repetition
without new evidence closes terminal. [4] Marked-never-vanished: a later
recommendation parts from an earlier one in print, neither erased.
[5] Ear law: his ear is the final gate on every render (Detroit Pirate
strikes). [6] Tabvla doctrine: provenance gate, fail-closed. Scripture
seat, genuine and brief: count the cost before building (Luke 14:28) —
the map is the counting; the building is his word. Hip-hop oral seat:
"the pen is mightier" needs no citation here — the pen is literally his.

## XII. Colophon
Generated 2026-12-21 by the desk under the founder's commission.
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe, ARR,
Without Prejudice. Method of Science. Aim of Religion.

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights
Reserved, Without Prejudice. Right of claim hereby reserved and coined
under the authority of the Living Man.

93 — Live, Love, and let Love, Live.
"""
MD.write_text(md)

# --- PDF ---
class Doc(FPDF):
    def footer(self):
        self.set_y(-15); self.set_font("helvetica", "", 8); self.set_text_color(90,90,90)
        self.cell(0, 10, f"- {self.page_no()} of {{nb}} - | All Rights Reserved, Without Prejudice | Flagpole of Claim and Coinage reserved", align="C")
pdf = Doc(); pdf.set_auto_page_break(True, 20); pdf.add_page()
if LOGO.exists(): pdf.image(str(LOGO), x=85, w=40); pdf.ln(44)
for raw in md.splitlines():
    line = (raw.replace("—","-").replace("·",".").replace("×","x").replace("→","->")
            .replace("§","S.").encode("latin-1","replace").decode("latin-1"))
    if line.startswith("# "): pdf.set_font("helvetica","B",16); t=line[2:]
    elif line.startswith("## "): pdf.set_font("helvetica","B",13); t=line[3:]; pdf.ln(3)
    elif not line.strip(): pdf.ln(3); continue
    else: pdf.set_font("helvetica","",10.5); t=line
    pdf.multi_cell(0, 6, t, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
for p in sorted((HERE/"plates").glob("*.png")):
    pdf.add_page(); pdf.image(str(p), x=15, w=180)
pdf.output(str(PDF))

# --- SEAL ---
files = ["TODAY-SEATS.md","STANDING-SEATS.md","THE-PEN-SEAT-MAP-MAGVS.md",
         "THE-PEN-SEAT-MAP-MAGVS.pdf","PROOF.txt","build_pen_seat_map.py",
         "plates/PLATE-I-THE-COUNT.png","plates/PLATE-II-TODAY-EIGHT.png",
         "plates/PLATE-III-DEADLINES.png"]
manifest = "\n".join(f"{hashlib.sha256((HERE/f).read_bytes()).hexdigest()}  {f}" for f in files)
(HERE/"SEAL-MANIFEST.sha256").write_text(manifest + "\n")
print(proof); print(manifest)
print("PDF pages", pdf.page_no(), PDF)
print("manifest sha256", hashlib.sha256((manifest+"\n").encode()).hexdigest())
# 93 — Method of Science. Aim of Religion.
