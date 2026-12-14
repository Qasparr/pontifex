# CORPUS SEAT — HESIOD'S THEOGONY AND THE ORPHIC HYMNS

**EUROPE TRADITIONS AUDIT PROGRAM, SOURCE 2 (Greek theogony and hymn)**
*A Scientific Illuminist seating of the machine-readable Greek corpora of record — the witnesses printed honestly, the failed road printed at its coordinate, no translation silently substituted*

[LOGO — the Doctrine's mark: ~/workspace/templates/doctrine-logo.png]

Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Sol in 22° 38' Sagittarius (262° 38' ecliptical), Luna in 23° 14' Aquarius (323° 14' ecliptical), dies Lunae, Moon 10 / Day 18 of 28, Anno V:xii e.n. (2026 e.v.)

Classification: Enterprise • Educational • Research & Development
Method of Science, Aim of Religion

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All
Rights Reserved, Without Prejudice. Right of claim hereby reserved
and coined under the authority of the Living Man.

All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.

---

## I. THE SEATS — TWO ROADS, BOTH PRINTED

**Road A — Hesiod: PerseusDL canonical-greekLit TEI** (GitHub raw,
fetched 2026-12-14; `fetch_corpus.py` is the reproducible road of
record), seated entire at `data/corpus/`:

| Work | File | Edition of record (TEI header) | Bytes | SHA-256 |
|---|---|---|---|---|
| Theogony (Θεογονία) | `tlg0020.tlg001.perseus-grc2.xml` | Evelyn-White, *Hesiod, the Homeric Hymns and Homerica*, Loeb, London/New York 1914 | 189,226 | `846289213bae92120391e15e67d19f539d2809c4dab14ce8a9f614a376a7b1dd` |
| Works and Days (Ἔργα καὶ Ἡμέραι) — witness seat | `tlg0020.tlg002.perseus-grc2.xml` | Evelyn-White 1914, as above | 138,738 | `1f46dbb85cff3090a8044ee2c02bea0e13e9ca9c2d3aafa9c0b9ef2028f18d18` |

The chartered corpus is the Theogony; Works and Days seats as
witness because the frozen claims need it (the sphragis at
633ff, the Pandora telling, the five races) — reasoning printed
here so the witness never silently becomes a second chartered
corpus. The Shield of Heracles (tlg0020.tlg003) was fetched in
error-checking and **not seated** — named here, queued as a blob,
never absorbed.

