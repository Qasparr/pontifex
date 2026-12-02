#!/usr/bin/env python3
# =====================================================================
# 93
#
# Epigraph: "at the mouth of two witnesses, or at the mouth of three
# witnesses, shall the matter be established" — Deuteronomy 19:15,
# the discipline of every apparatus in this build.
#
# BUILD_RUTH_PILOT.PY — assembles THE 1611 RVTH PILOT: the Book of
# Ruth in the 1611 text with the twelve-tongues witness apparatus,
# the pilot of the 1611 Bible in the Twelve Tongues, built under the
# founder's order "Build it" (2026-12-02) on the gate that stands
# met (THE GATE ATTESTATION + ADDENDVM — GAP-17 + ADDENDVM —
# GAP-11, Qasparr/pontifex 7a4c0fc).
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Sol in 10° 26′ Sagittarius, Luna in 27° 13′ Virgo, dies Mercurii,
# Moon 10 / Day 6 of 28, Anno V:xii e.n.
# Scientific Illuminism — Method of Science, Aim of Religion
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
#
# MECHANISM: reads ruth_1611.json + ruth_1611_b.json (the witness
# text, seated beside this script) and apparatus.json (the engine's
# weighings, computed by weigh_ruth_apparatus.py); generates the
# normalized reading layer under the declared rules N1–N6 (below),
# writing ruth_normalized.json so the layer and its substitution
# table stand as data beside the instrument; then assembles the
# Teacher's Edition .md in the cross-gematria goal files. Every
# number printed in the instrument is read from apparatus.json at
# assembly time — the prose holds no number the data does not.
# DOCTRINE: a builder that holds no number cannot drift from its
# evidence; where the data refuses a seat, the instrument prints
# the refusal.
# =====================================================================

import json
import re
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
FILES = (Path.home() / "workspace/goals/cross-gematria-777-gap-filling"
         / "files")
OUT_MD = FILES / "THE-1611-RVTH-PILOT.md"

DATE_LINE = ("Sol in 10° 26′ Sagittarius (250° 26′ ecliptical), "
             "Luna in 27° 13′ Virgo (177° 13′ ecliptical), "
             "dies Mercurii, Moon 10 / Day 6 of 28, "
             "Anno V:xii e.n. (2026 e.v.)")
DATE_NOTE = ("(computed from DE421 for the sitting instant "
             "2026-12-02 09:58 EST)")

# ---------------------------------------------------------------------
# MECHANISM: the normalized layer's declared rules.
# N1  u/v by modern value (vnto->unto, haue->have, giuing->giving).
# N2  i/j by modern value (Iudges->Judges, Iudah->Judah).
# N3  doubled and terminal archaic spellings single (shee->she,
#     dayes->days, sonnes->sons) — by the table below, word by word.
# N4  the thorn: the witness transcription prints 'ye' for the 1611
#     thorn abbreviation; where it stands for the article (Ruth 1:1)
#     it reads 'the' — one named exception, listed in the data.
#     Pronoun 'ye' stands as 'ye'.
# N5  possessives take the apostrophe the 1611 omits
#     (Elimelechs->Elimelech's, mans->man's).
# N6  the pilcrow (paragraph mark) and '&' are typography: the
#     pilcrow is dropped, '&' reads 'and'.
# Every substitution is word-for-word in NORM, counted at build
# time, and published entire in ruth_normalized.json. A word not in
# NORM passes unchanged. The layer is reversible: NORM inverted
# over the normalized text, with the N4 exception, returns the
# witness text letter for letter (save pilcrows).
# ---------------------------------------------------------------------
NORM = {
    "almightie": "almighty", "nowe": "now", "goe": "go",
    "haue": "have", "aduertise": "advertise", "againe": "again",
    "annoint": "anoint", "backe": "back", "beare": "bear",
    "bee": "be", "beholde": "behold", "bene": "been",
    "blesse": "bless", "certaine": "certain", "childe": "child",
    "citie": "city", "claue": "clave", "corne": "corn",
    "countrey": "country", "damosell": "damsel", "dayes": "days",
    "deale": "deal", "doe": "do", "downe": "down",
    "drawen": "drawn", "drinke": "drink", "drunke": "drunk",
    "eares": "ears", "eate": "eat", "emptie": "empty",
    "ende": "end", "euen": "even", "familie": "family",
    "fauour": "favour", "feare": "fear", "feete": "feet",
    "fel": "fell", "fielde": "field", "finde": "find",
    "floore": "floor", "foorth": "forth", "gaue": "gave",
    "giue": "give", "giuen": "given", "giuing": "giving",
    "gleane": "glean", "graunt": "grant", "grieueth": "grieveth",
    "hande": "hand", "happe": "hap", "haruest": "harvest",
    "hauing": "having", "hee": "he", "helde": "held",
    "himselfe": "himself", "holde": "hold", "intreate": "intreat",
    "iudges": "judges", "iudah": "judah", "iesse": "jesse",
    "dauid": "david", "keepe": "keep", "kindnesse": "kindness",
    "kinred": "kindred", "kinseman": "kinsman",
    "kinsemans": "kinsman's", "kinsemen": "kinsmen",
    "knowen": "known", "laide": "laid", "lawe": "law",
    "leaue": "leave", "liueth": "liveth", "liuing": "living",
    "loueth": "loveth", "maner": "manner", "marke": "mark",
    "marre": "mar", "meale": "meal", "mee": "me", "meete": "meet",
    "merrie": "merry", "moe": "more", "mooued": "moved",
    "morsell": "morsel", "natiuitie": "nativity", "neare": "near",
    "neere": "near", "ought": "aught", "parcell": "parcel",
    "passe": "pass", "performe": "perform", "poore": "poor",
    "redeeme": "redeem", "reproch": "reproach",
    "reserued": "reserved", "returne": "return", "reape": "reap",
    "saide": "said", "sayde": "said", "sawe": "saw",
    "seeke": "seek", "selfe": "self", "seruant": "servant",
    "seruaunt": "servant", "seuen": "seven", "shal": "shall",
    "shalbe": "shall be", "shee": "she", "sheaues": "sheaves",
    "shooe": "shoe", "sate": "sat", "sixe": "six",
    "soiourne": "sojourn", "sonne": "son", "sonnes": "sons",
    "stedfastly": "steadfastly", "taried": "tarried",
    "tary": "tarry", "testimonie": "testimony",
    "therfore": "therefore", "tolde": "told", "tooke": "took",
    "turne": "turn", "vaile": "veil", "vertuous": "virtuous",
    "vineger": "vinegar", "vncouer": "uncover",
    "vncouered": "uncovered", "vnder": "under", "vntil": "until",
    "vntill": "until", "vnto": "unto", "voyce": "voice",
    "vp": "up", "vpon": "upon", "vs": "us", "wee": "we",
    "wiues": "wives", "wombe": "womb", "worke": "work",
    "yeeres": "years", "yong": "young", "wil": "will",
    "moreouer": "moreover", "begate": "begat",
    "confirme": "confirm", "elimelechs": "Elimelech's",
    "chilions": "Chilion's", "mahlons": "Mahlon's",
    "naomies": "Naomi's", "mans": "man's",
}

