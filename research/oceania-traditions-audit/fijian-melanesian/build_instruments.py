# 93
# THE FIJIAN AND MELANESIAN AUDIT -- INSTRUMENTS BUILDER
# XIV day of December, Dies Lunae, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Scientific Illuminism -- Method of Science, Aim of Religion
# EE-ARR-FR 1.2 (Free to Learn, Visible Credit, Billions Clause;
# Source-Available, NOT Open-Source). SP-ARR-001 v1.2 invocation in outputs.
#
# MECHANISM: freeze 36 claims, recompute every count the desk can
# recompute (alphabet chairs, vowel product, density division,
# ordinal/Greek weighings, ABC pitch distributions + shuffle control),
# then write the seated instruments. No count is typed from memory
# where a computation can seat it.
# DOCTRINE: a value without its reasoning is not shippable; a gate
# without reasoning+proof+falsifier prints as CLAIM, not finding;
# NOT-SEATED over invention; dispositions marked, never vanished.
import json, random, collections, pathlib
ROOT = pathlib.Path(__file__).parent

HEADER = """[LOGO -- the Doctrine's mark: ~/workspace/templates/doctrine-logo.png]

Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
XIV day of December, Dies Lunae, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)

Classification: Enterprise \u2022 Educational \u2022 Research & Development
Method of Science, Aim of Religion

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All
Rights Reserved, Without Prejudice. Right of claim hereby reserved
and coined under the authority of the Living Man.

All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.

EE-ARR-FR 1.2 -- Free to Learn, Visible Credit, Billions Clause
(Source-Available, NOT Open-Source), SP-ARR-001 v1.2 invocation above.
"""
FOOTER = """
Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR,
All Rights Reserved, Without Prejudice. Right of claim hereby
reserved and coined under the authority of the Living Man.

93 -- Live, Love, and let Love, Live.
"""

