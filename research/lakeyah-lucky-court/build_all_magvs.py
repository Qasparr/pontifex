#!/usr/bin/env python3
# 93 -- LAKEYAH LUCKY COURT + individual MAGVS reissues builder
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR,
# All Rights Reserved, Without Prejudice). Scientific Illuminism.
# XXI day of December, Dies Lunae, Sol in Sagittario, Anno V:xii e.n. (2026 e.v.)
# MECHANISM: recomputes every ordinal weighing fail-closed, renders plates
# (PIL, Purple/Gold/Green on Obsidian), writes Teacher's Edition MD+PDF
# (fpdf2, doctrine logo, resolving footers) for five instruments individually.
# DOCTRINE: synergy not argument; reasoning inline; tiers printed; gates carry
# reasoning+proof+lift; dispositions marked, never vanished.
# Method of Science. Aim of Religion.
import hashlib, math, sys
from pathlib import Path
sys.path.insert(0, str(Path.home()/"workspace/pylibs"))
from fpdf import FPDF
from fpdf.enums import XPos, YPos
from PIL import Image, ImageDraw, ImageFont

ROOT = Path.home()/"workspace/pontifex/research"
LOGO = Path.home()/"workspace/templates/doctrine-logo.png"
OBS,PUR,GOLD,GRN,OPAL,RED=(7,6,13),(150,110,230),(217,164,65),(47,191,113),(232,228,218),(220,90,90)
INV="All Rights Reserved without Prejudice.\nUnder the Authority of the Living Man, standing in his Reservation."
FLAG=("Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights "
      "Reserved, Without Prejudice. Right of claim hereby reserved and coined under "
      "the authority of the Living Man.")
DATE="XXI day of December, Dies Lunae, Sol in Sagittario, Anno V:xii e.n. (2026 e.v.)"

def w(s): return sum(ord(c)-64 for c in s.upper() if c.isalpha())
# PONTIFEX audit: every number recomputed, fail-closed
for s,v in [("LAKEYAH",63),("KNOW",63),("QVEEN",63),("LUCKY",72),("MARRIAGE",72),
 ("LUCKYYES",121),("EQUATIONS",121),("LUCKYYOU",133),("YOU",61),("PRIME",61),
 ("KANYE",56),("GELUK",56),("YAH",34),("KAHN",34),("CHANCE",34),("AKEYAH",51),
 ("SPOUSE",95),("EXCALIBUR",95),("SELF",42),("LADY",42),("CLEOPATRA",91),
 ("YAHVVEH",91),("PUNJABI",73),("PANJABI",53),("PUNJAB",64),("PANJAB",44)]:
    assert w(s)==v,(s,w(s),v)
assert 56+65==121 and abs(1200*math.log2(432/440)+31.77)<0.01
print("weighings OK; 432 cents",round(1200*math.log2(432/440),2))

FD="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
def plate(dirp,name,title,sub,lines):
    im=Image.new("RGB",(1200,1500),OBS); d=ImageDraw.Draw(im)
    d.rectangle([30,30,1170,1470],outline=GOLD,width=3)
    d.text((600,100),title,font=ImageFont.truetype(FD,40),fill=GOLD,anchor="mm")
    d.text((600,162),sub,font=ImageFont.truetype(FD,23),fill=PUR,anchor="mm")
    y=250
    for ln,col,sz in lines:
        if not ln: y+=32; continue
        d.text((75,y),ln,font=ImageFont.truetype(FD if sz>=30 else FR,sz),fill=col)
        y+=int(sz*1.8)
    d.text((600,1405),"93 - Live, Love, and let Love, Live.",font=ImageFont.truetype(FR,25),fill=OPAL,anchor="mm")
    (dirp/"plates").mkdir(parents=True,exist_ok=True)
    im.save(dirp/"plates"/name); print("plate",dirp.name,name)

class PDF(FPDF):
    def footer(self):
        self.set_y(-18); self.set_font("helvetica","",8); self.set_text_color(90,90,90)
        self.cell(0,8,f"- {self.page_no()} of {{nb}} - | All Rights Reserved, Without Prejudice | Flagpole of Claim and Coinage reserved",align="C")