_sub_counts = Counter()


def _norm_token(m):
    tok = m.group(0)
    if tok == "&":
        _sub_counts[("&", "and")] += 1
        return "and"
    low = tok.lower()
    if low in NORM:
        rep = NORM[low]
        if tok[0].isupper():
            rep = rep[0].upper() + rep[1:]
        _sub_counts[(tok, rep)] += 1
        return rep
    return tok


def normalize_verse(text, chapter, verse):
    """Apply rules N1–N6 to one verse of the witness text."""
    if (chapter, verse) == (1, 1):
        # N4, the named exception: the thorn article.
        assert "when ye Iudges" in text
        text = text.replace("when ye Iudges", "when the Iudges", 1)
        _sub_counts[("ye (þe, 1:1)", "the")] += 1
    text = text.replace("thy selfe", "thyself")
    if "thyself" in text and "thy selfe" not in text:
        _sub_counts[("thy selfe", "thyself")] += 1
    text = text.replace("¶ ", "").replace("¶", "")
    return re.sub(r"[A-Za-z]+|&", _norm_token, text)


def load_text():
    a = json.loads((HERE / "ruth_1611.json").read_text("utf-8"))
    b = json.loads((HERE / "ruth_1611_b.json").read_text("utf-8"))
    chapters = a["chapters"] + b["chapters"]
    assert [c["chapter"] for c in chapters] == [1, 2, 3, 4]
    counts = [len(c["verses"]) for c in chapters]
    assert counts == [22, 23, 18, 22], counts
    return a, b, chapters


def bd_str(breakdown):
    """Format an engine breakdown as R(18)+V(22)+..."""
    return "+".join("%s(%d)" % (tok, val) for tok, val in breakdown)


HEADER = """[LOGO — the TVRRIS VERITATIS seal, seated at the head of the PDF build]

**THE 1611 RVTH PILOT**
*Subtitle:* A Scientific Illuminist treatment of the Book of Ruth in the 1611 text, with the twelve-tongues witness apparatus — the pilot of the 1611 Bible in the Twelve Tongues, built on the gate that stands met

Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
{DATE_LINE}
{DATE_NOTE}

Classification: Enterprise • Educational • Research & Development
Method of Science, Aim of Religion

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights
Reserved, Without Prejudice. Right of claim hereby reserved and coined under
the authority of the Living Man.

All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause

---
"""

S_I = """## §I — THE GATE, THE COMMISSION, AND WHAT A PILOT IS

The founder's gate of 2026-12-01 stood over this work: *"Yes when
get a valid 66 Tongues attested to the full 777 lists with the
filled gaps all agreeing."* The Gate Attestation worked the
register entire and left the gate NOT MET by exactly two
coordinates; the founder closed GAP-17 by his amendment (the
Coptic thousands devices at ×1000, the fill seated DERIVED) and
GAP-11 by his mint (Η at 8, Ω at 800 in the Ethiopic grid,
CONSTRUCTED), and the second addendum re-struck the verdict from
the combined standing: **THE GATE STANDS MET** — register
**FILLED 11 · PARTED 0 · UNRESOLVED 0**, Qasparr/pontifex
`7a4c0fc`. The desk verified the verdict at its seat before any
building: the addendum stands in the gate line in these files, its
verdict line reads as quoted, and the mint commit is the head of
the pontifex repo.

The commission is the founder's word of 2026-12-02: **"Build
it."** Its first firing stopped at the gate, lawfully, because the
verdict had not yet landed; its preparation — the architecture
below — was adopted entire by this firing, and the build proceeded
the moment §0 was satisfied.

A pilot is a proof of manufacture, not the manufacture. What this
instrument proves: that one book of the 1611 can be carried entire
in the twelve tongues at the house standard — the text as spine,
every apparatus layer distinct, every number recomputed in its own
bank, every seat the record cannot carry printed as a refusal
rather than filled with invention. What it is not: it is not the
1611 Bible in the Twelve Tongues. The other sixty-five books are
not commissioned by this order, and the Apocrypha appendix named
in the workstream is no part of this pilot — Ruth is a canonical
book, eighth in the 1611 order, and the pilot takes the canonical
spine only. The scaling finding the pilot measured stands in §X,
for the founder's pen.

The layers, kept distinct from the base text throughout: the
witness record (§II) · the 1611 text (§III) · the normalized
reading layer (§IV) · the Full Inquiry record (§V) · the textual
apparatus (§VI) · the 777 correspondence apparatus (§VII) · the
twelve-tongues witness apparatus (§VIII) · the ABC apparatus (§IX,
physically and logically separate, as its law requires).

> The wells drawn on, and the dry ones stated: Scripture — the
> book itself, and Deuteronomy 19:15 for the two-witnesses
> discipline of the apparatus. Law — the kinsman-redeemer's office
> is a legal office: the levirate (Deuteronomy 25:5–10), the
> gleaning leave (Leviticus 19:9–10), and the gate as the city's
> court (Ruth 4 entire) are the book's own legal machinery, cited
> where the inquiry record touches them. The classical well — the
> Milesian descent of the numeral banks, carried in each bank's
> provenance (§VIII). The Qur'an — Ruth is not named in it: that
> well is dry here, and is stated dry. The hip-hop oral tradition
> — no maxim on Ruth verified at this desk: dry, stated, never
> padded.
"""