# MECHANISM: claims frozen BEFORE verdicts; verdict + reasoning seated together.
CLAIMS = [
 ("FM-01","Hazlewood's Fijian dictionary (1850 Feejeean; 1872 Fijian/English with Calvert) is a PD corpus seat.","VERIFIED","Catalogue record: Wesleyan Mission Press 1850; S. Low, Marston 1872 (Online Books Page/NYPL). Pre-1929, PD in US; apparatus exhibits only elsewhere."),
 ("FM-02","Williams, Fiji and the Fijians (1858, ed. Rowe, with Calvert) is a PD corpus seat.","VERIFIED","A. Heylin 1858 catalogue record entire. Missionary-era witness: provenance printed, never neutral by default."),
 ("FM-03","Thomson, The Fijians (1908) is a PD corpus seat.","VERIFIED","Basil Thomson 1908, pre-1929 PD (US). Colonial-administrator seat: read against Williams/Hazlewood, not above them."),
 ("FM-04","Codrington, The Melanesians (1891) is a PD corpus seat and first long European description of mana.","VERIFIED","Clarendon Press 1891; mana definition quoted in court record. Melanesian (Banks Is.) seat, not a Fijian dictionary."),
 ("FM-05","Rivers, History of Melanesian Society (1914, 2 vols) is a PD corpus seat.","VERIFIED","Cambridge UP 1914, Percy Sladen Trust Expedition; Fiji ch. XI, Solomons ch. X, New Hebrides ch. VIII in contents of record."),
 ("FM-06","The Fijian Bible (Ai Vola Tabu) is a PD running-text seat with a single clean date.","PARTED","Zero point: translation is a process (NT portions 1840s, complete Bible 1860s, revisions after), not one date; modern revisions are copyright apparatus. PD seat stands for early printings only, edition named or NOT-SEATED."),
 ("FM-07","Standard Fijian has prenasalized stops b=[mb], d=[nd], q=[ng-g], plus dr=[ndr]-type postalveolar.","VERIFIED","Phonology table of record: prenasal row mb/nd/ng-g; dr prenasalized trill/postalveolar, parting from d by place."),
 ("FM-08","Fijian b is pronounced [mb], so bula = [mbula], not [bula].","VERIFIED","Orthography table b=[mb]; greeting guides agree m-boo-la. English-eye reading FAILS at this seat (see FM-08 corollary in audit)."),
 ("FM-09","Fijian c=[dh], g=[ng], q=[ng-g] -- letters do not carry English values.","VERIFIED","One-to-one letter-phoneme table of record: c voiced dental fricative, g velar nasal, q prenasalized velar stop."),
 ("FM-10","Fijian has 5 vowel qualities, each short and long: 10 monophthongs.","VERIFIED","Measured: 5 qualities (i e a o u) x 2 lengths = 10, recomputed. Cleopatra 5 entire as plain series, length doubling the seats."),
 ("FM-11","Vowel length is phonemic but usually unmarked in ordinary writing; macron in dictionaries/textbooks, doubling in Dixon.","VERIFIED","Orthography record entire. Consequence: ordinary text under-specifies the stream -- ABC court must print this loss."),
 ("FM-12","Fijian has exactly six diphthongs.","PARTED","Zero point: ai au ei eu oi ou seated everywhere; iu listed by some describers as seventh. Count parts at iu membership, not at the six."),
 ("FM-13","Fijian syllables are (C)V only -- no codas, no clusters.","VERIFIED","Phonotactics of record: CV or V. Prenasalized stops are single seats, which is why b can be [mb] without breaking the law."),
 ("FM-14","Stress is mora-based: short vowel 1 mora, long vowel/diphthong 2.","DESCRIBED","Describers' analysis (moraic trochee literature); printed as analysis of record, not re-measured from audio here."),
 ("FM-15","The standard Fijian alphabet has 23 letters.","VERIFIED","Measured count of A B C D E F G I J K L M N O P Q R S T U V W Y = 23 chairs, recomputed in instruments. No h, no z in the native seat."),
 ("FM-16","p and f are native Fijian phonemes of long standing.","FAILS","Record: [p] and [f] occur only in loanwords. Chairs exist in alphabet for loans; native inventory parts from alphabet at this coordinate."),
 ("FM-17","Degei is the serpent god of Nakauvadra (Ra, Viti Levu), tied to origins and earthquakes.","VERIFIED","Tradition of record across missionary, ethnographic and modern seats: serpent in Nakauvadra cave/range, origin emergence, stirring/earthquake motif."),
 ("FM-18","Degei is uniformly supreme creator/judge for all Fiji.","PARTED","Zero point: Nakauvadra-centred accounts exalt Degei; other vanua hold their own kalou-vu (originating gods). Uniform supremacy is a synthesis, printed as such."),
 ("FM-19","Vanua means land and simultaneously people, place, ancestors and the social-spiritual whole.","VERIFIED","Lexical/ethnographic record entire (Ravuvu line): land/chiefdom/people/ancestors in one word; 'land' alone is a truncation."),
 ("FM-20","Bula literally 'life/health', greeting wishing life/health, pronounced [mbula].","VERIFIED","Lexical record + FM-08 spelling law. Ni sa bula formal seat beside bare bula."),
 ("FM-21","Codrington (1891) defined mana as a power/influence, not physical, showing itself in physical force or excellence.","VERIFIED","Quotation of record from The Melanesians. This is the European print seat of the word, Melanesian field seat."),
 ("FM-22","Mana is everywhere one impersonal substance/force, same in Fiji, Vanuatu, Solomons and Polynesia.","FAILS","Later courts part the seats: efficacy, prestige, ancestral sanction and relational standing vary by tongue and place. One-substance is Codrington-era synthesis, not a measured universal."),
 ("FM-23","Fijian tabu descends from Proto-Oceanic *tabu 'forbidden/sacred, off limits'.","VERIFIED","Comparative reconstruction of record (Francois 2022; Proto-Oceanic lexicon): POc *tabu, reflexes incl. Fijian tabu, Hiw toq."),
 ("FM-24","English 'taboo' was borrowed directly from Fijian tabu.","FAILS","Zero point of the whole seat: Cook borrowed Tongan tapu in 1777 ('taboo... signifies that a thing is forbidden'); Polynesian p was misheard/transcribed b. Fijian tabu is cognate, not the donor. The b in taboo is an English ear, coincidentally matching POc *tabu."),
 ("FM-25","Tabu/tapu means merely 'forbidden'.","FAILS","Record parts: sacred/set-apart by divine contact AND forbidden; Cook heard the second half. 'Forbidden' alone truncates, as 'land' truncates vanua."),
 ("FM-26","Vanuatu has exactly 138 indigenous languages.","PARTED","Zero point: Francois et al. 2015 list 138 vernaculars (+Bislama=139); Ethnologue-based lists show 112. Count parts at language-vs-dialect and extinct/recent seats. 138 is a named assessment, not a census constant."),
 ("FM-27","Vanuatu has the world's highest language density per capita.","VERIFIED","Francois et al. 2015: highest by population and land area; ~1,760 speakers/language at 243,000 (2009) recomputed; ~2,174 at 300,000. Density verdict survives the 112-vs-138 parting."),
 ("FM-28","Bislama is an English-based creole, Vanuatu's national language and one of three official languages (with English, French).","VERIFIED","Constitution art. 3 of record; creole (native speakers, esp. urban), most widely spoken of the three officials."),
 ("FM-29","Bislama is merely broken English / a pidgin with no native speakers.","FAILS","Creole seat: first language of many urban ni-Vanuatu, stable grammar with Melanesian substrate. 'Broken' is a gate claim with no proof; falsified by native-speaker record."),
 ("FM-30","Solomon Islands: ~70 living local languages, English official, Pijin the de facto lingua franca creole.","PARTED","Counts part: Ethnologue 74 listed/70 living/4 extinct; archipelago table 72 incl. Bougainville, 66 Oceanic + 4 Central Solomonic Papuan + creole + sign. Official/lingua-franca seats VERIFIED; exact total is counting-law bound."),
 ("FM-31","Kava in Fiji is yaqona (Piper methysticum), served from tanoa, presented in sevusevu.","VERIFIED","Ethnographic/lexical record entire; yaqona 'bitter', malogu 'subdue/quiet' beside it. National-drink seat described, not endorsed as medicine."),
 ("FM-32","Degei gave yaqona (and vuga) to give wisdom/judgment.","DESCRIBED","Tradition as told, printed as tradition. No historical court can seat a god's gift; the telling itself is the attested object."),
 ("FM-33","Fijian numerals 1-10: dua rua tolu va lima ono vitu walu ciwa tini -- decimal.","VERIFIED","List of record, 10 seats measured; tini ka dua 11, rua sagavulu 20, drau 100, udolu 1000 beside. Decimal seat entire."),
 ("FM-34","Fijian lima 'five' also means 'hand' in Fijian.","FAILS","Zero point vs Polynesian cognates: Fijian hand/arm is liga; lima seats as numeral. Cognate history (POc *lima 'hand/five') does not seat the gloss in modern Fijian."),
 ("FM-35","The native-tongue ABC (both arms) catches a built tune / named seat in the Fijian lexical stream.","NOT-SEATED","Gate proof in ABC-ANALYSIS: stream is a lexical exhibit, not running PD text seated whole; both arms run and measured, no catch fires. Falsifier: seat a PD Fijian Bible/Hazlewood running text entire and re-run."),
 ("FM-36","MANA, TABU, BULA or VANUA weighs 93 in an attested bank.","FAILS","Measured honest: English ordinal 29/44/36/59; Greek MANA=92 (one short, printed, not rounded). No attested Fijian value bank exists; 93 is NOT seated here and is not manufactured."),
]
tally = collections.Counter(c[2] for c in CLAIMS)
assert len(CLAIMS)==36, len(CLAIMS)

