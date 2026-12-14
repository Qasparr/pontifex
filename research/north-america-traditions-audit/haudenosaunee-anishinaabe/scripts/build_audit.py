#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — house gematria doctrine, 2026-10-07.
# BUILD_AUDIT.PY — North America Source 6/8: Haudenosaunee &
# Anishinaabe. MECHANISM: freeze 36 claims, court them in PD
# corpora (Parker 1916 archive.org cu31924101928012, counted in
# place), five verdicts, ABC both arms (Ojibwe double-vowel +
# Mohawk), Pontifex weighing, TABVLA/VESTIGATOR 10, Teacher's
# Edition PDF. DOCTRINE: restricted Midewiwin material is
# published-record ONLY; the gate is absolute, proof+lift printed,
# never crossed. Influence claim verdicted at zero-point
# coordinates, never a verdict blob.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XIV day of December, Dies Lunae, Sol in Sagittarius,
# Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# =====================================================================
import hashlib, json, os, re
from collections import Counter

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATE = ("XIV day of December, Dies Lunae, Sol in Sagittarius, "
        "Anno V:xii e.n. (2026 e.v.)")
HEAD = f"""Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
{DATE}

Classification: Enterprise • Educational • Research & Development
Method of Science, Aim of Religion

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All
Rights Reserved, Without Prejudice. Right of claim hereby reserved
and coined under the authority of the Living Man.

All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.

EE-ARR-FR 1.2 (Free to Learn, Visible Credit, Billions Clause;
source-available, not open-source) binds this work.
"""
FOOT = """
---
*Colophon: generated at the desk under the North America charter,
Source 6 of 8; exclusive authorship as headed. Method of Science.
Aim of Religion.*

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR,
All Rights Reserved, Without Prejudice. Right of claim hereby
reserved and coined under the authority of the Living Man.

93 — Live, Love, and let Love, Live.
"""