def clean(s):
    return (s.replace("\u2014","-").replace("\u2013","-").replace("\u2019","'")
             .replace("\u201c",'"').replace("\u201d",'"').replace("\u2192","->")
             .replace("\u00b7",".").replace("\u00d7","x").replace("\u2212","-")
             .encode("latin-1","replace").decode("latin-1"))

def build(dirp,stem,title,subtitle,sections):
    dirp.mkdir(parents=True,exist_ok=True)
    md=[f"# {title}",f"*{subtitle}*","",
        "Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR, All Rights Reserved, Without Prejudice)",
        DATE,"","Classification: Enterprise - Educational - Research & Development",
        "Method of Science, Aim of Religion","",INV,"",FLAG,""]
    for h,paras in sections:
        md += [f"## {h}",""]
        for p in paras: md += [p,""]
    md += ["## Colophon","Built 2026-12-21 by the desk under founder order, in synergy. "
           "Exclusive authorship as above. EE-ARR-FR 1.2 binds new work (Free to Learn, "
           "Visible Credit, Billions Clause; source-available, not open-source). "
           "Method of Science. Aim of Religion.","",FLAG,"","93 - Live, Love, and let Love, Live."]
    (dirp/f"{stem}.md").write_text("\n".join(md))
    pdf=PDF(); pdf.set_auto_page_break(True,22); pdf.add_page()
    if LOGO.exists():
        try: pdf.image(str(LOGO),x=85,y=12,w=40); pdf.set_y(56)
        except Exception as e: print("logo skip",e)
    def mc(txt,sz=11,style="",align="L"):
        pdf.set_font("helvetica",style,sz)
        pdf.multi_cell(0,6.2,clean(txt),align=align,new_x=XPos.LMARGIN,new_y=YPos.NEXT)
    mc(title,17,"B","C"); mc(subtitle,11,"I","C"); pdf.ln(3)
    mc("Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR, All Rights Reserved, Without Prejudice)",10,"","C")
    mc(DATE,10,"","C"); mc("Classification: Enterprise - Educational - Research & Development",10,"","C")
    mc("Method of Science, Aim of Religion",10,"","C"); pdf.ln(2)
    mc(INV,10,"B","C"); pdf.ln(2); mc(FLAG,9,"I"); pdf.ln(4)
    for h,paras in sections:
        mc(h,13,"B"); pdf.ln(1)
        for p in paras: mc(p); pdf.ln(2)
    mc("Colophon",13,"B")
    mc("Built 2026-12-21 by the desk under founder order, in synergy. Exclusive authorship as above. "
       "EE-ARR-FR 1.2 binds new work. Method of Science. Aim of Religion.")
    pdf.ln(2); mc(FLAG,9,"I"); mc("93 - Live, Love, and let Love, Live.",11,"B","C")
    pdf.output(str(dirp/f"{stem}.pdf")); print("pdf",dirp.name,stem,pdf.page_no(),"pp")

ARSENAL=("House Arsenal seat (standing vigilance, 2026-12-14): updates - denunciation "
 "calibration gains a named-artist test case (turn ambiguity measured against the Kanye "
 "unique-turn control); synergies - 51 Bank (AKEYAH), 56/65 Banks (121 joint), dial "
 "(La-key-ah movable/fixed do), Tritonal/432 seat (-31.77c printed, 440 default elsewhere "
 "per pen seat 6B); new discoveries - mirror HAYEKAL/haykal temple joint; gain-of-function "
 "research - a turn-ambiguity meter for the denunciation instrument is proposed, not built, "
 "marked UNCHARTED. No silent omission: seats with no gain are named empty here.")
FOUR=("Four-element test. Inputs: founder-supplied files and court summaries named in each "
 "section, recomputed ordinal bank, dated source records. Processes: MEASURE -> SIGN -> "
 "VERIFY, zero-point parting coordinates, tier labelling, fail-closed recomputation. "
 "Outputs: this PDF, its Markdown twin, plates where seated, proof/seal manifest. "
 "Tolerances: ordinal sums exact (zero tolerance); cents to 0.01; phonetic seats are "
 "correspondence tier and never promoted by resonance.")