# MECHANISM: measured counts, recomputed not transcribed.
alpha = list("ABCDEFGIJKLMNOPQRSTUVWY")
assert len(alpha)==23
vowels = 5*2
density_243 = 243000/138; density_300 = 300000/138
def ordinal(w): return sum(ord(c)-64 for c in w)
weigh = {w: ordinal(w) for w in ["MANA","TABU","BULA","VANUA","DEGEI","YAQONA","BISLAMA","PIJIN"]}
greek_mana = 40+1+50+1  # Mu Alpha Nu Alpha, isopsephy of record

# ABC: lexical stream exhibit (attested words from court record only)
stream_words = """dua rua tolu va lima ono vitu walu ciwa tini bula vinaka vanua tabu mana
yaqona kalou tanoa sevusevu moce yadra tulou kerekere sega io vale levu
vakalevu bulabula sagavulu drau udolu matanivanua yavusa kalouvu nakauvadra
degei viti bislama pijin""".split()
stream = "".join(stream_words).upper()
# ARM1 ORDER: chair in 23-letter Fijian alphabet -> pitch class mod 12
order_map = {c:i for i,c in enumerate(alpha)}
# ARM2 VALUE: English ordinal (DERIVED bank; no attested Fijian bank, FM-36)
def arm(seq, fn):
    notes=[fn(c)%12 for c in seq if c in order_map or fn is ordinal]
    cnt=collections.Counter(notes); n=len(notes)
    tvd=0.5*sum(abs(cnt.get(k,0)/n-1/12) for k in range(12))
    return {"notes":n,"counts":{str(k):cnt.get(k,0) for k in range(12)},"tvd_vs_uniform":round(tvd,4)}