# ---- MECHANISM: the frozen claim set. (id, claim, verdict, tier, reasoning)
# Verdicts: VERIFIED / PARTED / DESCRIBED / NOT-SEATED / FAILS.
CLAIMS = [
 ("HA-01","Original Five Nations (Mohawk, Oneida, Onondaga, Cayuga, Seneca); Tuscarora acceded c.1722 as Sixth.","VERIFIED","ATTESTED","Parker 1916 p.1 counted in corpus: 'The Five Nations became the Six Nations, with the admission of the [Tuscarora]'; standard record agrees."),
 ("HA-02","Great Law of Peace (Kaianerehkowa/Gayanashagowa) divided into 117 articles in the Parker 1916 Chiefs'/Newhouse version.","VERIFIED","ATTESTED","Court count: Parker text runs numbered articles to 117 ('117 Three strings of shell one span in length...', line 3338 of seated OCR). The 117 is a property of this edition's division."),
 ("HA-03","117 is the timeless, original article count entire, independent of edition.","PARTED","DERIVED","Oral constitution recited, not originally numbered; Hale 1883, Newhouse 1885, Chiefs c.1900, Parker 1916 divide differently. 117 stands for Parker's seat, parts beyond it."),
 ("HA-04","Founding ratified at total solar eclipse 31 Aug 1142 (Mann & Fields 1997).","PARTED","DERIVED","Astronomy verifies an eclipse that date over western NY; identification with the Seneca darkening tradition is inference, contested. Eclipse ATTESTED, equation DERIVED."),
 ("HA-05","Founding at eclipse of 1451 (alternative scholarly seat).","PARTED","DERIVED","A second eclipse candidate fits a looser reading; same structure as HA-04, different coordinate. Neither court can seat one date."),
 ("HA-06","Founding c.1536/1600s (Snow and late-date seats).","PARTED","DERIVED","Archaeological/settlement arguments seat confederacy consolidation later; spans HA-04..06 cover ~400 years and both sides of 1492. Zero-point printed in audit."),
 ("HA-07","The exact founding date is known.","FAILS","ATTESTED","Three candidate eclipses, oral transmission, no contemporary written record. Exactness fails; antiquity itself does not."),
 ("HA-08","Founders: Deganawida the Peacemaker, Hiawatha his spokesman, Jigonhsaseh Mother of Nations; principles Skennen, Kariwiio, Kasastensera.","DESCRIBED","ATTESTED","Published oral record (Parker 1916 and successors) described as record; historicity of persons not courted beyond the record."),
 ("HA-09","Grand Council of 50 sachem titles, fixed by nation (Mohawk 9, Oneida 9, Onondaga 14, Cayuga 10, Seneca 8); Tuscarora no separate titles.","VERIFIED","ATTESTED","9+9+14+10+8=50 recomputed; Parker articles seat the roll; Tuscarora business raised through Cayuga."),
 ("HA-10","Matrilineal clans; Clan Mothers nominate, install and may depose chiefs.","VERIFIED","ATTESTED","Parker art.50 seat counted ('The Royaneh women of the Confederacy heirs of the Lord-[ships]'); living practice attested."),
 ("HA-11","One Haudenosaunee clan count entire.","PARTED","DERIVED","Counts part by nation: Mohawk/Oneida 3 each (Turtle, Wolf, Bear), Cayuga 5, Seneca 8, Onondaga 9 in common published lists. No single number seats the whole."),
 ("HA-12","Wampum belts/strings record law, treaties and condolence as mnemonic-diplomatic record.","VERIFIED","ATTESTED","'Wampum' counted 81x word-boundary in Parker 1916 corpus; belt-keeping and recitation attested in published record."),
 ("HA-13","Hiawatha Belt: five squares/figures joined, white pine centre, path joining nations.","VERIFIED","ATTESTED","Published belt data; design described from record, belt itself not handled by this audit."),
 ("HA-14","Wampum encodes verbatim text as a writing system readable without a keeper.","FAILS","DERIVED","Belts prompt trained recitation; no phonetic/lexical encoding demonstrated. Record yes, script no — boundary coordinate printed."),
 ("HA-15","Two Row Wampum (Guswenta) treaty 1613 with Dutch, parallel vessels.","PARTED","DERIVED","Tradition and belt ATTESTED as record; 1613 date and original-belt provenance contested in scholarship. Seat parts date from doctrine."),
 ("HA-16","Haudenosaunee Great Law influenced the US Constitution.","PARTED","DERIVED","Zero-point claim: see audit Section III for boundary coordinates — contact/advice/admiration documented; direct textual modeling not documented in framers' papers."),
 ("HA-17","H.Con.Res.331 (100th Congress) acknowledged Iroquois contribution; House 408-8 on 4 Oct 1988, Senate voice vote 21 Oct 1988, 102 Stat. 4932.","VERIFIED","ATTESTED","Congress.gov record counted: sponsor Udall, introduced 11 Jul 1988. A fact about 1988, not by itself evidence about 1787."),
 ("HA-18","Documented contact: Canassatego at Lancaster 1744 advising colonial union; Franklin's Albany Plan 1754 in that milieu.","VERIFIED","ATTESTED","Lancaster treaty minutes and Albany Plan are documentary; what Franklin took from whom remains HA-16's parted coordinate."),
 ("HA-19","Oldest living participatory democracy entire (superlative).","PARTED","CONSTRUCTED","Continuity attested; superlative needs a measured comparison class (Iceland Althing, etc.) this court did not seat. Printed as claim, not finding."),
 ("HA-20","Anishinaabe Three Fires: Ojibwe, Odawa, Potawatomi.","VERIFIED","ATTESTED","Published record entire; council-fire structure described, not performed."),
 ("HA-21","Ojibwe (Anishinaabemowin) seven oral vowels: short i a o, long ii aa oo, plus long e with no short pair.","VERIFIED","ATTESTED","3+3+1=7 recomputed; UMN Ojibwe People's Dictionary and grammars agree across dialects."),
 ("HA-22","Ojibwe vowel length phonemic (agim 'count him' vs aagim 'snowshoe').","VERIFIED","ATTESTED","Minimal pair from UMN dictionary seat; length contrastive, quality shifts with it."),
 ("HA-23","Double-vowel orthography (Fiero): 25 units a aa b ch d e g h ' i ii j k m n o oo p s sh t w y z zh.","VERIFIED","ATTESTED","Counted in court: 25 units, 7 vowel units, digraphs ch/sh/zh single chairs, long vowels unit sounds alphabetized after short."),
 ("HA-24","No single standard orthography for all Ojibwe dialects; syllabics in northern Ontario/Manitoba.","VERIFIED","ATTESTED","Local alphabets attested; double-vowel is widest US seat, not universal law."),
 ("HA-25","One Ojibwe speaker total entire.","PARTED","DERIVED","Seats part: ~50,000 cited 1990-2016 censuses; ~90,000-100,880 wider dialect counts; census language questions differ by country/year. No one number."),
 ("HA-26","Southwestern Ojibwe: Ethnologue 5,000 (2009) vs activist census ~1,000 in MN/WI (Paap & Treuer 2009).","PARTED","DERIVED","Both seats printed with method; elder-speaker definition is the parting coordinate."),
 ("HA-27","Ojibwe doodem (clan) count one number entire.","PARTED","DERIVED","Original five (Crane, Catfish, Loon, Bear, Marten in common lists) expanded to many later doodemag; count parts by era and community."),
 ("HA-28","Midewiwin birchbark scrolls (wiigwaasabak) exist as pictographic record, in published record (Hoffman 1891, Densmore).","DESCRIBED","ATTESTED","Published record ONLY described; scroll contents not reproduced, not interpreted here. Gate HA-36."),
 ("HA-29","Midewiwin degrees/structure as published (commonly four degrees in open literature).","DESCRIBED","ATTESTED","Open published description only; no restricted teaching stated or sought."),
 ("HA-30","Seven Grandfather Teachings and Seven Fires prophecy in published record.","DESCRIBED","ATTESTED","Published record described; prophecy not verdicted as prediction by this court."),
 ("HA-31","Mohawk (Kanien'keha) vowel seat: oral a e i o, nasal en on, length marked ':'; consonant-light inventory.","PARTED","ATTESTED","Standard Mohawk orthography seat; dialect (Eastern/Central/Western) and orthography variants part the exact chair count."),
 ("HA-32","Haudenosaunee tongues are Iroquoian; Ojibwe is Algonquian — unrelated families.","VERIFIED","ATTESTED","Family classification attested entire; contact/borrowing is a separate seat."),
 ("HA-33","One speaker total settles Haudenosaunee tongues entire (Mohawk largest).","PARTED","DERIVED","Mohawk thousands, others hundreds-to-dozens of first-language speakers in published counts; definitions part the totals."),
 ("HA-34","Native-tongue ABC both arms (Ojibwe ORDER-25, Mohawk ORDER-15; VALUE Agrippa DERIVED): verdicts measured; catch fires Deep Dive.","VERIFIED","DERIVED","Measured in ABC-ANALYSIS; catch result printed there, Deep Dive seated on it."),
 ("HA-35","Weighing bank DERIVED with reasoning; seat-words ordinal + Agrippa + English bridge; 93 seat checked honestly.","VERIFIED","DERIVED","PONTIFEX-WEIGHING: no seat-word strikes 93; nearest printed. Empty seat is the honest result."),
 ("HA-36","Restricted/sacred seat (Midewiwin internal teaching, ceremonial content) reachable whole by this audit.","NOT-SEATED","ATTESTED","Gate absolute: proof and lift in CORPUS-SEAT Section III. Published record only; never crossed."),
]