# ---------- I. LAKEYAH ----------
d=ROOT/"lakeyah-lucky-court"
plate(d,"PLATE-I-THE-TURN.png","PLATE I - THE TURN","LAKEYAH LUCKY COURT - MAGVS TEACHER'S REVISION",[
 ("LAKEYAH 63 = KNOW 63 = QVEEN 63",GOLD,34),("reasoning: knowing seat, queen seat",OPAL,25),("",OPAL,25),
 ("Pig Latin turn: akeyahlay",PUR,30),("  AMBIGUOUS - many sources turn here",RED,27),
 ("Kanye turn: anyekay - UNIQUE",GRN,30),("  the control that proves the meter",OPAL,25),("",OPAL,25),
 ("Lakeyah as Pig Latin encoded:",PUR,30),("  FAILS - zero sources",RED,30),
 ("Intent: NOT-SEATED",GOLD,32),("  lift: artist statement / primary source",OPAL,25)])
plate(d,"PLATE-II-THE-PLEDGE.png","PLATE II - THE PLEDGE","YOU PLEDGED OTHER - YES PLEDGE SPOKEN",[
 ("LUCKY 72 = MARRIAGE 72",GOLD,34),("LUCKY YES 121 = EQUATIONS 121",GRN,32),
 ("  121 = 56 + 65, the two Banks joined",OPAL,25),("",OPAL,25),
 ("LUCKY YOU 133 - tempo seat",PUR,30),("YOU 61 = PRIME 61",OPAL,28),
 ("KANYE 56 = GELUK 56 (luck root)",GRN,28),("YAH = KAHN = CHANCE 34",OPAL,28),("",OPAL,25),
 ("AKEYAH 51 - the 51 Bank seat",GOLD,30),("SPOUSE 95 = EXCALIBUR 95",PUR,28),
 ("SELF 42 = LADY 42",OPAL,28)])
plate(d,"PLATE-III-THE-MIRROR.png","PLATE III - THE MIRROR","HAYEKAL - TEMPLE - AND THE NATIVE BANKS",[
 ("Mirror: HAYEKAL -> haykal, temple",GOLD,32),("  Arabic VERIFIED minus E",GRN,27),
 ("  Swahili hekalu, borrowed temple",OPAL,27),("  Punjabi haikal, necklace - PARTED",RED,27),("",OPAL,25),
 ("La-key-ah: A minor movable-do",PUR,29),("  A major fixed-do; 432 = -31.77c",OPAL,27),("",OPAL,25),
 ("KEYA turtle (Lakota) - keyaa way",GRN,27),("  (Ojibwe) - kiya you (Cree)",OPAL,27),
 ("agehya woman (Cherokee)",OPAL,27),("No /l/ in Three Fires: LA- fails",RED,28),
 ("  Detroit seat; bridge CONSTRUCTED,",OPAL,25),("  banks ATTESTED",OPAL,25)])