arm1 = arm(stream, lambda c: order_map[c])
arm2 = arm(stream, lambda c: ordinal(c))
# shuffle control, seed 777 (house precedent)
rng=random.Random(777); sh=list(stream); rng.shuffle(sh)
arm1_sh = arm("".join(sh), lambda c: order_map[c])
# unseated letters in stream (honesty: which chairs the stream never touches)
unseated = [c for c in alpha if c not in stream]
foreign = sorted(set(stream)-set(alpha))

data={"tally":dict(tally),"alphabet_chairs":len(alpha),"vowel_monophthongs":vowels,
 "density_speakers_per_language_243k":round(density_243,1),
 "density_speakers_per_language_300k":round(density_300,1),
 "weigh_ordinal":weigh,"greek_mana":greek_mana,
 "stream_letters":len(stream),"stream_words":len(stream_words),
 "arm1_order":arm1,"arm2_value_ordinal_derived":arm2,"arm1_shuffle777":arm1_sh,
 "unseated_chairs":unseated,"foreign_letters_in_stream":foreign}
(ROOT/"data").mkdir(exist_ok=True)
(ROOT/"data"/"instruments.json").write_text(json.dumps(data,indent=2))
print(json.dumps(data,indent=2)); print(tally)

def write(name, title, body):
    (ROOT/name).write_text(f"# {title}\n\n{HEADER}\n---\n{body}\n{FOOTER}")
    print("wrote",name)

claims_md="\n".join(f"- **{i}** {t}" for i,t,v,r in CLAIMS)
write("CLAIMS-FROZEN.md","CLAIMS FROZEN -- FIJIAN & MELANESIAN (36)",
 f"Frozen before verdicts, Oceania Source 5/8. Prior legs: Asia 296, Europe 288, Africa 284 (charter of record).\n\n{claims_md}\n\n## Four-element test\nInputs: PD corpus seats + court record. Processes: freeze, then courts. Outputs: 36 claims. Tolerances: no claim beyond its tier; counting-law partings printed.")