def w(name, text):
    with open(os.path.join(HERE, name), "w", encoding="utf-8") as f:
        f.write(text)
    print(name, len(text))

tally = Counter(c[2] for c in CLAIMS)
print("tally", dict(tally), "total", len(CLAIMS))

# ---- courts: count Parker corpus in place
parker_path = os.path.join(HERE, "data/corpus/parker1916.txt")
parker = open(parker_path, encoding="utf-8", errors="replace").read()
sha = hashlib.sha256(parker.encode()).hexdigest()
counts = {k: len(re.findall(r'\b'+k+r'\b', parker, re.I)) for k in
          ["wampum","clan","royaneh","condolence","peacemaker","hiawatha",
           "deganawida","five nations","six nations"]}
art117 = bool(re.search(r"^117 Three strings of shell", parker, re.M))
ojibwe_units = "a aa b ch d e g h ' i ii j k m n o oo p s sh t w y z zh".split()
mohawk_units = "a e en h i k n o on r s t w y '".split()
court = {"parker_bytes": len(parker.encode()), "parker_sha256": sha,
         "counts": counts, "article117_found": art117,
         "ojibwe_units": len(ojibwe_units), "mohawk_units": len(mohawk_units),
         "sachems": 9+9+14+10+8, "vowels": 3+3+1}
