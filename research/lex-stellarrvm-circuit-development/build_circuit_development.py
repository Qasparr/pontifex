#!/usr/bin/env python3
# 93
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XIV day of December, Dies Lunae, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion.
#
# MECHANISM: reads the three assessment seats, recomputes coverage arithmetic,
# writes the Teacher's Edition document (MD), the extension manifest (JSON),
# two plates (PNG), and the PDF with resolving footers.
# DOCTRINE: Anchor is tuner, not a language. Extensions seat only where a
# tongue needs them; empty seats print empty with proof and lift.
import json, math
from pathlib import Path
from fpdf import FPDF
from fpdf.enums import XPos, YPos
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent
LOGO = Path.home()/"workspace/templates/doctrine-logo.png"

# --- coverage arithmetic, recomputed (PONTIFEX) ---
core = 12
branches = math.comb(core, 2)   # 66
triads = math.comb(core, 3)     # 220
assert (branches, triads) == (66, 220)

EXTENSIONS = [
 dict(id="EXT-TEXT-INDIC", face="Text", seat="Indic shaping extension",
      tongues=["Punjabi/Gurmukhi","Sanskrit/Devanagari","Prakrit (native stream NOT-SEATED)"],
      reasoning="Matras, virama, bindi/tippi/addak/nukta reorder; a cmap census cannot seat shaping. Ik Onkar U+0A74 is the test glyph; the audit PDF body face carried no Gurmukhi — proven black-block risk.",
      tier="DERIVED", status="SEATED-SPEC"),
 dict(id="EXT-TEXT-RTL-JOIN", face="Text", seat="RTL joining extension",
      tongues=["Arabic/Ajami (Hausa, Swahili, Yoruba strata)","N'Ko","Avestan Din Dabireh"],
      reasoning="Joining + RTL + vowel-sign squeeze (Ajami 3 signs for 5-7 qualities) is one engineering seat with per-tongue tables; N'Ko marks tone+nasal where Bambara Latin does not.",
      tier="DERIVED", status="SEATED-SPEC"),
 dict(id="EXT-TEXT-ABUGIDA-GRID", face="Text", seat="Abugida/syllabary grid extension",
      tongues=["Ge'ez fidäl 26x7","Cherokee 85","Inuit syllabics 104","Canadian syllabics (Ojibwe seat)"],
      reasoning="Vowel lives in glyph order/orientation, not a separate letter; grid metrics and orientation seats differ from alphabetic Text. Ge'ez/Coptic glyphs already built (358/384, 123/128 cmap) though retired from roster.",
      tier="DERIVED", status="SEATED-SPEC"),
 dict(id="EXT-TEXT-TONE", face="Text", seat="Tone-mark layer",
      tongues=["Yoruba 3","Dan 5 (dialect 9-11)","Hausa unwritten","Igbo+downstep","Diné high-marked","Manding 2","Tlingit/Haida register"],
      reasoning="Tone seated-but-unwritten/optional across legs; a face claiming these tongues without a tone layer claims less than the tongue. Layer is tongue-scoped; Danish stød sits beside as suprasegmental, not tone.",
      tier="DERIVED", status="SEATED-SPEC"),
 dict(id="EXT-TEXT-CLICK-APPARATUS", face="Text", seat="Click apparatus notation (not orthography)",
      tongues=["Taa (!Xóõ) course 31","Juǀ'hoan parted 22/30/46"],
      reasoning="Clicks seat as phonology; Traill notation is apparatus, no community alphabet of record in evidence; three Ju orthographies part, tone unmarked in all. Seat the apparatus honestly; claim no orthography.",
      tier="CONSTRUCTED", status="PARTED"),
 dict(id="EXT-TEXT-TIFINAGH", face="Text", seat="Tifinagh combining seat",
      tongues=["Amazigh/Tamazight 33 chairs"],
      reasoning="Labialised gʷ/kʷ = letter + U+2D6F combining; schwa chair seated-but-0.024% sounded; abjad-to-alphabet strata part. Emblem ⵣ routes to Display.",
      tier="DERIVED", status="SEATED-SPEC"),
 dict(id="EXT-CODEMONO-CHAIR", face="Code-Mono", seat="Chair-aware width + apostrophe-chair table",
      tongues=["ng/ch/sh/tl/tł' digraph chairs","ʻokina/fakau'a/'eta/saltillo/ejective '","Diné stacked diacritics","Pitjantjatjara/Tlingit underline"],
      reasoning="Digraph = one chair, two cells; one ASCII apostrophe cannot carry glottal, ejective and length seats. Counted-drop law: drop + count, never zero-fill (Samoan 434, Tongan 3, Mi'kmaq 553).",
      tier="DERIVED", status="SEATED-SPEC"),
 dict(id="EXT-DISPLAY-GLYPH-TIER", face="Display", seat="Glyph/record tier ladder",
      tongues=["Maya/Cherokee/Inuit full writing","rongorongo undeciphered","khipu decimal data","wampum/winter-count/Mi'kmaq glyphs mnemonic"],
      reasoning="Display may render all tiers; only full writing may be read as text. Maya 2-D glyph-block composition is the hardest Display seat. Blurring tiers is the failure each audit printed against.",
      tier="DERIVED", status="SEATED-SPEC"),
 dict(id="EXT-CJK-ANALOGY", face="CJK", seat="Syllabary width/grid analogy (no glyph transfer)",
      tongues=["Cherokee 85","Inuit 104","Maya ~80 syllables"],
      reasoning="CJK seats Han+kana from audit; Hangul glyph-built 99.9% but tongue NOT-SEATED in circuit. Grid lessons transfer, glyphs do not.",
      tier="DERIVED", status="PARTED"),
]
NOT_SEATED = [
 dict(seat="Braille language tables", proof="Braille Patterns 100% in ABC face; zero braille code evidence in 48 audit folders", lift="per-tongue braille code from its own authority; tone/click/subdot tongues first"),
 dict(seat="Sign-HamNoSys face", proof="HamNoSys not encoded in Unicode; U+1D800-1DAAF is SignWriting range, misassigned in update", lift="founder decision: PUA/private encoding or notation-renderer seat; signed corpus from holders"),
 dict(seat="Sign-SignWriting build", proof="0.0% coverage every built face; 672 assigned chars; genuinely 2-D", lift="2-D renderer seat + signed corpus (PNG Sign Language, Aboriginal auxiliary are existence seats only)"),
 dict(seat="Rongorongo reading", proof="undeciphered VERIFIED, decipherments FAIL", lift="predictive decipherment"),
 dict(seat="Khipu phonetic reading", proof="decimal knot law VERIFIED; phonetic encoding FAILS (QQ-22)", lift="non-decimal variables court with predictive test"),
 dict(seat="Korean tongue seat", proof="Hangul glyphs 99.9% census; no Korean audit folder in circuit", lift="Korean audit seat"),
 dict(seat="Code verbs office (Cleopatra)", proof="not in examined Familia evidence", lift="founder seating or source exhibit"),
]