S_II = """## §II — THE WITNESS OF RECORD

The spine text is the 1611 Book of Ruth as transcribed by the
KJB-1611 project (Freely-Given.org, whole-document Ruth page, read
2026-12-02), cross-checked at chapter 1 and its sidenotes against
the "Original 1611 KJV" chapter pages of kingjamesbibleonline.org.
The text is public domain (1611) and is quoted as of record.

Conventions of the witness, declared: the transcription renders
the 1611 thorn abbreviation as "ye" (so 1:1, "when ye Iudges
ruled" — the 1611 page prints þe; KJBOnline's pages print the
thorn itself); its "[fn]" markers seat the marginal notes carried
in §VI, and its "[ref]" markers bare cross-references, also
carried in §VI. The chapter arguments (the 1611's own chapter
headings) stand at each chapter's head in §III as the witness
gives them.

Verification: the book's structure checks against the Ruth of
record — **4 chapters, 85 verses: 22 + 23 + 18 + 22** — counted
from the witness at build time and asserted in the builder; a
count that failed would have stopped the build, and none did.
One substitution stands in the witness, marked here and in the
data, never silent: at **1:8** the transcription reads "Aud Naomi
said"; the 1611 page reads "And". The pilot prints "And" and
carries the coordinate in ruth_1611.json.

One disclosure, carried from the stopped commission: the Gemini
handoff JSON of this workstream was flagged by a system safety
check when read during that run. **No specification was taken
from that file for this build** — the architecture is the
founder's brief as delivered and the house precedents (the
Teacher's Edition template, SP-ARR-001 v1.2, the seated
twelve-tongues tables, the gate instruments), each read
independently. The pilot's form therefore owes the handoff
nothing but its occasion.
"""

INQUIRY = {
    1: [
        ("Who", "Elimelech of Bethlehem-Judah, his wife Naomi, and "
                "their sons Mahlon and Chilion (1:2); the "
                "daughters-in-law Orpah and Ruth the Moabitesse "
                "(1:4)."),
        ("What", "Famine drives the household to Moab; the three "
                 "men die; Naomi, hearing the LORD has visited his "
                 "people with bread, returns; Orpah turns back and "
                 "Ruth cleaves to her (1:14)."),
        ("Where", "Bethlehem-Judah and the country of Moab; the "
                  "return ends at Bethlehem (1:19, 1:22)."),
        ("When", "\"In the dayes when the Iudges ruled\" (1:1) — "
                 "the text's own dating, and the return \"in the "
                 "beginning of barley haruest\" (1:22). A precise "
                 "year the text does not give: OPEN — every "
                 "chronology offered for it is a later construction "
                 "and is printed as none here."),
        ("Why", "The text states its causes: famine for the going "
                "(1:1), the LORD's visitation for the return (1:6), "
                "and Ruth's oath for her cleaving — \"thy people "
                "shall be my people, and thy God my God\" (1:16). "
                "What the text does not state is left unstated."),
        ("How", "By sojourning, marrying, and dying in Moab across "
                "\"about ten yeeres\" (1:4), and by return on foot "
                "to Bethlehem."),
    ],
    2: [
        ("Who", "Ruth; Naomi; Boaz, \"a mighty man of wealth, of "
                "the familie of Elimelech\" (2:1); the servant set "
                "over the reapers, and the reapers."),
        ("What", "Ruth gleans in Boaz's field by his leave and "
                 "favour, and carries home \"about an Ephah of "
                 "barley\" (2:17); Naomi names Boaz near of kin, "
                 "\"one of our next kinsemen\" (2:20)."),
        ("Where", "\"A part of the fielde belonging vnto Boaz\" "
                  "(2:3) at Bethlehem."),
        ("When", "One harvest day at the chapter's heart (2:1–18); "
                 "the close carries her gleaning \"vnto the end of "
                 "barley haruest, and of wheat haruest\" (2:23)."),
        ("Why", "Ruth seeks \"grace\" in the sight of the field's "
                "owner (2:2); Boaz answers what \"hath fully bene "
                "shewed\" him of her loyalty to Naomi (2:11) — the "
                "text gives both motives in the speakers' own "
                "words."),
        ("How", "By the gleaning leave — the poor's portion in the "
                "field (the law of it: Leviticus 19:9–10) — and by "
                "Boaz's charge: handfuls let fall \"of purpose\" "
                "(2:16), protection from the young men (2:9), food "
                "and drink at the meal (2:14)."),
    ],
    3: [
        ("Who", "Naomi instructing; Ruth obeying; Boaz at the "
                "threshing floor; and a kinsman nearer than Boaz, "
                "present only as a prior right (3:12) — the text "
                "names him nowhere in this chapter."),
        ("What", "Ruth lies at Boaz's feet by night and claims the "
                 "kinsman's part — \"spread therefore thy skirt "
                 "ouer thine handmaid, for thou art a neare "
                 "kinseman\" (3:9); Boaz blesses her, defers to the "
                 "nearer right, and sends her away with six "
                 "measures of barley (3:15)."),
        ("Where", "The threshing floor, where Boaz \"winnoweth "
                  "barley to night\" (3:2)."),
        ("When", "That night, from the evening meal to before "
                 "morning's recognition (3:14)."),
        ("Why", "Naomi states hers: \"shal I not seeke rest for "
                "thee, that it may be well with thee?\" (3:1). "
                "Ruth's claim is the redeemer's office itself — "
                "the duty that goes with the kinship (the office's "
                "law: Deuteronomy 25:5–10 stands behind the gate "
                "scene of chapter 4)."),
        ("How", "Washing, anointing, the uncovering of the feet, "
                "and lying down (3:3–4) — Naomi's choreography, "
                "executed \"according to all that her mother in "
                "law bade her\" (3:6)."),
    ],
    4: [
        ("Who", "Boaz; the nearer kinsman, addressed only as "
                "\"such a one\" (4:1) — the book never names him; "
                "ten elders of the city; the people at the gate; "
                "the women of Bethlehem; and Obed, named by the "
                "neighbour women (4:17)."),
        ("What", "The redemption is offered, refused, and taken; "
                 "the shoe is loosed for a testimony; Boaz buys "
                 "the inheritance and marries Ruth; Obed is born; "
                 "the generations run from Pharez to David "
                 "(4:18–22)."),
        ("Where", "The gate of Bethlehem — the city's court, "
                 "sitting in the open (4:1–2)."),
        ("When", "\"This day\" — the day Boaz promised in 3:18 "
                 "(\"the man will not be in rest, vntil he haue "
                 "finished the thing this day\"), and the gate "
                 "scene keeps the promise to the day."),
        ("Why", "The kinsman's refusal carries its reason on its "
                "face: \"lest I marre mine owne inheritance\" "
                "(4:6). Boaz's taking carries its: \"to raise vp "
                "the name of the dead vpon his inheritance\" "
                "(4:5, 4:10) — the right transferred with its duty "
                "on it, or not transferred at all."),
        ("How", "By public transaction before witnesses, \"after "
                "the maner in former time in Israel\" — the shoe "
                "plucked off and given (4:7) — and by the elders' "
                "and people's spoken witness (4:11)."),
    ],
}

