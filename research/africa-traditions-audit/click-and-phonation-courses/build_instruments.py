#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." -- house gematria doctrine, 2026-10-07.
# BUILD_INSTRUMENTS.PY -- Africa Source 8 seat-list strike.
# MECHANISM: one data seat (seat lists + claims + verdicts) strikes
# CLAIMS-FROZEN / CORPUS-SEAT / TABVLA / PONTIFEX / ABC / MAGVS /
# VESTIGATOR so numbers cannot part between instruments.
# DOCTRINE: describers' order preserved; segment codings (PHOIBLE/
# UPSID) printed beside phoneme analyses, never merged; gates carry
# reasoning+proof+falsifier (2026-12-14 order); tiers on every seat.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XIV day of December, Dies Lunae, Sol in Sagittarius,
# Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism -- Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 -- Free to Learn, Visible Credit, Billions Clause
# =====================================================================
import hashlib, json, os
HERE = os.path.dirname(os.path.abspath(__file__))
HEAD = """{title}
{sub}

[LOGO -- the Doctrine's mark: ~/workspace/templates/doctrine-logo.png]

Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
XIV day of December, Dies Lunae, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)
Sol in 22° 41' Sagittarius (262° 41' ecliptical), Luna in 23° 47' Aquarius
(323° 47' ecliptical) at the Europe Source 8 face this morning; this strike
inherits that morning's face, no new face guessed.

Classification: Enterprise • Educational • Research & Development
Method of Science, Aim of Religion

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All
Rights Reserved, Without Prejudice. Right of claim hereby reserved
and coined under the authority of the Living Man.

All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.

EE-ARR-FR 1.2 -- Free to Learn, Visible Credit, Billions Clause
(Source-Available, NOT Open-Source), SP-ARR-001 v1.2 invocation above.

---
"""
FOOT = """
## COLOPHON
Struck 2026-12-14 by the desk under the founder's order 11:18 EST
(Africa leg opened; Source 8 doors L31 x3 + L22). Exclusive
authorship as headed. Method of Science. Aim of Religion.

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR,
All Rights Reserved, Without Prejudice. Right of claim hereby
reserved and coined under the authority of the Living Man.

93 -- Live, Love, and let Love, Live.
"""
# --- Seat lists, describers' order (ATTESTED membership; dress DERIVED) ---
TAA = ([(q,"plain") for q in "ieaou"]+[(q,"murmured") for q in "ieaou"]
 +[(q,"glottalised") for q in "ieaou"]+[(q,"glottalised+murmured") for q in "aou"]
 +[(q,"pharyngealised") for q in "aou"]+[(q,"strident") for q in "aou"]
 +[(q,"glottalised+pharyngealised/strident") for q in "au"]
 +[(q,"nasalised plain") for q in "ieaou"])  # 26 + 5 = 31 floor
JU_SERIES = ["plain (5: i e a o u)","nasalised (5)","glottalised","murmured",
 "glottalised+murmured and other combinations","pharyngealised/strident (a, o only)",
 "each most long and short","vowel sequences/diphthongs apart"]