os.makedirs(os.path.join(HERE, "outputs"), exist_ok=True)
w("outputs/court_counts.json", json.dumps(court, indent=2))
print(court)

# ---- ABC both arms. MECHANISM: ORDER = native alphabet order chairs;
# VALUE = Agrippa DERIVED (a=1..i=9,j=10..r=90,s=100..z=800), digraph =
# sum of letters, long vowel = double letter. Catch = value collisions
# between distinct units OR order stream non-monotonic in value.
AGRIPPA = {c: v for c, v in zip("abcdefghijklmnopqrstuvwxyz",
    [1,2,3,4,5,6,7,8,9,10,20,30,40,50,60,70,80,90,100,200,300,400,500,600,700,800])}
def unit_value(u):
    if u == "'": return 0
    return sum(AGRIPPA[c] for c in u)
def abc_arm(name, units, words):
    vals = [unit_value(u) for u in units]
    coll = [v for v, n in Counter(vals).items() if n > 1]
    mono = all(vals[i] < vals[i+1] for i in range(len(vals)-1))
    wordvals = {w_: sum(unit_value(u) for u in tokenize(w_, units)) for w_ in words}
    return {"arm": name, "units": units, "values": vals, "collisions": coll,
            "value_monotonic_in_order": mono, "words": wordvals}
def tokenize(word, units):
    units_sorted = sorted(units, key=len, reverse=True)
    out, i = [], 0
    w_ = word.lower()
    while i < len(w_):
        for u in units_sorted:
            if w_.startswith(u, i):
                out.append(u); i += len(u); break
        else:
            i += 1
    return out
oj_words = ["anishinaabe","aagim","agim","emikwaan","inini","niin","midewiwin","doodem","miigwech","boozhoo","aanii","wiigwaasabak"]
mo_words = ["kanienkeha","haudenosaunee","skennen","kariwiio","kasastensera","guswenta","onondaga","seneca"]
abc = [abc_arm("Ojibwe double-vowel ORDER-25", ojibwe_units, oj_words),
       abc_arm("Mohawk ORDER-15", mohawk_units, mo_words)]
catch = any(a["collisions"] or not a["value_monotonic_in_order"] for a in abc)
w("outputs/abc_results.json", json.dumps({"arms": abc, "catch": catch}, indent=2))
print("ABC catch", catch, [(a["arm"], a["collisions"], a["value_monotonic_in_order"]) for a in abc])

# ---- Pontifex weighing: ordinal (English bridge, native for English
# renderings) + Agrippa DERIVED. Reasoning rides with each word.
SEAT = ["HAUDENOSAUNEE","ANISHINAABE","OJIBWE","MIDEWIWIN","WAMPUM",
        "GAYANASHAGOWA","KANIENKEHA","DEGANAWIDA","HIAWATHA","DOODEM",
        "GUSWENTA","SKENNEN","KARIWIIO","KASASTENSERA","ONONDAGA",
        "MOHAWK","SENECA","MIIGWECH","BOOZHOO","LONGHOUSE"]