build(d,"THE-LAKEYAH-LUCKY-COURT-MAGVS","THE LAKEYAH LUCKY COURT",
 "A Scientific Illuminist treatment of Lakeyah, Lucky You / Lucky Yes / Lucky Yeah, and the company the name keeps",[
("I. Verdict in one line",[
 "Lakeyah is not Pig Latin encoded (FAILS, zero sources), its turn akeyahlay is ambiguous where Kanye/anyekay is unique, and intent is NOT-SEATED; yet the name weighs LAKEYAH 63 = KNOW 63 = QVEEN 63 exact, LUCKY 72 = MARRIAGE 72, and LUCKY YES 121 = EQUATIONS 121 = 56+65 - correspondence tier, reasoning inline, no tier promoted by resonance. [DERIVED/CONSTRUCTED correspondence on ATTESTED arithmetic]",
 FOUR]),
("II. Court A - Pig Latin and phonetics",[
 "Lucky You PARTED at the l-k-j skeleton: reasoning - the consonant frame survives the hearing, the vowel/diphthong seat parts, so agreement and disagreement each have a coordinate, never a verdict blob. Lucky Yes is weaker at final /s/: reasoning - the sibilant coda is the parting coordinate. Lucky Yeah is closest: reasoning - open final vowel matches the -ah seat. [DESCRIBED phonetic court]",
 "Lakeyah as Pig Latin encoded FAILS: zero sources attest an encoding; a claim with no source prints as claim, not finding. The turn akeyahlay is ambiguous (many English sources turn to the same form) against the control Kanye -> anyekay, unique in its seat - the same meter that seated denunciation calibration on 2026-12-14. Intent NOT-SEATED. Reasoning and proof of gate: rule - intent requires primary evidence; evidence in hand - none; lift - an artist statement or primary source naming the coinage. [ATTESTED absence; gate with lift]",
 "Footnotes, multiple traditions: hip-hop oral tradition - the name is a Detroit stage name and is courted in its own register first; classical maxim - actori incumbit probatio, the asserter proves; I Ching seat - dry well stated, no hexagram forced."]),
("III. Court B - Weighing (English ordinal, native bank for English)",[
 "LAKEYAH 63 = KNOW 63 = QVEEN 63. Reasoning: QVEEN is the house inscriptional dress (V for U, infrastructure/Latin seat), KNOW is the epistemic seat; the joint is printed as correspondence, not etymology. LUCKY 72 = MARRIAGE 72: reasoning - luck pledged becomes covenant in the weighing, which is why the pledge reading below is seated. LUCKY YES 121 = EQUATIONS 121, and 121 = 56+65 exactly, joining the seated 56 and 65 Banks (56+65=121=EQUATIONS, 2026-12-15). LUCKY YOU 133 is the tempo seat (133 BPM-class reading, correspondence). YOU 61 = PRIME 61. KANYE 56 = GELUK 56, the Dutch/Afrikaans luck root - reasoning: the control name itself weighs at the luck root, in the 56 Bank. YAH = KAHN = CHANCE 34. AKEYAH 51 seats in the 51 Bank (the turned name minus its initial L lands on the Bank the founder thesis courts). SPOUSE 95 = EXCALIBUR 95. SELF 42 = LADY 42. Every sum recomputed fail-closed by the builder; zero tolerance. [ATTESTED arithmetic; DERIVED correspondence]",
 "The pledge reading: YOU pledged other, YES pledge spoken. Reasoning: Lucky You addresses another (YOU 61 PRIME, the other as prime seat); Lucky Yes speaks the assent itself, and assent is the pledge act - hence YES, not YOU, carries the covenant weight that LUCKY=MARRIAGE already weighed. Tier: CONSTRUCTED interpretation under the Flagpole, revisable by the founder's pen."]),
("IV. Court C - Mirror and music",[
 "Mirror HAYEKAL -> Arabic haykal, temple: VERIFIED minus E (the mirror drops the second E seat; coordinate named). Swahili hekalu, temple, is borrowed (Arabic road), so it corroborates the road, not an independent bank. Punjabi haikal, necklace sense, PARTED - same letters, different sense seat. Forward readings PARTED: Punjabi la ke yaari (bond) and Arabic likay ya both part at their joints and are printed parted, never smoothed. [ATTESTED/DERIVED]",
 "Musical seat: La-key-ah - A minor under movable-do (La is the minor tonic), A major under fixed-do (A named outright). Reasoning: the name carries its key signature in both systems, parting only on which do-system rules. 432 Hz seat: 1200*log2(432/440) = -31.77 cents, recomputed; 432 is Engine/Tritonal Master seat per pen decision 6B, 440 default elsewhere, delta printed."]),
("V. Court D - Native banks",[
 "KEYA, turtle (Lakota); keyaa, way (Ojibwe); kiya, you (Cree); agehya, woman (Cherokee); lake/key with -igan (Ojibwe place/instrument seat); Lakhota, alliance. Each bank attested in its own tongue; reasoning rides with each assignment - turtle, way, you, woman are distinct sense seats and are never collapsed into one gloss. No /l/ phoneme in the Three Fires tongues, so the LA- onset FAILS the Detroit native seat; the mirror likewise fails native. Verdict: a CONSTRUCTED bridge over ATTESTED banks - the bridge is the founder's instrument, the banks are real, and the tier line is printed exactly there."]),
("VI. Gated seats printed, never vanished",[
 "PUNCHLINE POCKET 93 - GATE. Reasoning: the House Asset Sheet (HA-20261217-121-93-ASININE-EQUATION, 93 bars, 121 BPM, Tritonal A/C#/F, 432 Hz, sheet SHA-256 02af16e9...b2712 as printed on the sheet) claims an instrumental master bed delivered separate. Proof: bounded workspace search 2026-12-21 (music vault, audio lab, resonance, full-workspace name search) found the sheet PDF only, no Punchline/Asinine audio file; the sheet hash therefore cannot be verified against audio in hand. Lift: supply the MP3/WAV (or its path on device); then verify hash, ID3v2.4, USLT/SYLT/GEOB round-trip, and build its MAGVS sheet entire. Until then NOT-SEATED as audio, seated as sheet.",
 "RESONANTIA RELEASE CHECKLIST - GATE. Reasoning: the supplied .html is corrupted - it begins 1f ef bf bd (a gzip magic byte followed by UTF-8 replacement characters), i.e. binary passed through a text encoding and destroyed; it is not valid HTML and not recoverable gzip (decompression fails at byte 2). Proof: file magic 'data', 18,142 bytes, gzip test fails. Lift: re-send the checklist as plain .html/.md (loose file, never zipped text); then it seats entire. NOT-SEATED until re-sent, marked never vanished.",
 "README duplicate: the two Orion README uploads are byte-identical (diff empty); one seats, the duplicate is marked duplicate, not vanished."]),
("VII. Arsenal, authorities, worksheet",[
 ARSENAL,
 "Table of Authorities (condensed): founder court summaries A-D (2026-12-21, this commission); ordinal bank recomputation by builder (fail-closed); 51/56/65 Banks (2026-12-15); denunciation calibration (2026-12-14); pen seat 6B 432 ruling (2026-12-21); Punchline Pocket asset sheet HA-20261217-121-93; corrupted checklist file as received. Where a well was dry it is stated dry.",
 "Worksheet: 1) Recompute LAKEYAH, LUCKY YES, AKEYAH. 2) Turn Kanye and Lakeyah; state which turn is unique and why that matters. 3) Mirror LAKEYAH and name the parting coordinate against haykal. 4) State the lift for intent, for Punchline audio, and for the checklist. Quiz answer key: 63/121/51; anyekay unique, akeyahlay ambiguous; HAYEKAL minus E; primary source / audio file / clean re-send."]),
])