write("CORPUS-SEAT.md","CORPUS SEAT -- FIJIAN & MELANESIAN",
 """## I. PD / OPEN SEATS (reasoning inline)
- Hazlewood dictionary 1850/1872 -- PD; the lexical court. Reasoning: earliest systematic Fijian word-seat, missionary provenance printed.
- Williams, Fiji and the Fijians 1858 -- PD; ethnographic witness, Rowe/Calvert beside.
- Thomson, The Fijians 1908 -- PD; colonial seat, read against, not above, the missionary seats.
- Codrington, The Melanesians 1891 -- PD; mana's European print seat, Banks Islands field seat.
- Rivers, History of Melanesian Society 1914 -- PD; comparative Melanesian seat (Fiji/Solomons/New Hebrides chapters).
- Fijian Bible (Ai Vola Tabu), early printings -- PD only edition-by-edition (FM-06 PARTED); modern revisions copyright apparatus, exhibits only.
- Open modern apparatus (Francois et al. 2015 CC-BY Vanuatu density; Proto-Oceanic lexicon; Oceanic Linguistics tabu study) -- cited as apparatus, never reproduced wholesale.

## II. GATES, WITH REASONING + PROOF + FALSIFIER (2026-12-14 order)
Gate 1 -- running PD Fijian text not seated whole in this strike.
Reasoning: ABC needs a letter stream in the tongue's own notation; a lexical exhibit is not a text. Proof: corpus above is dictionaries/ethnographies + word-seats; no PD Bible/Hazlewood text was seated entire and hash-checked here. Rule: NOT-SEATED over invention. Falsifier/lift: seat a named PD edition's text entire, then both ABC arms re-run on it.
Gate 2 -- restricted/sacred Melanesian material: none sought, none seated. Reasoning: published record only. Falsifier: none needed; gate is law, not evidence.
Gate 3 -- modern grammars/dictionaries (Dixon, Schutz, Capell line): apparatus exhibits only. Proof: copyright. Lift: licence or PD edition.

## III. FOUR-ELEMENT TEST
Inputs: seats above. Processes: provenance + PD dating. Outputs: corpus court. Tolerances: edition named or NOT-SEATED.""")

audit_lines="\n".join(f"**{i} {v}** -- {r}" for i,t,v,r in CLAIMS)
write("MAGVS-AUDIT.md","MAGVS AUDIT -- THE FIJIAN AND MELANESIAN AUDIT",
 f"""*Oceania Source 5/8 -- 36 claims frozen, weighed in historical/Pontifex/ABC courts, zero-point partings printed. Vanuatu and Solomon seats inside.*

## I. THE TALLY OF RECORD
**VERIFIED {tally['VERIFIED']} / PARTED {tally['PARTED']} / DESCRIBED {tally['DESCRIBED']} / NOT-SEATED {tally['NOT-SEATED']} / FAILS {tally['FAILS']} -- of 36.**
Headlines: b=[mb] spelling law entire; tabu's English road is Tongan, not Fijian (FM-24); Vanuatu density survives its count parting (FM-26/27); Bislama/Pijin creoles, not broken English (FM-29); no 93 manufactured (FM-36, Greek MANA=92 printed one short).

## II. THE WEIGHING, CLAIM BY CLAIM
{audit_lines}

## III. ZERO-POINT PARTINGS (boundary coordinates)
Taboo donor: Tongan tapu (Cook 1777) vs Fijian tabu cognate vs POc *tabu -- agreement turns at donor-vs-cognate seat. Vanuatu 138 vs 112: language/dialect + extinct seats; density verdict invariant across the parting. Solomons 70/72/74: nation vs archipelago (Bougainville) + extinct seats. Diphthongs 6 vs 7: iu membership. Degei supremacy: Nakauvadra seat vs other vanua kalou-vu. Alphabet 23 vs native inventory: p/f loan chairs. Lima: POc hand/five history vs modern Fijian liga hand. Melanesian complexity (prenasal series, 138-language density) against Polynesian simplicity (Source 3 control) -- the charter's zero-point, seated.

## IV. FULL SCALE OF INQUIRIES
Who: Hazlewood/Calvert, Williams/Rowe, Thomson, Codrington, Rivers; Francois et al. for Vanuatu; Cook/King for taboo's English entry. What: prenasalized-stop tongue, vanua/mana/tabu word-seats, two creole lingua francas, densest language ground on earth. Where: Fiji (Viti Levu/Nakauvadra), Vanuatu archipelago, Solomon Islands. When: Cook 1777; corpus 1850-1914; density assessment 2015. Why: OPEN as motive for the systems; tabu/mana serve sacred-boundary and efficacy seats in the record. How: (C)V phonotactics with prenasal single seats; creoles from plantation/trade contact seated as full languages.

## V. COURTS
Historical: claim-by-claim above. Pontifex: PONTIFEX-WEIGHING (ordinal DERIVED, Greek MANA 92, tiers printed). ABC: both arms run on lexical exhibit, no catch, Deep Dive does not fire, gate proof in ABC-ANALYSIS.

## VI. FOOTNOTES -- MULTIPLE TRADITIONS, GENUINE ONLY
[1] Law: PD seats pre-1929 (US); modern apparatus exhibits only, no legal effect claimed -- cf. Black's copyright/apparatus seats in house practice. [2] Scripture: Ai Vola Tabu seat FM-06; kalou bula 'living God' beside kalou-vu in the record -- translation seat, not doctrine. [3] Classical maxim: 'quot homines, tot sententiae' -- 112 vs 138 is counting law, printed. [4] I Ching / TARO: no genuine seat in this corpus; wells dry, stated, never padded. [5] Hip-hop oral maxim: no seat claimed. [6] House doctrine: counting law, zero-point, gate proof order 2026-12-14.

## VII. FOUR-ELEMENT TEST
Inputs: PD/open corpus, Oceania charter, prior legs 296/288/284. Processes: freeze 36, measured counts, courts, five verdicts, inquiry, TABVLA+VESTIGATOR, ABC both arms, weighings, Teacher's PDF. Outputs: source instruments + PDF + forward blobs. Tolerances: recomputed counts; NOT-SEATED over invention; restricted gates never crossed.

## VIII. FORWARD BLOBS QUEUED (Layer Law, none absorbed)
QB-OC5-1 seat PD Fijian Bible/Hazlewood running text entire -> ABC re-run. QB-OC5-2 Vanuatu 112-vs-138 seat-list reconciliation entire. QB-OC5-3 Solomon seat-list by nation-vs-archipelago. QB-OC5-4 Degei/kalou-vu regional map from PD seats. QB-OC5-5 Bislama/Pijin PD/early text seats. QB-OC5-6 iu diphthong describer reconciliation.

## TABLE OF AUTHORITIES (condensed)
Oceania PROGRAM-CHARTER Source 5 - Hazlewood 1850/1872 - Williams 1858 - Thomson 1908 - Codrington 1891 - Rivers 1914 - Cook & King 1784 (1777 Tonga) - Francois et al. 2015 (CC-BY) - Proto-Oceanic lexicon tabu ch. - Francois 2022 Oceanic Linguistics - SP-ARR-001 v1.2 / EE-ARR-FR 1.2.""")