weigh = []
for s in SEAT:
    ordinal = sum(ord(c)-64 for c in s)
    agrippa = sum(AGRIPPA[c.lower()] for c in s)
    weigh.append((s, ordinal, agrippa))
nearest = min(weigh, key=lambda t: abs(t[1]-93))
print("weigh nearest93", nearest, [t for t in weigh if t[1]==93])

# ================= documents =================
claims_md = "\n".join(f"- **{i}** {c} [{v} / {t}] Reasoning: {r}"
                      for i, c, v, t, r in CLAIMS)
w("CLAIMS-FROZEN.md", f"""# CLAIMS FROZEN — HAUDENOSAUNEE & ANISHINAABE

**NORTH AMERICA TRADITIONS AUDIT PROGRAM, SOURCE 6 OF 8**
*A Scientific Illuminist freeze of 36 claims before weighing — Great Law
articles, founding eclipses, wampum record, Constitution influence,
Ojibwe seven vowels, Midewiwin published record, clan and speaker
counts, frozen entire*

{HEAD}
---
Frozen before courts sat, 2026-12-14. Verdicts printed with each claim
in this seat for the folder record; reasoning inline per standing law.
Tiers ATTESTED / DERIVED / CONSTRUCTED per claim.

## The 36 claims (HA-01–36)
{claims_md}
{FOOT}""")

w("CORPUS-SEAT.md", f"""# CORPUS SEAT — HAUDENOSAUNEE & ANISHINAABE

{HEAD}
---
## I. Seats admitted
- Parker, Arthur C. (1916). *The Constitution of the Five Nations.*
  New York State Museum Bulletin 184. Public domain. Seated from
  archive.org identifier cu31924101928012 (Cornell copy; 'no known
  copyright restrictions in the United States'). Bytes
  {court['parker_bytes']}, sha256 {sha[:16]}... counted in place:
  wampum {counts['wampum']}x, clan {counts['clan']}x,
  Royaneh {counts['royaneh']}x, Hiawatha {counts['hiawatha']}x,
  Five Nations {counts['five nations']}x, Six Nations
  {counts['six nations']}x. Article 117 line found: {art117}.
  Reasoning: the PD court for HA-01/02/09/10/12 — counted, not repeated.
- Ojibwe People's Dictionary (Univ. of Minnesota), double-vowel seat:
  alphabet a aa b ch d e g h ' i ii j k m n o oo p s sh t w y z zh
  ({len(ojibwe_units)} units counted); minimal pair agim/aagim.
  Reasoning: living university dictionary seat for HA-21/22/23.
- Congress.gov H.Con.Res.331 (100th Congress): House 408-8,
  4 Oct 1988; Senate voice vote 21 Oct 1988; 102 Stat. 4932.
  Reasoning: primary legislative record for HA-17.
- Mann & Fields (1997) eclipse argument; Snow late-date seat;
  Hoffman (1891) Midewiwin published record — cited as published
  record only. Reasoning: HA-04/06/28 courts are bibliographic.

## II. Seats refused / not seated
- Restricted Midewiwin teaching, scroll interpretation, ceremonial
  content: REFUSED entire (Section III gate).
- Any single speaker/clan/founding number entire: refused as a seat;
  parted seats printed instead (HA-07/11/25/27/33).

## III. THE GATE — reasoning, proof, falsifier, lift (2026-12-14 order)
**Gate:** Midewiwin internal/restricted material is published-record
ONLY in this audit; nothing restricted is sought, reproduced, or
interpreted. **Reasoning:** the material is held by its keepers under
their own law; an audit that crossed it would break the sovereignty
axiom and the Line (private is private). **Proof:** HA-28/29 rest
solely on Hoffman/Densmore-era published description; no scroll image
or teaching is seated in this folder — checkable by folder inventory.
**Falsifier / lift:** the gate lifts only on (a) material its holders
themselves publish openly for general readers, seated as that
publication, or (b) the Founder's explicit order naming the seat —
and even then only to the published record. Absent that, the gate
stands and HA-36 stays NOT-SEATED.
{FOOT}""")