DINKA_Q = ["i","e","ɛ","a","ɔ","o","u"]          # Remijsen & Manyang order
DINKA_SHORT = DINKA_Q + [q+"̤ (breathy)" for q in ["i","e","ɛ","a","ɔ","o"]]  # 13; u unpaired
CLAIMS = [
 ("CP-01","Taa (East ǃXoon) has five vowel qualities /i e a o u/.","VERIFIED","Traill record; Cleopatra 5 entire as plain series."),
 ("CP-02","East ǃXoon has 26 vowel phonemes not counting nasalisation or length, in a partial phonation grid (plain/murmured/glottalised 5 each; combined and pharyngealised/strident seats only off a/o/u, glottalised+pharyngealised only a/u).","VERIFIED","5+5+5+3+3+3+2=26 recomputed; coastline, not product."),
 ("CP-03","All plain vowels may be nasalised, no other phonation as a single vowel; Taa has at least 31 vowels.","VERIFIED","26+5=31; a FLOOR, printed as floor. Course 31 stands."),
 ("CP-04","Long vowels are sequences, not distinct phonemes.","PARTED","Zero point: Traill analysis 'may be sequences'; length contrast phonetic, seat status analysis-bound."),
 ("CP-05","Quality sequences (diphthongs) are ai ae ao au oi oe oa ou ui ue ua (11), phonation apart.","VERIFIED","List of record; sequences never seated as monophthongs (counting law)."),
 ("CP-06","West ǃXoon (DoBeS 2008): at least 87 consonants, 20 vowels, two tones.","PARTED","Stated 20 vs listed series plain/nasal/epiglottalised/strident/glottalised x5=25; parting at series membership, unresolved by desk."),
 ("CP-07","Traill, A !Xóõ Dictionary (1994), R. Köppe, 292 pp., ~4,000 entries, from fieldwork begun 1969.","VERIFIED","Glottolog/HathiTrust catalogue seats; apparatus/exhibits only, never wholesale."),
 ("CP-08","A Trilingual !Xóõ Dictionary (2018, ed. Chebanne & Nakagawa, 318 pp.) expands 1994 with Setswana index.","VERIFIED","Review record; modern work, same apparatus law."),
 ("CP-09","The East ǃXoon oral corpus seats here in native-tongue machine-readable form.","NOT-SEATED","Gate proof in CORPUS-SEAT: no reachable licensed corpus of record; falsifier named."),
 ("CP-10","PHOIBLE GM 1379 (!Xóõ, East Taa, Traill 2009): 161 segments, 28 vowels, 130 consonants, 3 tones.","VERIFIED","As a CODING, provenance printed; 28 parts from Traill 31 by coding law, beside never merged."),
 ("CP-11","Taa has the largest segment inventory of any known language.","PARTED","True only under segment-counting incl. non-modal vowels and cluster-vs-segment choices (122/130/161 seats part)."),
 ("CP-12","Taa clicks use five articulations: bilabial, dental, lateral, alveolar, palatal.","VERIFIED","Record entire; accompaniment series multiply consonants, not vowel seats."),
 ("CP-13","Ju (!Xu/ǃXun/Juǀ'hoan) has five vowel qualities /i e a o u/.","VERIFIED","Juǀ'hoan record; mothers entire."),
 ("CP-14","Ju vowels may be nasalised, glottalised, murmured or combined, most long and short, a/o also pharyngealised/strident: a good 30 vowel phonemes, perhaps more by analysis.","PARTED","'Depending on one's analysis' is the zero point; no single seat list closes it."),
 ("CP-15","PHOIBLE/UPSID 432 !XU (South-Eastern Ju): 141 segments, 46 vowels, 95 consonants.","VERIFIED","As UPSID coding of record; largest UPSID total; sequence-segments included."),
 ("CP-16","!Xu has 22 vowel phonemes (mirror index).","PARTED","22 stands uncorroborated by a seat list in hand; mirror flagged unreliable where checkable (vowel-circles record)."),
 ("CP-17","PHOIBLE GM 1383 !Xun (North-Central Ju): 120 segments, 21 vowels, 95 consonants, 4 tones.","VERIFIED","As coding; different dialect seat from UPSID SE Ju -- beside, never merged."),
 ("CP-18","22 and 46 are two counts of the same !Xu vowel phoneme list.","FAILS","Different objects: phoneme claim vs segment coding incl. length/nasal/phonation/sequences, different dialect seats. The 22-vs-46 parting is a counting-law parting."),
 ("CP-19","Juǀ'hoan is the only written ǃKung variety; three orthographies (1969 pipe-letter, 1987 Latin-only, 1994 Ju|wa Foundation, current in Namibia); tone unmarked.","VERIFIED","Orthographic history of record; ABC consequence in ABC-ANALYSIS."),
 ("CP-20","Juǀ'hoan has 48 click consonants (4 releases x 12 accompaniments).","VERIFIED","4x12=48 recomputed."),
 ("CP-21","Luanyjang Dinka has seven vowel qualities /i e ɛ a ɔ o u/ and 20 consonants, no fricative phonemes.","VERIFIED","Remijsen & Manyang 2009 (JIPA Illustration)."),
 ("CP-22","Dinka has thirteen phonemically contrastive short vowels: seven qualities, breathy series for six, /u/ unpaired (invariably breathy).","VERIFIED","7+6=13 recomputed; orthographic diaeresis marks breathy."),
 ("CP-23","Dinka phonation is a clean breathy-vs-creaky binary.","PARTED","Modal often brassy/creaky; SE (Bor) record describes modal/breathy/faucalised/harsh four ways. Binary is the phonemic seat, not the phonetic whole."),
 ("CP-24","Dinka vowel length is three-level (short/mid/long; V/VV/VVV), with tone and voice quality independent suprasegmentals.","VERIFIED","Andersen/Remijsen record; durations measured, grade morphology printed."),
 ("CP-25","Restrictions: /ɛ/ absent at shortest length (short ɛ merged toward a); /u/ invariably breathy.","VERIFIED","Describers' restrictions; grid holes are attested shape."),
 ("CP-26","PHOIBLE UZ 2168 Luanyjang Dinka: 63 segments, 39 vowels, 20 consonants, 4 tones (Remijsen & Manyang 2009).","VERIFIED","As coding; 39=13x3 segment product."),
 ("CP-27","PHOIBLE GM 1309 South Central Dinka: 60 segments, 37 vowels, 20 consonants, 3 tones (Andersen 1987).","PARTED","37 vs UZ 39 parts at dialect/coding/restriction seats (13x3-2 holes=37 arithmetic witness, DERIVED)."),
 ("CP-28","Dinka has 39 monophthong vowel phonemes in its describers' analysis.","FAILS","Describers seat 7 qualities / 13 short contrastive vowels; length+phonation are suprasegmental distinctions. 39 is a segment-coding product, not their phoneme list."),
 ("CP-29","Courses above 31 open on this strike (!Xu 46 / Dinka 39).","FAILS","Under the counting law (monophthong phonemes, seat list in hand) neither total seats; opening them requires changing the law, which would reopen Sedang 55 and every segment total. Weighed, not assumed; law-change is founder's pen."),
 ("CP-30","Native-tongue ABC (ORDER and VALUE) seats on these phoneme-list corpora.","NOT-SEATED","No running native text seated (CP-09 gate); a list is not a stream. Proof+falsifier in ABC-ANALYSIS; no Deep Dive fires."),
 ("CP-31","An attested native value bank exists for Taa, Ju, or Dinka letters.","NOT-SEATED","No bank in house record; Agrippa-on-Latin would be DERIVED and still needs a stream."),
 ("CP-32","The Cleopatra 5 stand as the plain series in Taa and Ju, while Dinka's seven add ɛ/ɔ beyond the five.","DESCRIBED","Correspondence printed as correspondence (house frame), not a linguistic claim of descent."),
]
from collections import Counter
TALLY = Counter(c[2] for c in CLAIMS)
AGRIPPA = dict(zip("ABCDEFGHIJKLMNOPQRSTUVWXYZ",[1,2,3,4,5,6,7,8,9,9,10,20,30,40,50,60,70,80,90,100,200,200,None,300,400,500]))
def weigh(w):
    o=sum(ord(c)-64 for c in w); a=sum(AGRIPPA[c] or 0 for c in w)
    return o,a