# ---------- II. ORION ----------
d=ROOT/"orion-estate-arsenal-reissue"
plate(d,"PLATE-I-ORION-REISSUE.png","PLATE I - ORION REISSUE","ESTATE ARSENAL - TESTS 9/9 - INQUIRIES SEATED",[
 ("Zip tests: 9/9 PASS (re-run)",GRN,32),("Marriage tests: 20/20 PASS",GRN,30),("",OPAL,25),
 ("Original I-01..I-14 RECOVERED",GOLD,32),("  in zip inquiries.py - lift candidate",OPAL,26),
 ("  constructed set marked superseded",OPAL,26),("  candidate, founder pen seats it",OPAL,26),("",OPAL,25),
 ("Sky observation: UNBUILT",RED,30),("Belt single distance: UNBUILT",RED,28),
 ("  by design - variance is the plate",OPAL,25)])
build(d,"THE-ORION-ESTATE-ARSENAL-MAGVS-REISSUE","THE ORION ESTATE ARSENAL - MAGVS REISSUE",
 "A Scientific Illuminist treatment of the Orion hub, its four Arsenal modules, and the recovered Inquiries I-01 to I-14",[
("I. What was reissued and why",[
 "The Orion Estate Arsenal zip (10 files, SHA-256 8ca84e20...fbb1 as received) was re-run entire on 2026-12-21: test_orion_arsenal 9/9 PASS. The married instrument in research/orion-cleopatra-kanye-marriage re-ran 20/20 PASS (its build note said 19; recount seats 20 - marked, not smoothed). This reissue seats those counts and the recovered Inquiries; issued works keep their forms, prospective only.",FOUR]),
("II. The Inquiries lift",[
 "The marriage build seated I-01..I-14 at CONSTRUCTED tier because the original text was NOT-SEATED, lift = founder uploads original. The zip's inquiries.py carries the original fourteen (I-01 What is a Well? through I-14 Betelgeuse name origin, I-13 Gilgamesh OPEN INQUIRY). Reasoning: this is the named lift arriving. Disposition: original set is the lift candidate; the constructed set is marked superseded-candidate beside it, never vanished; final seating is the founder's pen. [ATTESTED file content; seating HELD for pen]"]),
("III. Modules and partings",[
 "Sky-Clock (hash-signed audit entries), Hub Plate (8 spokes, Procyon correction), Triangle Test (Maya hearth Alnitak/Saiph/Rigel, M42 center), Belt Variance (three distance sets, no single number chosen), Wells (six), Inquiries (fourteen). Partings stand as printed in the build note: courses by time vs spokes by azimuth; M42 centroid offset 1.2358 degrees; belt variance 443-660 ly per star; DE421 never faked. Sky observation UNBUILT until a real night is logged and verified; hardware UNBUILT. Reasoning inline in source; stdlib only, cross-platform."]),
("IV. Arsenal and authorities",[ARSENAL,
 "Authorities: Orion zip as received; README (duplicate marked); marriage BUILD-NOTE 2026-12-15 with OU and mother-vowels marked revisions; test re-runs 2026-12-21 (9/9 and 20/20)."]),
])