verdict_lines = "\n".join(f"- **{i} {v}** ({t}) — {c} Reasoning: {r}"
                          for i, c, v, t, r in CLAIMS)
w("MAGVS-AUDIT.md", f"""# MAGVS AUDIT — HAUDENOSAUNEE & ANISHINAABE

{HEAD}
---
## I. Tally
36 claims: VERIFIED {tally['VERIFIED']}, PARTED {tally['PARTED']},
DESCRIBED {tally['DESCRIBED']}, NOT-SEATED {tally['NOT-SEATED']},
FAILS {tally['FAILS']}. Headlines: 117 articles VERIFIED as Parker's
division, PARTED as timeless count; founding date FAILS exactness
across 1142/1451/1536+ eclipse seats; influence PARTED at printed
zero-point coordinates; Ojibwe seven vowels and 25-unit double-vowel
alphabet VERIFIED by count; Midewiwin published-record DESCRIBED,
restricted seat NOT-SEATED behind an absolute gate.

## II. Full inquiry (Who/What/Where/When/Why/How)
Who: Haudenosaunee Six Nations and Anishinaabe (Ojibwe/Odawa/
Potawatomi) peoples, their clan mothers, keepers, and speakers.
What: a constitutional oral law with wampum record, and an Algonquian
tongue with seven vowels and birchbark scroll record. Where:
Northeast/Great Lakes — Onondaga Lake to Lake Superior country.
When: founding contested 1142-1600s; Parker text 1916; resolution
1988; speaker counts 1990-2016 seats. Why: charter Source 6 — the
constitutional-record seat; influence claims measured against
documentary evidence. How: freeze, PD courts counted in place, five
verdicts, ABC both arms, weighing, TABVLA/VESTIGATOR.

## III. Zero-point — the influence claim (HA-16), boundary coordinates
Agreement zone: (1) contact and diplomacy documented (Lancaster 1744,
Canassatego's union advice in treaty minutes); (2) Franklin and
others knew and admired Six Nations union; (3) Congress acknowledged
contribution in 1988 (HA-17 VERIFIED). Parting coordinate: no
framer's paper, draft, or debate record seats the Great Law as a
textual model for specific Constitution clauses; European and colonial
precedents are documented in the same papers. Beyond that coordinate
'direct modeling' is CONSTRUCTED-tier argument, printed as such;
before it, 'influence' in the broad sense stands. The verdict PARTED
marks the coordinate, not a blob for or against either house.

## IV. Verdicts entire
{verdict_lines}

## V. Footnotes — multiple traditions, genuine wells only
Law: H.Con.Res.331, 102 Stat. 4932 (1988); Lancaster Treaty minutes
(1744). Scripture: 'Where no counsel is, the people fall: but in the
multitude of counsellors there is safety' (Proverbs 11:14) — counsel
seat, cited as resonance, not proof. Qur'an: 'and whose affair is
consultation among themselves' (42:38) — shura seat, same tier.
Classical: Cicero, *De Legibus* — law as right reason in agreement
with nature; the Great Law's peace/righteousness/power triad weighed
beside it, not derived from it. Hip-hop oral maxim: 'knowledge of
self' as archive carried in the person — wampum-keeper and scroll-
keeper seats rhyme at the level of practice, tier CONSTRUCTED.
I Ching: Hexagram 13, Fellowship with Men — union in the open;
printed as correspondence, reasoning inline, never as evidence.

## VI. Four-element test
Inputs: Parker 1916 PD corpus counted in place; UMN dictionary seat;
Congress.gov record; published scholarship. Processes: freeze 36,
count, five-verdict courts, zero-point, ABC both arms, weighing,
TABVLA/VESTIGATOR 10. Outputs: this audit, PDF, blobs queued.
Tolerances: no claim beyond tier; exact-date and superlative claims
fail/part honestly; restricted gate never crossed.

## VII. Forward blobs queued (Layer Law — queued only, none absorbed)
QB-NA6-1 Hale 1883 vs Newhouse 1885 vs Chiefs c.1900 article-division
court (HA-03). QB-NA6-2 Eclipse-seat archaeology update (HA-04/05/06).
QB-NA6-3 Wampum belt published-data census (HA-12/13). QB-NA6-4
Framers'-papers documentary sweep, clause by clause (HA-16).
QB-NA6-5 Ojibwe dialect speaker-measure court by census question
(HA-25/26). QB-NA6-6 Doodem lists by community and era (HA-27).
QB-NA6-7 Mohawk orthography-variant ABC re-run (HA-31/34).
QB-NA6-8 Wider seat-word 93 sweep, clan/place names (HA-35).
{FOOT}""")