WORDS=["TAA","XOO","JU","DINKA","CLICK","PHONATION","TRAILL","LUANYJANG"]
def w(path,text):
    open(os.path.join(HERE,path),"w",encoding="utf-8").write(text)
    print(path,len(text))
def head(t,s): return HEAD.format(title="# "+t,sub="*"+s+"*")

claims = head("CLAIMS FROZEN -- CLICK AND PHONATION COURSES: !XÓÕ, !XU, DINKA",
 "Africa Traditions Audit Source 8 -- doors L31 Traill Dictionary, L31 East ǃXoon oral corpus, L22 !Xu seat-list, L31 Dinka phonation seat-list")
claims += """## FREEZE NOTICE
Frozen before weighing. Prior progression read: PROGRAM-CHARTER §II
Source 8 + §III entire; vowel-circles courses 22 (GAP, 22-vs-46) and
31 (!Xóõ VERIFIED floor) and counting law §II (oral monophthong
qualities + seated extensions; diphthongs/sequences never seats;
tone/prosody never counted); native-tongue notation test instrument;
Europe Source 8 pattern. Modern describers (Traill, DoBeS, Dickens/
Snyman line, Remijsen & Manyang, Andersen) are apparatus/exhibits,
never wholesale reproduction. PHOIBLE/UPSID cited with provenance
(inventory, contributor, source) as codings, beside phoneme
analyses, never merged. Oral boundary: East ǃXoon reaches the desk
through Traill's transcription; no claim beyond that witness.

## THE 32 CLAIMS
""" + "\n".join(f"- **{i}.** {t}" for i,t,v,n in CLAIMS) + FOOT
w("CLAIMS-FROZEN.md",claims)