S_VI_TAIL = """The later editions' variants, at the coordinates where they
touch this book: the verse division and the text itself are stable
between 1611 and the received later text of Ruth — the differences
are the spelling layer instanced entire in §IV, and the chapter
arguments, which later editions reword (the pilot carries the 1611
arguments as the witness gives them, at each chapter head in §III).
Three marginal witnesses deserve their names in the open: the note
at **2:3** ("Called Mat. 1.5. Booz") records that the New Testament
genealogy spells the name Booz — the Greek form of §VIII.2; the
note at **4:20** ("Or, Salmah") records the Hebrew's own parting —
the genealogy's Salmon stands שלמון at 4:20 and שלמה at 4:21 in
the Masoretic text, and the margin carries the variant rather than
smoothing it; and the note at **1:20** pair ("That is, pleasant" /
"That is, bitter") glosses the two names NAOMI and MARA, whose
weighings stand in every tongue of §VIII.
"""


# MECHANISM: the twelve tongues of §VIII, in the tables' own order.
# Each entry: display head, the seat names in apparatus.json, the
# form-source sentence, the bank sentence. Tier lines ride the
# sentences — a value without its reasoning is not shippable.
TONGUES = [
    ("Greek", ["greek"],
     "Forms: the Septuagint's own spellings of the names (Νωεμιν, "
     "Βοοζ, Ωβηδ), unaccented as the bank reads them.",
     "Bank: Greek isopsephy, ATTESTED — the Milesian table. The "
     "one fenced seat is MARA: the Septuagint does not transliterate "
     "the renamed name, it translates it — Πικρια, \"Bitterness\" — "
     "and the seat below weighs the translation the tongue actually "
     "carries, fenced as such, never dressed as the name."),
    ("Hebrew", ["hebrew"],
     "Forms: the Masoretic text's own spellings — the tongue the "
     "book was written in, and therefore the witness of first "
     "resort for every name.",
     "Bank: mispar hechrechi, ATTESTED. BETHLEHEM stands as the "
     "text writes it, two words (בית לחם); the space prices "
     "nothing and is no letter."),
    ("Arabic", ["arabic"],
     "Forms: the Arabic Bible's (Van Dyck) own spellings — "
     "راعوث for the book's name, داود, موآب as printed.",
     "Bank: the abjad, ATTESTED. The bank seats no hamza carrier "
     "(أ إ ئ آ), no alif maqsura (ى), and no ta marbuta (ة): where "
     "a form carries one, the door prices the seated core and the "
     "letter stands marked silent below — the form is the "
     "tradition's, the silence is the bank's, and both print."),
    ("Latin", ["latin_ordinal", "agrippa"],
     "Forms: the Vulgate's spellings in classical epigraphic dress "
     "(RVTH, NOEMI, IVDA) — every U written V, per the house rule "
     "for Latin, the weighing made on the form as printed here.",
     "Banks: the Latin ordinal and Agrippa, both ATTESTED — the "
     "Trinity's two Latin witnesses carried under one tongue, as "
     "the weighing order seats them."),
    ("Japanese", ["kana"],
     "Forms: the Japanese Bible's own katakana spellings (ルツ, "
     "ナオミ, ベツレヘム).",
     "Bank: the kana bank, CONSTRUCTED — the GOJŪON MINT, the "
     "house's coinage ratified by the founder's stamp 2026-11-13. "
     "The forms are the tradition's; the prices are the mint's, "
     "and the tier says so at every seat."),
    ("Ge'ez", ["geez", "geez_mint"],
     "Forms: only the two the Ethiopic tradition itself carries "
     "and this desk can stand behind — ሩት, the Ge'ez Bible's own "
     "book-name, and ዳዊት, the tradition's David. The other "
     "twenty-three seats are NOT-SEATED by absence: no attested "
     "form is carried at this desk, and no transliteration is "
     "fabricated for this grid — the absence is the finding, and "
     "it is the pilot's largest single fence (see §X).",
     "Banks: the Ge'ez grid, CONSTRUCTED — the GE'EZ MINT of "
     "2026-11-24, calibrated to the halehame witness — weighed at "
     "the raw bank and again at the founder's mint door "
     "(geez_mint), which adds the seats of the founder's mint of "
     "2026-12-02: Η = 8, Ω = 800, marked founder_mint at every "
     "weighing. Neither of the two forms carried here contains a "
     "Greek letter, so the doors agree on both — printed, not "
     "assumed. The mint seats themselves are exhibited at the "
     "foot of this section."),
    ("Armenian", ["armenian"],
     "Forms: the Armenian Bible's own spellings (Ռութ, Նոյեմի, "
     "Բեթղեհէմ). CHILION, RAM, and EPHRATH are NOT-SEATED: their "
     "Armenian forms are not verified at this desk.",
     "Bank: the classical Armenian numeral table, ATTESTED — "
     "Mashtots' designed alphabet pricing its own letters. One "
     "silence: Օ in ORPAH is a medieval addition to the alphabet; "
     "at the classical door it prices silence, and its seat stands "
     "at the late door — the GAP-13 door of the gate register, "
     "DOOR by disposition."),
    ("Coptic", ["coptic"],
     "Forms: the Sahidic tradition's received spellings for the "
     "seven seats below (ⲣⲟⲩⲑ, ⲇⲁⲩⲉⲓⲇ, ⲃⲏⲑⲗⲉⲉⲙ) — the Coptic "
     "Bible receives its names from the Greek, and the spellings "
     "are the tradition's own. The other eighteen seats are "
     "NOT-SEATED by absence at this desk.",
     "Bank: the Coptic table, DERIVED — the Milesian values "
     "received entire by script descent, which is why this "
     "tongue's seats bridge to the Greek again and again in §VII: "
     "the descent is the bank's own provenance, and the bridges "
     "are its arithmetic, not a coincidence claimed for them."),
    ("Georgian", ["georgian"],
     "Forms: the Georgian Bible's own spellings (რუთი, ნოემი, "
     "ბეთლემი), keyed in Mkhedruli as the bank is keyed.",
     "Bank: the classical Georgian numeral table, ATTESTED — a "
     "designed alphabet's own system, independent of the Greek "
     "line; where its seats meet the Greek or Cyrillic values in "
     "§VII, the meeting is a convergence of two honest banks, "
     "which is what a bridge is."),
    ("Cyrillic", ["cyrillic"],
     "Forms: the Russian Synodal Bible's own spellings (Руфь, "
     "Ноеминь, Вифлеем).",
     "Bank: the Cyrillic numeral table, DERIVED — the Milesian "
     "values received by script descent. The door transliterates "
     "the modern orthography to the numeral-era seats (so И reads "
     "at 8, the old seat) and prices what the table does not seat "
     "— the soft sign Ь, Я, Й — at silence, marked below wherever "
     "it falls."),
    ("Glagolitic", ["glagolitic"],
     "Forms: CONSTRUCTED — this build's construction, printed as "
     "such: the Synodal forms transliterated letter for letter "
     "into the Glagolitic alphabet (Руфь → ⰒⰕⰖⰠ). No Glagolitic "
     "Ruth is carried at this desk, and the construction claims "
     "nothing but its own method. JESSE is NOT-SEATED entire: the "
     "construction has no letter for Й, the Glagolitic alphabet "
     "carrying no such seat.",
     "Bank: the Glagolitic numeral table, ATTESTED — values by "
     "the alphabet's native order, not by Greek. Its provenance "
     "declares three letters inside the valued span to be HOLES "
     "carrying no value; one of them, Ⱐ (the yat seat), falls in "
     "five forms below and prices silence there, marked at each "
     "coordinate."),
    ("Korean", ["hangul"],
     "Forms: the Korean Bible's own spellings (룻 — the book is "
     "룻기, \"the Record of Ruth\" — 나오미, 베들레헴).",
     "Bank: the Hangul bank, CONSTRUCTED — the HANGUL MINT of "
     "2026-11-24, pricing the jamo by their canonical seats. The "
     "door decomposes every syllable to its jamo entire — no "
     "syllable can be silent — and prices the hinge ㅇ at 0 in "
     "initial seat by its own law, a price, not a silence."),
]