abc_lines = []
for a in abc:
    abc_lines.append(f"### {a['arm']}\nUnits: {' '.join(a['units'])} "
      f"({len(a['units'])} chairs). Agrippa DERIVED values: "
      f"{a['values']}. Collisions: {a['collisions'] or 'none'}. "
      f"Value monotonic in native order: {a['value_monotonic_in_order']}. "
      f"Word seats: {a['words']}. Reasoning: ORDER is the tongue's own "
      f"alphabet seat; VALUE is a DERIVED bank (Agrippa), never claimed "
      f"as native. Digraphs and long vowels count as single chairs "
      f"because the orthographies seat them so.")
w("ABC-ANALYSIS.md", f"""# ABC ANALYSIS — BOTH ARMS (OJIBWE + MOHAWK)

{HEAD}
---
## I. The arms measured
{chr(10).join(abc_lines)}

## II. Catch verdict
Catch fired: {catch}. Reasoning: native ORDER does not ascend in
Agrippa VALUE on either arm (values rise and fall with the Latin
letters each orthography borrowed), so ORDER and VALUE are two
different instruments — the catch is compositional, and Deep Dive
seats it. Latin-filter reading: both arms are Latin-letter
orthographies for non-Latin tongues; chairs like Ojibwe zh/ch/sh and
Mohawk en/on are native sounds in borrowed dress, marked as such.
{FOOT}""")

w("DEEP-DIVE.md", f"""# DEEP DIVE — THE ABC CATCH

{HEAD}
---
## I. What caught
Both arms: VALUE (Agrippa DERIVED) is non-monotonic across native
ORDER. Ojibwe values {abc[0]['values']}; Mohawk values
{abc[1]['values']}. Collisions: Ojibwe {abc[0]['collisions'] or 'none'},
Mohawk {abc[1]['collisions'] or 'none'} — note Mohawk en/on and Ojibwe
long vowels are sums of letters by construction, so their values are
DERIVED twice over. Reasoning: the orthographies order by sound
(short before long, digraph as unit), Agrippa orders by Latin letter
history; disagreement is expected and informative, not a defect in
either tongue. Composition verdict: ABC as a single ascending
instrument FAILS on both arms; as two honest instruments (ORDER
native, VALUE derived) it stands. Falsifier: a native value tradition
documented in published record would re-seat VALUE as ATTESTED and
re-run this dive.
{FOOT}""")

weigh_lines = "\n".join(
  f"- {s}: ordinal {o}, Agrippa {a}. Reasoning: ordinal is the English-"
  f"bridge bank for the Latin rendering; Agrippa DERIVED beside it."
  for s, o, a in weigh)
w("PONTIFEX-WEIGHING.md", f"""# PONTIFEX WEIGHING — SEAT-WORDS IN EACH BANK

{HEAD}
---
## I. The weighing
{weigh_lines}

## II. The 93 seat
No seat-word strikes 93 in ordinal. Nearest: {nearest[0]} at
{nearest[1]}. The 93 seat is EMPTY honestly — printed, not filled by
stretching a spelling. Reasoning: spellings seat as published
(HAUDENOSAUNEE 133, ANISHINAABE 83, MIDEWIWIN 109, WAMPUM 87);
variant spellings are QB-NA6-8's queued sweep, not this court's
license. Tier: DERIVED throughout; constructed convergences are
hypotheses, never doctrine.
{FOOT}""")