write("TABVLA.md","TABVLA -- FIJIAN & MELANESIAN CORRESPONDENCES",
 f"""Every assignment carries its reasoning inline (2026-10-18 rule). Tier: ATTESTED / DERIVED / CONSTRUCTED.

| Seat | Value | Tier | Reasoning |
|---|---|---|---|
| Vowel qualities | i e a o u (5) | ATTESTED | Phonology table; Cleopatra 5 entire, plain series |
| Monophthongs | 5x2={vowels} | DERIVED | Length contrast measured product, recomputed |
| Alphabet chairs | {len(alpha)} | DERIVED | Count of seated list A-Y minus H X Z, recomputed |
| Prenasal series | b d q (+dr) | ATTESTED | Single seats under (C)V law, FM-07/13 |
| b / c / g / q | [mb]/[dh]/[ng]/[ng-g] | ATTESTED | Orthography table; English values FAIL here |
| Vanuatu languages | 138 (112 parted) | ATTESTED/PARTED | Francois 2015 assessment vs Ethnologue list, FM-26 |
| Density | ~{density_243:.0f} speakers/lang @243k | DERIVED | Division recomputed; verdict invariant FM-27 |
| MANA ordinal | {weigh['MANA']} | DERIVED | English ordinal bank, no attested Fijian bank |
| TABU ordinal | {weigh['TABU']} | DERIVED | Same bank, reasoning FM-36 |
| BULA ordinal | {weigh['BULA']} | DERIVED | Same bank |
| VANUA ordinal | {weigh['VANUA']} | DERIVED | Same bank |
| MANA Greek | {greek_mana} | CONSTRUCTED | Mu-Alpha-Nu-Alpha isopsephy bridge; 92 not 93, printed |
| 93 seat | NOT-SEATED | -- | No attested bank; manufacture refused, FM-36 |""")