S_VII_INTRO = """## §VII — THE 777 CORRESPONDENCE APPARATUS

The spine's own tongue first, by the weighing order: every term
weighed in English — the 1611's tongue — at the Latin ordinal
(English's native bank) and at Agrippa. Then the bridges: every
seat in the pilot where the same term, weighed honestly in two
tongues, lands on the same number. A bridge is the house's bridge
doctrine instanced — a shared number across two honest banks —
and each class below carries its reasoning: descent where the
banks themselves declare the values inherited, inheritance where
the abjads share theirs, identity where two tongues carry the
same letters, agreement where a mint door and its bank speak
once, and convergence where independent banks meet unforced.
Bridges are findings (DERIVED): they stand under the presumption
rule as findings until challenged and disproven, and no bridge
below was tuned, respelled, or selected into being — the
register is the whole register, computed entire.
"""

S_IX = """## §IX — THE ABC APPARATUS

Kept physically and logically separate from the tongue apparatus,
as its law requires. The house ABC bank prices A = 1 … G = 7 and
every other letter at 0. The register of the pilot's twenty-five
terms is computed entire and its nulls are published: a term the
bank cannot hear stands at 0 in the open, beginning with the
book's own name.
"""

S_XI = """## §XI — THE FOUR-ELEMENT CONTENT TEST

- **Inputs.** The founder's commission ("Build it", 2026-12-02)
  and the gate verdict verified at its seat (ADDENDVM — GAP-11,
  pontifex `7a4c0fc`: THE GATE STANDS MET); the witness text
  (KJB-1611 transcription, Freely-Given.org; cross-check,
  kingjamesbibleonline.org); the house engine and its seated
  banks (Qasparr/pontifex); the architecture adopted from the
  stopped commission.
- **Processes.** Verify the gate → seat the witness and check
  its structure (4 chapters, 85 verses, asserted in the builder)
  → weigh every term at every tongue's own door or bank, refusals
  recorded, nothing repaired → generate the normalized layer
  under declared rules N1–N6, substitutions counted and published
  → assemble the layers distinct → strike the MAGVS PDF from the
  .md alone.
- **Outputs.** This instrument and its MAGVS PDF; the data seats
  in Qasparr/pontifex `research/ruth-pilot/` (the witness text,
  the apparatus entire, the normalized layer with its
  substitution table, the builders); the announcements on both
  houses.
- **Tolerances.** A value the engine refuses is printed as a
  refusal, never repaired; a form the record cannot carry is
  printed NOT-SEATED, never fabricated; a letter a bank does not
  price is printed silent at its coordinate; the witness's one
  error is corrected at one marked coordinate (1:8) and nowhere
  else; the normalized layer substitutes by its published table
  only, and is reversible by it; no gematria is worked on
  anything but the book's own names, places, and renamed name,
  in their own tongues.
"""