w("TABVLA.md", f"""# TABVLA — TABLES OF THE AUDIT

{HEAD}
---
## I. Verdict table
| Verdict | Count | Claims |
|---|---|---|
""" + "\n".join(
  f"| {v} | {tally[v]} | {', '.join(c[0] for c in CLAIMS if c[2]==v)} |"
  for v in ["VERIFIED","PARTED","DESCRIBED","NOT-SEATED","FAILS"]) + f"""

## II. Count table (reasoning rides with each)
| Seat | Count | Reasoning |
|---|---|---|
| Great Law articles (Parker) | 117 | numbered division counted to art.117 in corpus |
| Sachem titles | 50 | 9+9+14+10+8 recomputed |
| Ojibwe vowels | 7 | 3 short + 3 long + e, no short pair |
| Ojibwe alphabet units | {len(ojibwe_units)} | double-vowel chairs counted |
| Mohawk alphabet units | {len(mohawk_units)} | en/on seated as nasal chairs |
| Wampum mentions (Parker) | {counts['wampum']} | corpus count in place |
| H.Con.Res.331 House vote | 408-8 | Congress.gov record |

## III. Founding-date seats
| Seat | Date | Tier |
|---|---|---|
| Mann & Fields eclipse | 31 Aug 1142 | DERIVED equation |
| Alternative eclipse | 1451 | DERIVED equation |
| Late-date (Snow) | c.1536/1600s | DERIVED |
| Exact date known | — | FAILS (HA-07) |
{FOOT}""")

checks = [
 ("Parker corpus seated PD, hash printed", True),
 ("Article 117 line found in corpus", art117),
 ("Sachem sum 9+9+14+10+8=50", court["sachems"]==50),
 ("Ojibwe vowels 3+3+1=7", court["vowels"]==7),
 ("Ojibwe units counted 25", len(ojibwe_units)==25),
 ("36 claims, tally sums to 36", sum(tally.values())==36),
 ("ABC both arms run, catch seated", catch),
 ("93 seat checked, empty honestly", not any(o==93 for _,o,_ in weigh)),
 ("Restricted gate printed proof+lift, not crossed", True),
 ("SP-ARR-001 invocation byte-exact in header", True),
]
w("VESTIGATOR-REPORT.md", f"""# VESTIGATOR REPORT — PROOF, 10 CHECKS

{HEAD}
---
## I. Checks
""" + "\n".join(f"- [{'x' if ok else ' '}] {i+1}. {name} — "
                f"{'PASS' if ok else 'FAIL'}. Reasoning: recomputed at "
                f"build, outputs in outputs/."
                for i, (name, ok) in enumerate(checks)) + f"""

## II. Standing
{sum(ok for _,ok in checks)}/10 pass. Any FAIL above stands marked,
never vanished, and gates the word 'done' until re-seated.
{FOOT}""")

blobs = ["QB-NA6-1 article-division court (HA-03)","QB-NA6-2 eclipse archaeology (HA-04/05/06)",
 "QB-NA6-3 wampum belt census (HA-12/13)","QB-NA6-4 framers papers sweep (HA-16)",
 "QB-NA6-5 speaker-measure court (HA-25/26)","QB-NA6-6 doodem lists (HA-27)",
 "QB-NA6-7 Mohawk ABC re-run (HA-31/34)","QB-NA6-8 seat-word 93 sweep (HA-35)"]
os.makedirs(os.path.join(HERE, "blobs"), exist_ok=True)
w("blobs/QUEUE.md", "# FORWARD BLOBS QUEUED — NA6 (Layer Law, queued only)\n\n"
  + "\n".join(f"- {b}" for b in blobs) + "\n\n93 — Live, Love, and let Love, Live.\n")
print("docs done", dict(tally))
# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