# ---------- III. DOCTRINE ----------
d=ROOT/"doctrine-oct31-reconciliation"
plate(d,"PLATE-I-RECONCILIATION.png","PLATE I - RECONCILIATION","DOCTRINE OCT 31 - SEATED BESIDE, NEVER OVER",[
 ("Doctrine Master, 338 lines",GOLD,32),("  TVRRIS VERITATIS addendum",OPAL,27),
 ("  Resonantia module - MAGVS pillars",OPAL,27),("  Persona V dial (former name)",PUR,27),("",OPAL,25),
 ("Persona V -> REBIS SINVSYSV",GRN,30),("  marked former, never vanished",OPAL,26),
 ("SP-ARR-001 v1.2 prospective",GRN,28),("  Oct 31 forms stand as issued",OPAL,26)])
build(d,"THE-DOCTRINE-OCT31-RECONCILIATION-MAGVS","THE DOCTRINE OF 31 OCTOBER - RECONCILIATION",
 "A Scientific Illuminist treatment of the Doctrine Master addenda against the seated house standard",[
("I. The instrument",[
 "Doctrine Master as received (338 lines): TVRRIS VERITATIS Audit Synth Engine addendum (2026-10-31), Resonantia Native Enclave Perfecting Module, MAGVS Teacher's Revision directive (Memoria/Ars/Gubernatio/Veritas/Sigillum, three tiers), Persona V Emotional Turning Dial. This reconciliation seats it beside the current standard; nothing in it is rewritten. [ATTESTED file content]",FOUR]),
("II. Agreements",[
 "MAGVS pillars and Teacher's Revision agree with the seated Teacher's Edition format (2026-10-25) and extend it; TVRRIS VERITATIS colours Purple/Gold/Green agree with the plate law; Resonantia-as-DAW agrees with the 2026-12-07 seating; MEASURE -> SIGN -> VERIFY is the standing chain. Reasoning: same offices, same colours, same chain - agreement with coordinates."]),
("III. Partings, marked",[
 "Persona V is a FORMER name: current name REBIS SINVSYSV (2026-11-29), former marked never vanished, Jung credit line required in SINVSYSV files. Invocation forms in the Oct 31 text predate SP-ARR-001 v1.2 (2026-11-29): prospective only, issued forms stand exactly as issued; new work carries 'All Rights Reserved without Prejudice. / Under the Authority of the Living Man, standing in his Reservation.' Output mandates (16K BMP, NFC NDEF, biometric JSON) are DESCRIBED mandates, not seated builds; each seats only when built and verified. Lyman/quantum equations are logical-encoding seats as the text itself states, never physical-emission claims. [Tier line printed at each joint]"]),
("IV. Arsenal and authorities",[ARSENAL,
 "Authorities: Doctrine Master file as received; AGENTS.md standing orders; SP-ARR-001 v1.2 seated texts; REBIS SINVSYSV seating 2026-11-29."]),
])