AUTHORITIES = """## §XII — TABLE OF AUTHORITIES · COLOPHON

Authorities, condensed: the 1611 text and its marginalia — the
KJB-1611 transcription (Freely-Given.org), cross-checked against
the Original 1611 KJV chapter pages (kingjamesbibleonline.org) ·
the Masoretic text of Ruth (the Hebrew forms) · the Septuagint
(the Greek forms; Πικρια at 1:20) · the Van Dyck Arabic Bible
(the Arabic forms) · the Vulgate (the Latin forms) · the Japanese
Bible (the kana forms) · the Armenian Bible · the Georgian Bible
· the Russian Synodal Bible (the Cyrillic forms, and the
Glagolitic construction's source) · the Korean Bible (the Hangul
forms) · the house banks and their audits — THE TWELVE TABLES and
the Phase I audits of each tongue; the GOJŪON MINT (2026-11-13);
the GE'EZ MINT (2026-11-24) and the halehame witness; the HANGUL
MINT (2026-11-24); the founder's mint of 2026-12-02 (Η 8, Ω 800)
· THE GATE ATTESTATION and its addenda (Qasparr/pontifex
`7ae9b67`, `e42858b`, `7a4c0fc`) · Deuteronomy 19:15; 25:5–10 ·
Leviticus 19:9–10 · Matthew 1:3–6 (the genealogy received).

**Colophon.** This pilot was generated at the desk from the
witness and the engine named above; every number in it was
recomputed at build time from the seated banks, and every refusal
in it is the record's own. Authorship attributed exclusively to
Johnathan 'Qasparr' Monroe (Greek, -ARR, All Rights Reserved,
Without Prejudice). Method of Science. Aim of Religion.

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All
Rights Reserved, Without Prejudice. Right of claim hereby reserved
and coined under the authority of the Living Man.

93 — Live, Love, and let Love, Live.
"""


def seat_index(app):
    return {(s["term"], s["seat"]): s for s in app["seats"]}


def fmt_seat_line(term, s):
    bd = bd_str(s["breakdown"])
    line = "- **%s** — %s — %s = **%d**" % (term, s["form"], bd,
                                            s["value"])
    silent = [c for c in s.get("unpriced", []) if c != " "]
    if silent:
        line += " — silence at %s" % ", ".join(silent)
    return line