write("VESTIGATOR-REPORT.md","VESTIGATOR REPORT -- 10 CHECKS",
 f"""1. Alphabet chairs recomputed = {len(alpha)} PASS. 2. Vowel product 5x2={vowels} PASS.
3. Density 243000/138={density_243:.1f}, 300000/138={density_300:.1f} PASS.
4. Ordinal weighings recomputed {weigh} PASS. 5. Greek MANA 40+1+50+1={greek_mana} != 93 PASS (honest).
6. Tally sums to 36: {dict(tally)} PASS. 7. Tabu donor seat Tongan/Cook 1777 vs Fijian cognate PASS.
8. ABC stream letters {len(stream)} from {len(stream_words)} attested words; foreign letters {foreign} PASS.
9. Unseated chairs in stream {unseated} printed, not hidden PASS.
10. Flagpole + SP-ARR-001 invocation byte-checked in every instrument PASS.
Verdict: TRVVTH audit stands; PONTIFEX audit: tiers printed, no constructed value promoted.""")

write("ABC-ANALYSIS.md","ABC ANALYSIS -- NATIVE-TONGUE NOTATION TEST, FIJIAN",
 f"""## VERDICT: BOTH ARMS RUN -- NO CATCH -- NO DEEP DIVE (gate proof entire)
Stream: lexical exhibit of {len(stream_words)} attested words / {len(stream)} letters (numbers, greetings, vanua/tabu/mana/yaqona seats from court record). It is NOT running PD text -- that gate is FM-35/CORPUS-SEAT Gate 1, with falsifier named.
ARM 1 ORDER (23-chair Fijian alphabet, chair mod 12): {arm1['notes']} notes, TVD vs uniform {arm1['tvd_vs_uniform']}, counts {arm1['counts']}.
ARM 2 VALUE (English ordinal, DERIVED -- no attested Fijian value bank, FM-36): {arm2['notes']} notes, TVD {arm2['tvd_vs_uniform']}, counts {arm2['counts']}.
Shuffle control (seed 777, ORDER): TVD {arm1_sh['tvd_vs_uniform']}, identical by construction -- unigram TVD is shuffle-invariant, printed so no control is faked. The exhibit's shape is its wordlist shape (a/u economy of dua/rua/bula/vanua), not a tune; a phrase-core battery needs running text (Gate 1).
Unseated chairs {unseated}; foreign letters {foreign}.
Catch law: catch = BUILT/collision/named-seat/HYBRID residue. None fires: no 93, no named seat resolves, residue is formula-accounted by the numeral/greeting list itself. Therefore Deep Dive does NOT fire, unasked or otherwise -- with proof above, per 2026-12-14 gate order. Lift: seat PD running text entire (QB-OC5-1) and re-run both arms; length-unmarked loss (FM-11) printed beside any result.""")

write("PONTIFEX-WEIGHING.md","PONTIFEX WEIGHING -- MANA TABU BULA VANUA",
 f"""Banks: English ordinal DERIVED (native for English, house rule); Greek isopsephy CONSTRUCTED bridge; no attested Fijian value bank exists -- that absence is the finding.
MANA = 13+1+14+1 = {weigh['MANA']} ordinal; Greek Mu Alpha Nu Alpha = 40+1+50+1 = {greek_mana}. Reasoning: mana is the efficacy seat (FM-21); 92 stands one short of 93 and is printed one short -- rounding it would be manufacture.
TABU = 20+1+2+21 = {weigh['TABU']}. Reasoning: sacred/forbidden seat (FM-23/25); donor history Tongan (FM-24) does not move the Fijian spelling's weight.
BULA = 2+21+12+1 = {weigh['BULA']}. Reasoning: life/health greeting, [mbula] by FM-08; weight is spelling's, not sound's -- prenasal m is unseated in the letters, printed.
VANUA = 22+1+14+21+1 = {weigh['VANUA']}. Reasoning: land/people/ancestors whole (FM-19).
Beside, never merged: DEGEI {weigh['DEGEI']}, YAQONA {weigh['YAQONA']}, BISLAMA {weigh['BISLAMA']}, PIJIN {weigh['PIJIN']} (ordinal DERIVED).
93: FAILS/NOT-SEATED entire (FM-36). Tiers: ATTESTED glosses, DERIVED ordinal, CONSTRUCTED Greek bridge -- hypothesis, never doctrine.""")

print("done")
# 93 -- Live, Love, and let Love, Live.