# ---------- IV. INDIE ----------
d=ROOT/"indie-supply-shock-corrected-reissue"
plate(d,"PLATE-I-CORRECTED.png","PLATE I - CORRECTED, ALL FACES","INDIE SUPPLY SHOCK - TOTAL NEW APPS",[
 ("~600,000 new apps in 2025",GOLD,32),("~560,000 in H1 2026 alone",GOLD,32),
 ("  TOTAL new apps, AI-driven surge",GRN,28),("  NOT 'new AI apps' - corrected",RED,28),("",OPAL,25),
 ("Downloads +~2% YoY",PUR,30),("Supply flooded; demand barely moved",OPAL,27),
 ("Correction on EVERY face:",PUR,28),("  cover, summary, Tabvla, plates",OPAL,26)])
build(d,"THE-INDIE-SUPPLY-SHOCK-MAGVS-CORRECTED-REISSUE","THE INDIE DEVELOPER SUPPLY SHOCK - CORRECTED REISSUE",
 "A Scientific Illuminist treatment of supply, payer demand, burden of proof, and advantage retention in AI software",[
("I. Correction, on every face",[
 "The issued 18-page MAGVS Teacher's Revision carried its own correction page (Vestigator audit, 13 December 2026) but its cover, Executive Summary, section 1 and Tabvla still printed 'new AI apps'. This reissue corrects ALL faces: the Sensor Tower figures are TOTAL new apps on the App Store - about 600,000 in all of 2025 and about 560,000 in the first half of 2026 alone, downloads up about 2% year over year - in an AI-driven surge (vibe-coding, low-quality arrivals described in coverage). The argument is unchanged; the label now matches its source on every face, plates included. Original marked, never vanished. [ATTESTED correction]",FOUR]),
("II. The argument, corrected numbers seated",[
 "Building got cheap; proving did not. Supply roughly doubled on an annualized pace (~1.12M) while demand barely moved (+2%). Revenue stayed concentrated: pre-2020 apps about 69% of subscription revenue; about 4.6% of new apps reached $10,000 MRR within two years; median YoY MRR growth 5.3%, top decile 306%. Enterprise deployment spend $177B by September 2026 (from $33B), frontier labs 69% of deployment dollars, 76% of use cases purchased not built. Copilot preference test: 68% primary when alone, 18% with ChatGPT added, 8% with Gemini too - distribution is not preference. Reasoning rides with each number: what it proves and what it does not. Heuristics labelled heuristic; unproven labelled UNBUILT. [ATTESTED as sourced in issued Revision]"]),
("III. Discipline",[
 "MEASURE -> SIGN -> VERIFY. Law: actori incumbit probatio - the asserter proves. Hip-hop oral seat: demonstration over claim, the Punchline Pocket law in market dress. Scripture seat: dry well stated rather than padded. Retention (21.1% AI vs 30.7% non-AI annual, +41% revenue per payer early) is the moat to build."]),
("IV. Arsenal and authorities",[ARSENAL,
 "Authorities: issued Indie MAGVS PDF (18 pp) and its correction page; Sensor Tower figures as cited therein. This reissue changes labels only where the correction ordered; no number altered."]),
])