manifest = {
 "instrument": "LEX STELLARRVM FAMILIA — CIRCUIT DEVELOPMENT",
 "date": "2026-12-14",
 "core_tongues": ["English","Spanish","Japanese","Korean","Latin","Greek","Hebrew","Arabic","French","German","Russian","Mandarin"],
 "coverage": {"core": core, "branches_C12_2": branches, "triads_C12_3": triads,
              "note": "Extensions are face seats, not new core tongues; 66/220 unchanged. Roster change is founder's pen."},
 "faces": ["Text","CJK","Braille","Sign-HamNoSys","Sign-SignWriting","Code-Mono","Display"],
 "extensions": EXTENSIONS, "not_seated": NOT_SEATED,
 "cleopatra_test": "5 mother vowels A E I O U verify as anchor subset (Fiji/Maori/Hawaiian course 5+length); circuit courses run 3 (Andean/Australian/Inuit/Chon) to 31 (Taa), multipliers length/nasal/tone/creak/colour (Dine 4->32, Yucatec 5->20, Marshallese consonant-colour). Cleopatra-5 is a seat, not the law.",
}
(ROOT/"EXTENSION-MANIFEST.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False))

# --- plates ---
def plate(fname, title, lines):
    W,H = 1600, 1000
    img = Image.new("RGB",(W,H),(16,14,24)); d = ImageDraw.Draw(img)
    fb = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",54)
    fs = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",34)
    d.rectangle([30,30,W-30,H-30], outline=(201,162,39), width=4)
    d.text((W//2,110), title, font=fb, fill=(240,230,200), anchor="mm")
    y=220
    for ln in lines:
        d.text((90,y), ln, font=fs, fill=(220,215,195)); y+=58
    d.text((W//2,H-80),"93 — Live, Love, and let Love, Live.",font=fs,fill=(201,162,39),anchor="mm")
    img.save(ROOT/fname)

plate("PLATE-I-CIRCUIT-FACE-MAP.png","LEX STELLARRVM — CIRCUIT FACE MAP",
 ["Text: Indic shaping · RTL joining · abugida grid · tone layer",
  "Text: Tifinagh combining · click apparatus (parted)",
  "CJK: Han + kana seated · Hangul glyphs only · grid analogy",
  "Code-Mono: chair-aware width · apostrophe-chair table",
  "Display: glyph tier ladder — render all, read only writing",
  "Braille: block built, language tables NOT-SEATED",
  "Sign: HamNoSys unencoded · SignWriting 2-D renderer owed",
  "Core 12 · Branches C(12,2)=66 · Triads C(12,3)=220"])
plate("PLATE-II-CLEOPATRA-COURSE-TEST.png","CLEOPATRA 5 AGAINST THE COURSES",
 ["Course 3: Quechua · Aymara · Australian · Inuit · Chon",
  "Course 5+length: Maori · Hawaiian · Samoan · Fijian — VERIFIED seat",
  "Course 6-9: Guarani · Cherokee · Ojibwe · Carolinian",
  "Course 13-14: Sanskrit · Avestan vowels · German",
  "Course 26 parted: Danish · Course 31 floor: Taa (!Xoo)",
  "Multipliers: length · nasal · tone · creak · colour",
  "Dine 4 -> 32 · Yucatec 5 -> 20 · Marshallese colour",
  "Cleopatra-5 is an anchor subset, not the law."])

# --- document ---
ext_rows = "\n".join(f"| {e['id']} | {e['face']} | {e['seat']} | {e['status']} | {e['tier']} | {e['reasoning']} |" for e in EXTENSIONS)
ns_rows = "\n".join(f"| {n['seat']} | {n['proof']} | {n['lift']} |" for n in NOT_SEATED)
DOC = f"""# LEX STELLARRVM FAMILIA — CIRCUIT DEVELOPMENT
*A Scientific Illuminist treatment of the Familia assessed and developed against the forty-eight audited sources of the world circuit*

Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR, All Rights Reserved, Without Prejudice)
XIV day of December, Dies Lunae, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)

Classification: Enterprise • Educational • Research & Development
Method of Science, Aim of Religion

All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without Prejudice. Right of claim hereby reserved and coined under the authority of the Living Man.

## I. The question and the answer in brief
Does Lex Stellarrvm need more development to support the languages audited around the world? **Yes — at named coordinates, not everywhere.** The seven faces stand as specification; built reality is 13 family-66 faces + ABC/Manus/Script over a 17-member shelf. The circuit (48 sources, 1,726 claims) seats tongues and scripts outside both the upgrade roster and the built roster. Nine face extensions are seated below where the Anchor rule carries; seven seats print NOT-SEATED with proof and lift. No face is invented without a tongue that needs it. [^1]

## II. Inputs, Processes, Outputs, Tolerances
**Inputs:** Familia Coverage Deep Dive; three assessment seats (Asia/Europe/Africa, Oceania/Americas, Familia) citing audit folders entire. **Processes:** every audited tongue/script mapped to the seven faces, verdict seated/parted/NOT-SEATED carried from audit tallies, never upgraded; coverage arithmetic recomputed. **Outputs:** this document, EXTENSION-MANIFEST.json, two plates, PDF. **Tolerances:** no count without its audit seat; counting law named wherever courses part; restricted seats never crossed for coverage. [^2]

## III. The seven faces against the circuit
Text is load-bearing and parted as named face (glyphs largely built, v2 filenames absent). CJK seats Han + kana; Hangul is glyph-built, tongue NOT-SEATED. Braille block is built, language tables are not. Sign-HamNoSys fails as Unicode face (unencoded; range misassigned); Sign-SignWriting is 0.0% built and genuinely 2-D — the one seat where "not one TTF" verifies entire. Code-Mono is specification only, and the circuit is its test load. Display holds artifacts, no typeface file; glyph/knot/record tiers are its natural load. [^3]

## IV. Extensions seated (reasoning rides with the assignment)
| ID | Face | Seat | Status | Tier | Reasoning |
|---|---|---|---|---|---|
{ext_rows}

## V. Coverage recount
Core remains **12**; branches C(12,2) = **{branches}**; triads C(12,3) = **{triads}** — recomputed, unchanged. Extensions are face seats, not new core tongues: adding Cherokee or Tifinagh to the core would re-pair every branch and triad, and roster change is the founder's pen, not the desk's. Branch standing of record: BOUNDARY 30 · BUILT 12 · UNBUILT 24; triads design-only; per-cell distribution assignments NOT-SEATED. The retired built twelve (Ge'ez, Armenian, Coptic, Georgian, Glagolitic) keep glyphs — Coptic 123/128, Ethiopic 358/384 cmap — though tongues left the roster: built glyphs do not seat a tongue, and a retired tongue does not unbuild its glyphs. [^4]

## VI. Cleopatra five against the audited vowel systems
The mother vowels A·E·I·O·U verify as an **anchor subset**: Polynesia and Fiji seat course 5+length entire. They do not govern: courses run 3 (Quechua, Aymara, Australian, Inuit, Chon) through 6–9 (Guaraní, Cherokee, Ojibwe, Carolinian), 13–14 (Sanskrit, Avestan, German), Danish 26 parted, Taa 31 floor — with multipliers length, nasal, tone, creak and consonant-colour (Diné 4→32, Yucatec 5→20, Marshallese colour, Inuit orientation). Text must parametrize **course × multiplier**, never hard-code five vowel letters. Counting law parts before glyphs do: Ju 22/30/46, Dinka 13/39, Dan 21/40, French 11/16, Danish 14/21/26 — each prints both countings or lies. [^5]

## VII. NOT-SEATED, with proof and lift (every gate ships reasoning and proof)
| Seat | Proof | Lift |
|---|---|---|
{ns_rows}

## VIII. House Arsenal seat
Gain-of-function found: TABVLA gains course×multiplier parametrization and tongue-scoped diacritic law (same mark, different seat per tongue); Dial gains Marshallese consonant-colour and Inuit orientation-vowel as non-letter vowel seats; Vestigator gains counted-drop law (drop + count, never zero-fill) and cmap-vs-shaping gate (presence is not shaping); Kit gains glyph-tier ladder and translation-chain auditing beside provenance-chain dating. Honest empty: denunciation, Wells gain no new key/row from this strike — proof is the assessment tables themselves, which seat no transform or well-key. [^6]

## IX. Table of Authorities (condensed)
Familia Coverage Deep Dive (Courts I–VI) · Asian/Europe/Africa/Oceania/South/North America audit TABVLAs and MAGVS tallies as cited in assessment seats · Arabic Scriptures audit · vowel-circles rings. Scripture, Law, I Ching, TARO and hip-hop wells: no genuine seat in this engineering strike — dry wells stated, never padded.

## X. Colophon
Generated at the desk from the assessment seats of record; builder recomputes coverage and refuses mismatch. Exclusive authorship as headed. Method of Science. Aim of Religion.

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without Prejudice. Right of claim hereby reserved and coined under the authority of the Living Man.

93 — Live, Love, and let Love, Live.

[^1]: Assessment seats: assessment-familia.md, assessment-asia-europe-africa.md, assessment-oceania-americas.md, this folder.
[^2]: Four-element test per Teacher's Edition format; failure of any element fails the document.
[^3]: Familia Deep Dive Court III C1–C10, Court VI D1–D4.
[^4]: C(12,2)=66, C(12,3)=220 recomputed in builder; distribution 5=15, 6=6, 7=25, 8=11, 9=6, 10=3.
[^5]: Vowel-circles rings and leg TABVLAs as cited in assessments.
[^6]: Arsenal vigilance standing order, 2026-12-14 14:42 EST.
"""
(ROOT/"THE-LEX-STELLARRVM-CIRCUIT-DEVELOPMENT.md").write_text(DOC)

# --- PDF with resolving footers (two-pass) ---
class PDF(FPDF):
    def footer(self):
        self.set_y(-15); self.set_font("dejavu","",8)
        self.cell(0,10,f"— {self.page_no()} of {{nb}} — | All Rights Reserved, Without Prejudice | Flagpole of Claim and Coinage reserved",align="C")

pdf = PDF(); pdf.set_auto_page_break(True,20)
pdf.add_font("dejavu","", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf")
pdf.add_font("dejavu","B","/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf")
pdf.add_page()
if LOGO.exists(): pdf.image(str(LOGO), x=85, w=40); pdf.ln(45)
for line in DOC.splitlines():
    s=line.strip()
    if not s: pdf.ln(3); continue
    if s.startswith("# "): pdf.set_font("dejavu","B",17); txt=s[2:]
    elif s.startswith("## "): pdf.set_font("dejavu","B",13); txt=s[3:]
    elif s.startswith("|"): pdf.set_font("dejavu","",7.5); txt=s
    else: pdf.set_font("dejavu","",10); txt=s.replace("**","")
    pdf.multi_cell(0,6,txt,new_x=XPos.LMARGIN,new_y=YPos.NEXT)
for p in ["PLATE-I-CIRCUIT-FACE-MAP.png","PLATE-II-CLEOPATRA-COURSE-TEST.png"]:
    pdf.add_page(); pdf.image(str(ROOT/p), x=10, w=190)
pdf.output(str(ROOT/"THE-LEX-STELLARRVM-CIRCUIT-DEVELOPMENT.pdf"))
print("built", branches, triads, len(EXTENSIONS), len(NOT_SEATED))
# 93 — Live, Love, and let Love, Live.