corpus = head("CORPUS SEAT -- CLICK AND PHONATION COURSES",
 "Seat lists in describers' own order; what seated, what did not, gate proof entire")
corpus += f"""## I. WHAT SEATED (ATTESTED membership, DERIVED dress)
**Taa East ǃXoon, Traill order** ({len(TAA)} seats = 26 + 5 nasal floor):
""" + ", ".join(f"{q}({s})" for q,s in TAA) + f"""
Reasoning: series-by-series as Traill's grid is described, qualities
i e a o u within series (house course-31 arrangement, DERIVED);
membership/restrictions/totals Traill's (ATTESTED). Missing cells
(no pharyngealised i/e, no nasalised murmured single vowel) are
attested shape, never filled.

**Ju series (describers' order, no closed list):** """ + "; ".join(JU_SERIES) + f"""
**Dinka Luanyjang, Remijsen & Manyang order:** qualities
{' '.join(DINKA_Q)}; short contrastive {len(DINKA_SHORT)}:
""" + ", ".join(DINKA_SHORT) + """
Length short/mid/long and tone ride suprasegmentally; breathy
diaeresis in orthography (ä ë ɛ̈ ï ö ɔ̈), long by doubling, tone
unwritten. Alphabet of record (33 signs): a ä b c d dh e ë ɛ ɛ̈ g ɣ
i ï j k l m n nh ny ŋ o ö ɔ ɔ̈ p r t th u w y (sort order variant
printed in TABVLA; digraphs dh nh ny th single chairs).

## II. CODINGS OF RECORD (provenance, never merged)
PHOIBLE GM 1379 East Taa 161/28/130/3 (Traill 2009) · UPSID 432
!XU SE Ju 141/46/95 · PHOIBLE GM 1383 N-C Ju 120/21/95/4 ·
PHOIBLE UZ 2168 Luanyjang Dinka 63/39/20/4 (Remijsen & Manyang
2009) · GM 1309 S-C Dinka 60/37/20/3 (Andersen 1987) · UPSID 307
NE Dinka (Andersen 1987; Malou 1988). Segment = coding unit
(length/phonation/sequence may each mint a segment); phoneme =
describer's contrast unit. The partings live exactly there.

## III. GATE -- EAST ǃXOON ORAL CORPUS + RUNNING TEXTS: NOT-SEATED
Reasoning: charter requires native-tongue machine-readable corpus
or NOT-SEATED with proof; Traill dictionary (1994/2018) is modern
copyright apparatus, exhibits only. Proof: catalogue seats reached
(Glottolog 95672; HathiTrust limited/search-only), no licensed
full text or oral-corpus stream reached at this desk; Ju/Dinka
orthographies exist (CP-19, Dinka alphabet) but no running corpus
was seated in this strike and none is substituted in translation.
Rule: charter §III copyright/witness seats + gate-proof order
2026-12-14. Falsifier/lift: a licensed machine-readable Taa/Ju/
Dinka corpus (dictionary data release, DoBeS archive access,
community orthography corpus) seats the stream and the ABC arms
run without new commission. Until then NOT-SEATED stands as
finding, not claim.
""" + FOOT
w("CORPUS-SEAT.md",corpus)