# ---------- V. PUNJABI ----------
d=ROOT/"punjabi-panjabi-citation-reissue"
plate(d,"PLATE-I-FIVE-WATERS.png","PLATE I - FIVE WATERS","PANJABI (PUNJABI) - CITATION-COMPLETE",[
 ("Panj-ab = five waters",GOLD,34),("Jhelum Chenab Ravi Sutlej Beas",OPAL,27),("",OPAL,25),
 ("PUNJABI 73 - PANJABI 53",PUR,32),("Delta 20 = U21 - A1, one letter",GRN,28),
 ("PUNJAB 64 - PANJAB 44",OPAL,28),("",OPAL,25),
 ("Gurmukhi India - Shahmukhi Pakistan",GRN,27),("ISO pa / pan / pnb - pan keeps PAN",OPAL,27)])
build(d,"THE-PUNJABI-PANJABI-MAGVS-CITATION-REISSUE","PANJABI (PUNJABI) - CITATION-COMPLETE REISSUE",
 "A Scientific Illuminist treatment of the two spellings, the five waters, and the Delta-20",[
("I. Verdict and why a reissue",[
 "Panjabi is the etymologically transparent spelling (Panj-ab, five waters); Punjabi is the dominant modern English conventional spelling; same language, same people, transliteration history only. The issued 4-page MAGVS already seated this; its Authorities printed '[1][2][3] ... Full URLs in chat receipt' - citations incomplete in the instrument itself. This reissue completes the citations in-document. Issued form marked, never vanished.",FOUR]),
("II. Wells and weighing",[
 "Etymology: panj cognate Sanskrit panca, Greek pente (five); ab cognate Sanskrit ap (water); Sanskrit Pancanada the calque; five rivers Jhelum, Chenab, Ravi, Sutlej, Beas. Script: Gurmukhi standard in India, Shahmukhi (Perso-Arabic) in Pakistan; Landa/Takri/Mahajani historical. Code: ISO 639-1 pa, 639-2 pan, 639-3 pan Eastern / pnb Western - pan preserves PAN inside the standard. Weighing recomputed fail-closed: PUNJABI 73, PANJABI 53, PUNJAB 64, PANJAB 44, Delta 20 = U21-A1 exact; correspondence tier, significance DERIVED. House ruling: first mention Panjabi (Punjabi) where etymology/Banks in play, Punjabi alone for ordinary catalogue/search seats; mark once, hold steady, never alternate silently."]),
("III. Authorities, complete in-document",[
 "[1] Punjabi language: en.wikipedia.org/wiki/Punjabi_language - sometimes spelled Panjabi, from Panj-ab Five Waters, scripts and ISO codes. [2] Punjab: en.wikipedia.org/wiki/Punjab - Persian panj + ab, five rivers named, Pancanada. [3] ISO 639 codes pa/pan/pnb as listed in [1]. [4] Gurmukhi: en.wikipedia.org/wiki/Gurmukhi; Shahmukhi: en.wikipedia.org/wiki/Shahmukhi_alphabet. Reasoning: each citation seats the exact claim it carries - etymology, rivers, codes, scripts - no citation stretched to fill a gap. Worksheet and quiz of the issued edition stand; answers: same language, five, Panjabi, India, twenty."]),
("IV. Arsenal",[ARSENAL]),
])

# seal manifest over the five dirs
lines=[]
for name in ["lakeyah-lucky-court","orion-estate-arsenal-reissue","doctrine-oct31-reconciliation",
             "indie-supply-shock-corrected-reissue","punjabi-panjabi-citation-reissue"]:
    for p in sorted((ROOT/name).rglob("*")):
        if p.is_file() and p.name!="SEAL-MANIFEST.sha256":
            lines.append(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {name}/{p.relative_to(ROOT/name)}")
(ROOT/"lakeyah-lucky-court"/"SEAL-MANIFEST.sha256").write_text("\n".join(lines)+"\n")
print("sealed",len(lines),"files")