**Road B — the Orphic Hymns: the Perseus road fails, printed.**
PerseusDL canonical-greekLit carries **no Orphica seat**:
`data/tlg0579` returns HTTP 404 (checked 2026-12-14), and
First1KGreek seats only `tlg0579.tlg010` *Fragmenta* (Diels,
*Die Fragmente der Vorsokratiker* II, 1922), not the Hymns.
Failure coordinate printed, per charter; no translation
substituted. The Hymns therefore seat from the next honest
road: **Eugen Abel's *Orphica* (Leipzig, 1885, public domain)**
as transcribed in Greek Wikisource's proofread pages, fetched
seat by seat through the MediaWiki parse API (88 entries in the
index's order: proem to Musaeus + 87 hymns) and seated entire
at `data/corpus/orphic-hymns-abel1885.txt` (100,431 bytes,
SHA-256 `f4d544248efa8da0ea8b25298f44ce80cfbdef6b8b48b89fcb4b01f97bc36199`;
manifest `orphic-hymns-manifest.json`, 14,849 bytes, SHA-256
`c5fe11d5524d9ceb4a1fa851b8e8dc7857afdda272f5d16c49c82e1042071871`).
One rubric coordinate repaired in the open: hymn 48 (Sabazios)
heads without the usual chapter span, and its fumigation rubric
(θυμίαμα ἀρώματα) was patched into the seated file and manifest
after the fetch script's fallback was fixed to read that header
form — re-running `fetch_corpus.py` reproduces the seat entire.
Abel 1885 is a 19th-century critical text, superseded in detail
by Quandt (1941/1955) and Morand (2001); those modern editions
are apparatus here, never reproduced. The seat's age is printed
so every count is scoped to Abel, not to "the Hymns" in the
abstract.

Licence seats, printed: Hesiod TEI headers carry CC BY-SA with
Perseus attribution; Evelyn-White 1914 and Abel 1885 are public
domain; the Wikisource transcription is CC BY-SA. Hesiod and
the Hymns are public domain by age; modern editorial layers are
apparatus — exhibited, never reproduced wholesale beyond the
corpus seat itself, credited here (the Asian/Source 1 pattern).

## II. THE CENSUS AS SEATED (Vestigator C1–C4)

| Seat | Theogony | Works and Days (witness) | Orphic proem | Orphic Hymns 1–87 | Orphic entire |
|---|---|---|---|---|---|
| Units | 1 poem | 1 poem | 1 proem | 87 hymns | 88 seats |
| Lines seated | 1,042 elements | 831 elements | 43 | 1,023 | 1,066 |
| Common-form total | 1,022 | 828 | — | — | — |
| **Parting coordinate** | **+20** | **+3** | — | — | — |
| Words (whitespace tokens) | 7,039 | 5,856 | 301 | 6,141 | 6,442 |
| Letters (folded, §III) | 36,945 | 29,558 | 1,581 | 38,544 | 40,125 |
| Folded word types | 3,108 | 2,808 | 207 | 3,261 | 3,361 |
| Distinct repeated folded lines | 15 | 2 | 0 | 1 | 1 |

The partings print, not smoothed. Reasoning: the Theogony's
seated TEI carries the conventional numbering 1–1022 entire
(no gaps) **plus** twenty lettered lines 929a–929t — the
bracketed Metis/Athena passage Evelyn-White prints as an
interpolation seat (19 `<add>` lines and 929s `<del>`). The
Works carries 1–828 with 310 absent from the numbering, plus
lettered 169a–169d (all `<del>`), net +3 against 828. Twelve
Theogony lines and the Works' lettered lines stand `<del>` in
the TEI — editorially deleted/athetized, present as elements.
Counting law of this audit, as Source 1: **every `<l>` element
present counts**, add/del seats named, so the census answers
"what the seated edition prints," and claims HO-04/HO-05 weigh
the common totals against it at exactly this coordinate.
First/last lines seated: Theogony 1 Μουσάων Ἑλικωνιάδων
ἀρχώμεθʼ ἀείδειν / 1022 Μοῦσαι Ὀλυμπιάδες, κοῦραι Διὸς
αἰγιόχοιο. Works 1 μοῦσαι Πιερίηθεν ἀοιδῇσιν κλείουσαι /
828 ὄρνιθας κρίνων καὶ ὑπερβασίας ἀλεείνων. Orphic proem 1
Μάνθανε δή, Μουσαῖε, θυηπολίην περισέμνην; hymn 87 (Thanatos)
closes ὡς ἂν ἔῃ γέρας ἐσθλὸν ἐν ἀνθρώποισι τὸ γῆρας.
Hymn lengths (87): 5 lines (Sabazios, with a printed lacuna of
dots mid-line, seated as Abel prints it) to 29 (Physis).
Fumigation rubrics: **78 of the 87 hymns** carry a θυμίαμα
rubric in the Abel seat (ἀρώματα 22, λίβανον 17, στύρακα 12,
μάνναν 10, σμύρναν 5, λιβανομάνναν 4, and seven rarer seats);
the proem and 9 hymns carry none — the ritual seat counted,
not asserted.

## III. NORMALIZATION AND EXTRACTION (published, never silent)

Hesiod: TEI `<l>` elements entire, line text entire (add/del
contents included as printed). Orphic: verse lines only —
titles and fumigation rubrics ride as `@`-metadata in the
seated file and never enter the verse stream; verse numerals
and page furniture stripped at fetch. Words are whitespace
tokens. Folding for counting, Pontifex, and both ABC arms, as
Source 1: case folded; accents, breathings, iota subscript,
diaeresis stripped (NFD, combining marks dropped); final sigma
ς folded to σ; elision marks and punctuation dropped; only the
24 letters α–ω sound. **The digamma ϝ occurs 0 times in all
three seated files** (Vestigator C5) — the empty chair carries
from Homer into both these corpora. ABC units (reasoning in
ABC-ANALYSIS §I): ~100-line blocks — Theogony 11 blocks,
Orphic entire 11 blocks respecting hymn boundaries — segments
are line-quarters within each block.

## IV. WHAT IS NOT SEATED HERE

Quandt's and Morand's Orphic texts, the Derveni papyrus, the
gold tablets, the Rhapsodic Theogony fragments, Hesiod's
Catalogue of Women fragments, the Shield, and the scholia are
**not** in this corpus seat — named in claims and weighed from
the scholarly record, queued as corpora in the register's
forward blob ledger, never silently absorbed. A translation was
at no point substituted for the Greek: every count, weighing,
and stream in this source runs on the Greek letters above.

## COLOPHON

Seated under the Europe charter of 2026-12-14 (founder's tap
09:55 EST, "Open the doors — start the Europe leg"), Source 2.
The texts are the traditions'; the seats are this desk's, hashed
and printed — the Perseus 404 and the +20/+3 counting partings
standing in the open where they belong.

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR,
All Rights Reserved, Without Prejudice. Right of claim hereby
reserved and coined under the authority of the Living Man.

93 — Live, Love, and let Love, Live.