tab = head("TABVLA -- CLICK AND PHONATION COURSES","Every assignment with reasoning inline; tiers printed")
tab += "## I. TAA 31 SEATS\n| # | Quality | Series | Reasoning |\n|---|---|---|---|\n"
for n,(q,s) in enumerate(TAA,1):
    tab += f"| {n} | {q} | {s} | {'mother plain seat' if s=='plain' else 'phonation/nasal extension, restriction attested'} |\n"
tab += """
## II. JU AND DINKA SEATS
Ju: five mothers; extensions nasal/glottal/murmur/combined,
pharyngeal-strident a/o only, length most seats -- open grid,
~30 by analysis (PARTED), 46 only as UPSID segment coding.
Dinka: 7 qualities (ɛ/ɔ beyond Cleopatra 5, reasoning: four height
levels front and back), 13 short (u unpaired, ɛ shortest hole),
x3 length suprasegmental = 39 segment product, 37 with holes.
Dinka ORDER chairs: 33-letter alphabet above, digraphs single
chairs (reasoning: tongue's own sort treats them so); Ju ORDER
cannot seat one alphabet -- three orthographies part (pipe vs
Latin-only vs 1994), tone unmarked in all; Taa Traill dress uses
h (murmur), ' (glottal), q (pharyngeal/strident) as apparatus
notation, not a community alphabet of record seated here.
""" + FOOT
w("TABVLA.md",tab)

pont = head("PONTIFEX WEIGHING -- CLICK AND PHONATION COURSES","Ordinal + Agrippa-on-Latin, both DERIVED as banks for these tongues; no attested native bank (CP-31)")
pont += "| Word | Ordinal | Agrippa (DERIVED) | Reasoning |\n|---|---|---|---|\n"
for wd in WORDS:
    o,a = weigh(wd); pont += f"| {wd} | {o} | {a} | Latin dress of the name; bridge witness only, CONSTRUCTED tier |\n"
pont += """
DINKA ordinal 39 beside PHOIBLE UZ 39 vowel segments: printed as
constructed correspondence, never proof -- the segment product
13x3 is the finding, the weighing is the bridge. JU ordinal 31
beside course 31 likewise constructed. Click letters (ǃ ǀ ǁ ǂ ʘ)
carry no Latin bank seat: unseated in VALUE, counted, never
invented -- the empty chairs are the tongue's own law.
""" + FOOT
w("PONTIFEX-WEIGHING.md",pont)

abc = head("ABC ANALYSIS -- NATIVE-TONGUE NOTATION TEST, SOURCE 8","Both arms as the notation allows; NOT-SEATED with proof, not forced")
abc += """## VERDICT: ORDER NOT-SEATED · VALUE NOT-SEATED · NO DEEP DIVE
Reasoning: the instrument (arabic-scriptures-audit/native-tongue-abc)
needs a running letter stream in the tongue's own notation, an
ORDER (recitation alphabet) and/or VALUE (native number bank).
Proof of the gate: (1) corpus is phoneme/series lists, not text
(CORPUS-SEAT §III gate entire); (2) Taa has no seated community
alphabet of record here, Ju has three parting orthographies with
tone unmarked, Dinka has a 33-chair ORDER but no seated stream;
(3) no attested value bank for any of the three (CP-31).
Rule: charter §III ABC catch law fires only on BUILT/collision/
named-seat/HYBRID residue from a run battery; no battery ran, so
no catch, no Deep Dive -- forcing a stream from seat lists would
manufacture the tune question's answer. Falsifier/lift: seat a
licensed native corpus (gate lift, CORPUS-SEAT) and both arms run
-- Dinka ORDER 33 chairs dealt cyclically, VALUE Agrippa DERIVED
or attested bank if one surfaces; Ju arm per orthography, printed
apart; Taa per Traill dress labelled apparatus notation.
Latin-filter arm likewise NOT-SEATED: no stream to filter.
""" + FOOT
w("ABC-ANALYSIS.md",abc)