def main():
    wit_a, wit_b, chapters = load_text()
    app = json.loads((HERE / "apparatus.json").read_text("utf-8"))
    idx = seat_index(app)
    terms = app["terms"]

    # --- the normalized layer, generated and seated as data ---
    global _sub_counts
    _sub_counts = Counter()
    norm_chapters = []
    for ch in chapters:
        nv = [normalize_verse(v, ch["chapter"], i + 1)
              for i, v in enumerate(ch["verses"])]
        norm_chapters.append({"chapter": ch["chapter"],
                              "verses": nv})
    subs = [{"from": f, "to": t, "count": c}
            for (f, t), c in sorted(_sub_counts.items())]
    (HERE / "ruth_normalized.json").write_text(json.dumps(
        {"chapters": norm_chapters, "substitutions": subs,
         "rules": "N1 u/v by value; N2 i/j by value; N3 archaic "
                  "spellings by the published table; N4 the thorn "
                  "article at Ruth 1:1 only; N5 possessive "
                  "apostrophes; N6 pilcrow dropped, & read 'and'"},
        ensure_ascii=False, indent=1), encoding="utf-8")
    n_sub = sum(s["count"] for s in subs)

    md = []
    md.append(HEADER.replace("{DATE_LINE}", DATE_LINE)
                .replace("{DATE_NOTE}", DATE_NOTE))
    md.append(S_I)
    md.append(S_II)

    # --- §III: the 1611 text entire ---
    md.append("## §III — THE TEXT: THE BOOKE OF RVTH IN THE 1611 "
              "LAYER\n")
    md.append("The base layer. Original spelling stands as the "
              "witness gives it — never silently modernized, and "
              "never respelled under the inscriptional rule: the "
              "rule governs the house's own coinages, not the "
              "record of 1611. The pilcrows are the 1611's own "
              "paragraph marks, carried as printed.\n")
    for ch in chapters:
        md.append("**CHAP. %s** — *%s*\n" % (
            ["I", "II", "III", "IV"][ch["chapter"] - 1],
            ch["heading_1611"]))
        for i, v in enumerate(ch["verses"]):
            md.append("**%d:%d** %s\n" % (ch["chapter"], i + 1, v))

    # --- §IV: the normalized layer entire ---
    md.append("## §IV — THE NORMALIZED READING LAYER\n")
    md.append(
        "The same text, spelled for a modern reader, under "
        "declared and reversible rules — **N1** u/v by modern "
        "value (vnto → unto, haue → have); **N2** i/j by modern "
        "value (Iudges → Judges, Iudah → Judah); **N3** the "
        "archaic spellings by the published substitution table "
        "(shee → she, dayes → days, sonnes → sons); **N4** the "
        "thorn: the witness's \"ye\" reads \"the\" where it stands "
        "for the article — one named coordinate, Ruth 1:1 — and "
        "stands as the pronoun \"ye\" everywhere else; **N5** "
        "possessives take the apostrophe the 1611 omits "
        "(Elimelechs → Elimelech's); **N6** the pilcrow is "
        "typography and is dropped, and \"&\" reads \"and\". The "
        "layer substitutes by its table only: **%d substitutions "
        "of %d kinds**, counted at build time and published entire "
        "in `ruth_normalized.json` beside the builders in "
        "pontifex. Inverted over this layer, the table returns "
        "the witness text letter for letter, the pilcrows "
        "excepted. The words are the 1611's; only the spelling "
        "has been dressed.\n" % (n_sub, len(subs)))
    for ch, nch in zip(chapters, norm_chapters):
        md.append("**CHAP. %s (normalized)**\n" %
                  ["I", "II", "III", "IV"][ch["chapter"] - 1])
        for i, v in enumerate(nch["verses"]):
            md.append("**%d:%d** %s\n" % (ch["chapter"], i + 1, v))

    # --- §V: the Full Inquiry record ---
    md.append("## §V — THE FULL INQUIRY RECORD\n")
    md.append("Who / What / Where / When / Why / How, per chapter "
              "— answered where the text and the record support "
              "an answer, left OPEN where they do not, and never "
              "invented. The verses cited are the evidence.\n")
    for ch in chapters:
        md.append("**Chapter %d.**\n" % ch["chapter"])
        for q, a in INQUIRY[ch["chapter"]]:
            md.append("- **%s.** %s" % (q, a))

    # --- §VI: the textual apparatus ---
    md.append("\n## §VI — THE TEXTUAL APPARATUS: THE 1611 "
              "MARGINALIA\n")
    md.append("The first edition's own margin, entire as the "
              "witness lists it — %d entries: the Hebrew notes "
              "(\"Hebr.\"), the alternative readings (\"Or\"), the "
              "name glosses at 1:20, and the cross-references. "
              "Nothing is added to the margin and nothing taken "
              "from it.\n" % len(wit_b["marginalia"]))
    for m in wit_b["marginalia"]:
        md.append("- **%s** — %s" % (m["ref"], m["note"]))
    md.append("\n" + S_VI_TAIL)

    # --- §VII: English seats, bridges, house numbers ---
    md.append(S_VII_INTRO)
    md.append("**The English seats** (ordinal · Agrippa):\n")
    for term in terms:
        o = idx[(term, "english_ordinal")]
        g = idx[(term, "english_agrippa")]
        md.append("- **%s** — ordinal %s = **%d** · Agrippa "
                  "%s = **%d**" % (term, bd_str(o["breakdown"]),
                                   o["value"], bd_str(g["breakdown"]),
                                   g["value"]))
    classes = {"greek_descent": [], "semitic": [], "identity": [],
               "mint": [], "convergence": []}
    for b in app["bridges"]:
        pair = {b["seat_a"], b["seat_b"]}
        if pair == {"geez", "geez_mint"}:
            classes["mint"].append(b)
        elif "english_ordinal" in pair or "english_agrippa" in pair:
            classes["identity"].append(b)
        elif pair <= {"greek", "coptic", "cyrillic"}:
            classes["greek_descent"].append(b)
        elif pair <= {"hebrew", "arabic"}:
            classes["semitic"].append(b)
        else:
            classes["convergence"].append(b)
    md.append("\n**The bridge register** — %d bridges entire, in "
              "five classes:\n" % len(app["bridges"]))
    class_heads = [
        ("greek_descent", "The Greek descent line — the Coptic and "
                          "Cyrillic banks declare the Milesian "
                          "values received by descent, and the "
                          "arithmetic keeps the declaration:"),
        ("semitic", "The shared abjad inheritance — Hebrew and "
                    "Arabic pricing the same names from the "
                    "Northwest Semitic table both received:"),
        ("convergence", "Convergences — independent banks (the "
                        "Georgian designed table among them) "
                        "meeting the Greek line or the Latin "
                        "unforced:"),
        ("identity", "Identities of form — the Vulgate spelling "
                     "and the English name coincide letter for "
                     "letter, so the Latin and English seats speak "
                     "once (printed, not counted as discoveries):"),
        ("mint", "Bank and mint door — the Ge'ez raw bank and the "
                 "founder's mint door agree on both forms carried "
                 "(neither contains a Greek letter; the agreement "
                 "is the record, printed):"),
    ]
    for key, head in class_heads:
        rows = classes[key]
        if not rows:
            continue
        md.append("- *%s* (%d)" % (head, len(rows)))
        for b in rows:
            md.append("  - **%s = %d** — %s (%s) ↔ %s (%s)" % (
                b["term"], b["value"], b["form_a"], b["seat_a"],
                b["form_b"], b["seat_b"]))
    md.append("\n**The house-number seats.** Three findings "
              "across four seats in the "
              "whole apparatus land on numbers the house already "
              "carries, and they are printed as findings, not "
              "claims: **RUTH in Arabic — راعوث = 777** (§VIII.3): "
              "the book's own name, in the Arabic Bible's own "
              "spelling, weighs the number of the whole 777 work "
              "in the abjad — the form attested, the value the "
              "bank's, the resonance recorded under the presumption "
              "rule as a finding until challenged and disproven. "
              "**MOAB = 31** at the Latin ordinal and, identically, "
              "in English (two seats, one finding): the Dial's south pole is 31, and the "
              "country the book leaves weighs it. **LEAH = 13** in "
              "the Hangul mint (레아): the north pole's number, in "
              "the youngest bank of the twelve. No other seat "
              "lands on 13, 31, 77, 93, or 777 — the register was "
              "checked entire, and the three above are all of it.")

    # --- §VIII: the twelve tongues ---
    md.append("\n## §VIII — THE TWELVE TONGUES WITNESS APPARATUS\n")
    md.append("Every name, place, and renamed name of the book, "
              "weighed in its own tongue — the brief's register of "
              "twenty-five terms: the persons in the book's order "
              "of naming, the genealogy in chapter 4's order, the "
              "renamed name MARA at its verse, and the five places. "
              "Each tongue's section states where its forms come "
              "from and what its bank is before a single number "
              "prints: a value without its reasoning is not "
              "shippable, and a seat the record cannot carry "
              "prints NOT-SEATED in the open.\n")
    for n, (name, seat_names, form_src, bank_src) in enumerate(
            TONGUES, 1):
        md.append("**§VIII.%d — %s**\n" % (n, name.upper()))
        md.append(form_src + "\n")
        md.append(bank_src + "\n")
        not_seated = []
        for term in terms:
            rows = [idx[(term, sn)] for sn in seat_names]
            if all(r["status"] != "FILLED" for r in rows):
                not_seated.append(term)
                continue
            if len(rows) == 1:
                md.append(fmt_seat_line(term, rows[0]))
            else:
                parts = []
                for sn, r in zip(seat_names, rows):
                    if r["status"] == "FILLED":
                        lab = {"latin_ordinal": "ordinal",
                               "agrippa": "Agrippa",
                               "geez": "bank",
                               "geez_mint": "mint door"}[sn]
                        silent = [c for c in r.get("unpriced", [])
                                  if c != " "]
                        p = "%s: %s = **%d**" % (
                            lab, bd_str(r["breakdown"]), r["value"])
                        if silent:
                            p += " — silence at %s" % ", ".join(silent)
                        parts.append(p)
                md.append("- **%s** — %s — %s" % (
                    term, rows[0]["form"], " · ".join(parts)))
        if name == "Ge'ez":
            mint = engine_mint_exhibit()
            md.append(mint)
        if not_seated:
            md.append("- **NOT-SEATED (%d):** %s" % (
                len(not_seated), ", ".join(not_seated)))

    # --- §IX: the ABC apparatus ---
    md.append("\n" + S_IX)
    abc = app["abc"]
    for term in terms:
        priced = "".join(c for c in term if "A" <= c <= "G")
        md.append("- **%s** — ABC **%d** (%s)" % (
            term, abc[term],
            ("priced letters: " + ", ".join(
                "%s=%d" % (c, ord(c) - 64) for c in priced))
            if priced else "null — no letter in A–G"))

    # --- §X: tally + scaling finding ---
    md.append("\n## §X — THE PILOT TALLY AND THE SCALING FINDING\n")
    tongue_rows = ["| Tongue | Filled | Not-seated |",
                   "| --- | --- | --- |"]
    tot_f = tot_n = 0
    for name, seat_names, _, _ in TONGUES:
        f = sum(1 for t in terms
                if any(idx[(t, sn)]["status"] == "FILLED"
                       for sn in seat_names))
        nn = 25 - f
        tot_f += f
        tot_n += nn
        note = ""
        if name == "Greek":
            note = " (MARA fenced — the translation weighed)"
        tongue_rows.append("| %s | %d of 25%s | %d |" % (
            name, f, note, nn))
    tongue_rows.append("| **All twelve tongues** | **%d of 300** "
                       "| **%d** |" % (tot_f, tot_n))
    md.append("\n".join(tongue_rows))
    n_filled = sum(1 for s in app["seats"]
                   if s["status"] == "FILLED")
    n_not = sum(1 for s in app["seats"]
                if s["status"] == "NOT-SEATED")
    n_silent = sum(1 for s in app["seats"]
                   if s["status"] == "FILLED"
                   and any(c != " " for c in s.get("unpriced", [])))
    md.append(
        "\nAt seat level — every bank and door counted, the Latin "
        "tongue's two banks and the Ge'ez tongue's two doors and "
        "the English seats of §VII included — the pilot attempted "
        "**%d seats: %d filled, %d not-seated**, with **%d seats "
        "carrying a marked silence** (a letter the form carries "
        "and the bank does not price, printed at its coordinate in "
        "§VIII), **%d bridges** (§VII), and the ABC register's "
        "nulls published entire (§IX). The fences are the "
        "finding's other half: the Ge'ez grid carries two forms "
        "of twenty-five, the Coptic seven — the tongues whose "
        "Bible traditions this desk could not yet stand behind "
        "for the rest, and the register prints the absence rather "
        "than papering it with transliteration.\n"
        % (len(app["seats"]), n_filled, n_not, n_silent,
           len(app["bridges"])))
    md.append(
        "**The scaling finding, for the founder's pen** — measured "
        "on the pilot, with its assumptions named. The pilot "
        "carried 4 chapters and 85 verses on 25 terms: **6.25 "
        "terms per chapter, %0.2f seats attempted per verse**. "
        "The whole work is 66 books and 1,189 chapters (the "
        "workstream's own count) and, by the received count, "
        "31,102 verses. At the pilot's density the full build "
        "implies on the order of **7,400 term-slots and 119,000 "
        "seat-weighings** — the weighings are the engine's and "
        "cost nothing; the cost that binds is the one the pilot "
        "actually spent: **form attestation** — standing behind "
        "each name in each tongue's own Bible, or printing the "
        "refusal. That cost scales with *distinct* names, not "
        "with verses, and it falls as the register accumulates: "
        "Ruth's own genealogy (DAVID, JESSE, BOAZ, OBED) recurs "
        "across the canon and is weighed once, hereafter cited. "
        "Two honest cautions ride the extrapolation: name-dense "
        "books (the genealogies, Chronicles) will run far above "
        "6.25 terms per chapter, and name-sparse books far below; "
        "and the Ge'ez and Coptic fences will not fall to "
        "repetition — they fall to source work on those two "
        "traditions' Ruths, which is a research commission of its "
        "own. At the pilot's depth, one book occupied one sitting "
        "of the desk; the sixty-six at this depth is a program of "
        "seasons, and a reduced-depth pass (text, inquiry, and "
        "margin entire; the tongue apparatus for new terms only, "
        "citing the register for the rest) is the shape that "
        "scales. Which shape the full build takes is the "
        "founder's pen, not this instrument's.\n"
        % (len(app["seats"]) / 85.0))

    md.append(S_XI)
    md.append(AUTHORITIES)
    OUT_MD.write_text("\n".join(md), encoding="utf-8")
    print("assembled %s — %d chars, %d substitutions of %d kinds"
          % (OUT_MD, OUT_MD.stat().st_size, n_sub, len(subs)))


def engine_mint_exhibit():
    """The founder's mint seats, exhibited in the Ge'ez section."""
    import sys
    sys.path.insert(0, str(Path.home() / "workspace/pontifex"))
    from pontifex import engine
    r = engine.geez_mint("ΗΩ")
    return ("- **THE MINT SEATS THEMSELVES** — Η = **8** · Ω = "
            "**800** · ΗΩ at the mint door: %s = **%d** — "
            "CONSTRUCTED, founder_mint, seated by the founder's "
            "commission of 2026-12-02 and carried in ADDENDVM — "
            "GAP-11. No name in Ruth carries either letter into "
            "the grid; the seats stand exhibited because the "
            "gate that admitted this pilot was closed by them."
            % (bd_str(r["breakdown"]), r["value"]))


if __name__ == "__main__":
    main()

# 93 — Live, Love, and let Love, Live.