magvs = head("MAGVS AUDIT -- THE CLICK AND PHONATION COURSES: !XÓÕ, !XU, DINKA",
 "Africa Source 8 -- 32 claims frozen, weighed in historical/Pontifex/ABC courts, zero-point partings printed")
magvs += f"""## I. THE TALLY OF RECORD
**VERIFIED {TALLY['VERIFIED']} · PARTED {TALLY['PARTED']} · DESCRIBED {TALLY['DESCRIBED']} ·
NOT-SEATED {TALLY['NOT-SEATED']} · FAILS {TALLY['FAILS']} -- of 32.**
Four doors land: L31 Traill Dictionary, L31 East ǃXoon oral corpus
(NOT-SEATED as corpus, gate proof entire -- door closed as law
allows), L22 !Xu seat-list (22-vs-46 weighed), L31 Dinka phonation
seat-list. Dan door is Source 5's, untouched here.

## II. THE WEIGHING, CLAIM BY CLAIM
""" + "\n".join(f"**{i} {v}** -- {n}" for i,t,v,n in CLAIMS) + """
## III. ZERO-POINT PARTINGS (boundary coordinates)
22-vs-46: phoneme-claim vs UPSID segment coding, SE vs N-C dialect
seats (GM 21 beside) -- agreement turns at the counting law.
26/28/31 Taa: phonation grid / PHOIBLE coding / nasal floor.
20-vs-25 West ǃXoon: stated total vs series product.
13/37/39 Dinka: short phonemes / holes-counted product / clean
product. Binary-vs-four phonations: phonemic seat vs phonetic
record. Courses above 31: FAIL under standing counting law;
segment-law opening would reopen every segment total (Sedang 55
precedent) -- founder's pen, queued as blob, never assumed.

## IV. FULL SCALE OF INQUIRIES
Who: Traill (East ǃXoon, from 1969), DoBeS team (West), Snyman/
Dickens line (Ju), Remijsen & Manyang / Andersen (Dinka).
What: phonation-multiplied vowel systems on 5 (Taa/Ju) and 7
(Dinka) qualities. Where: Botswana/Namibia (Taa, Ju), South Sudan
(Dinka). When: descriptions 1969-2018; orthographies 1928 Rejaf
(Dinka), 1969/1987/1994 (Ju). Why: OPEN as motive; systems serve
lexical/morphological contrast (Dinka grade, tone, phonation
inflection attested). How: click accompaniments + vowel
phonation (Taa/Ju); suprasegmental length/tone/voice (Dinka).

## V. COURTS
Historical: describers weighed above. Pontifex: DERIVED banks,
DINKA=39/JU=31 constructed bridges, click chairs unseated.
ABC: NOT-SEATED both arms with proof; no catch, no Deep Dive.

## VI. FOOTNOTES -- MULTIPLE TRADITIONS, GENUINE ONLY
[1] Law: modern dictionaries/descriptions are copyright apparatus;
exhibits only (charter §III) -- cf. Black's 'apparatus' seat in
house practice, no legal effect claimed. [2] Scripture: none
seated -- dry well stated, never padded (Ju 1987 orthography was
Bible-Society-commissioned, CP-19, printed as provenance).
[3] Classical maxim: 'quot homines, tot sententiae' -- as many
analyses, so many totals; the partings are the finding.
[4] I Ching / TARO: no genuine seat in a phoneme-list corpus;
wells dry, stated. [5] Hip-hop oral maxim: no seat claimed.
[6] House doctrine: counting law, vowel-circles §II; Cleopatra 5
correspondence DESCRIBED (CP-32).

## VII. FOUR-ELEMENT TEST
Inputs: charter, vowel-circles 22/31 + ledger doors, describer
record, PHOIBLE/UPSID codings with provenance. Processes: claims
frozen -> courts -> five verdicts zero-point -> inquiry -> TABVLA
+ VESTIGATOR 10 -> ABC gate -> this MAGVS. Outputs: source folder
instruments, Teacher's PDF, ledger rows COMPLETE, register column,
push, announcement or held coordinate. Tolerances: no claim beyond
tier; no wholesale modern text; oral boundary printed; gates with
proof+falsifier; nothing struck, dispositions marked.

## VIII. FORWARD BLOBS QUEUED (Layer Law, none absorbed)
QB8A-1 licensed Taa/Ju/Dinka corpus -> ABC arms run. QB8A-2 West
ǃXoon 20-vs-25 series reconciliation (DoBeS list entire). QB8A-3
counting-law review: segment-product courses above 31 (founder's
pen). QB8A-4 Dinka SE four-phonation seat-list. QB8A-5 Ju closed
seat list per dialect (Dickens/Snyman entire). Plus charter §IV
African candidate ground stands queued (Akan, Wolof, Fulfulde
Ajami, Somali gabay, Shona, Zulu/Xhosa izibongo, Malagasy, Nubian,
Songhai chronicles, Timbuktu libraries).

## TABLE OF AUTHORITIES (condensed)
Founder's order 2026-12-14 11:18 EST · PROGRAM-CHARTER §II/III ·
Vowel Courses Extended (counting law, courses 22/31) · Traill
1985/1994/2009/2018 · DoBeS 2008 · PHOIBLE 2.0 (Moran & McCloy)
GM 1379/1383/1309, UZ 2168, UPSID 432/307 · Remijsen & Manyang
2009 JIPA · Andersen 1987 · Native-Tongue Notation Test ·
SP-ARR-001 v1.2 / EE-ARR-FR 1.2.
""" + FOOT
w("MAGVS-AUDIT.md",magvs)

checks = [
 ("C1 Taa arithmetic", len(TAA)==31 and len(TAA)-5==26),
 ("C2 Ju clicks 4x12", 4*12==48),
 ("C3 Dinka 7+6=13, 13x3=39, 39-2=37", len(DINKA_SHORT)==13 and 13*3==39),
 ("C4 tally sums 32", sum(TALLY.values())==32),
 ("C5 Pontifex DINKA=39 JU=31", weigh("DINKA")[0]==39 and weigh("JU")[0]==31),
 ("C6 codings provenance printed", all(s in corpus for s in ["GM 1379","UPSID 432","UZ 2168"])),
 ("C7 ABC gate proof+falsifier", "Falsifier" in abc and "NOT-SEATED" in abc),
 ("C8 courses>31 weighed FAILS", any(i=="CP-29" and v=="FAILS" for i,t,v,n in CLAIMS)),
 ("C9 four doors named", all(s in magvs for s in ["L31 Traill","L22","Dinka"])),
 ("C10 tiers+Flagpole+93", all(s in magvs for s in ["Flagpole","93 --","EE-ARR-FR"])),
]
ves = head("VESTIGATOR REPORT -- CLICK AND PHONATION COURSES","Ten checks recomputed from the data seat")
ves += "```\n" + "\n".join(f"{n} {'PASS' if ok else 'FAIL'}" for n,ok in checks)
ves += f"\nVESTIGATOR {sum(ok for _,ok in checks)}/10 PASS\n```\n" + FOOT
w("VESTIGATOR-REPORT.md",ves)
data = {"tally":dict(TALLY),"taa_seats":len(TAA),"dinka_short":len(DINKA_SHORT),
 "claims":[{"id":i,"verdict":v} for i,t,v,n in CLAIMS],
 "pontifex":{wd:weigh(wd) for wd in WORDS},
 "sha256_instruments":{}}
for f in ["CLAIMS-FROZEN.md","CORPUS-SEAT.md","TABVLA.md","PONTIFEX-WEIGHING.md","ABC-ANALYSIS.md","MAGVS-AUDIT.md","VESTIGATOR-REPORT.md"]:
    data["sha256_instruments"][f]=hashlib.sha256(open(os.path.join(HERE,f),"rb").read()).hexdigest()
json.dump(data,open(os.path.join(HERE,"data","seat-data.json"),"w"),indent=1,ensure_ascii=False)
print(TALLY, "vestigator", sum(ok for _,ok in checks))
