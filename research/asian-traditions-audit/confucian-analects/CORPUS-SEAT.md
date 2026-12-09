[LOGO — the Doctrine's mark: ~/workspace/templates/doctrine-logo.png]

**CORPUS SEAT — THE CONFUCIAN ANALECTS (Confucian Bench V-05)**
*A Scientific Illuminist seating of the machine-readable corpus of record for Source 4 of the Asian Traditions Audit Program — Strand B (Pontifex + ABC)*

Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
2026-12-08 e.v. — Dies Martis, Sol in Sagittario, Anno V:xii e.n. (the program's date face for 2026-12-08, carried from the Team V assignment of record; no new face is struck in this shell)

Classification: Enterprise • Educational • Research & Development
Method of Science, Aim of Religion

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All
Rights Reserved, Without Prejudice. Right of claim hereby reserved
and coined under the authority of the Living Man.

All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.

---

## I. THE FIRST ROAD — CTEXT — PRINTED NOT REACHED AT ITS COORDINATES

The assignment's first road was the **Chinese Text Project (ctext.org)**, the road Source 3 tried first. It was tried by this desk on 2026-12-08 and prints **NOT REACHED**, at its coordinates, never substituted silently:

| Road | Result |
|---|---|
| ctext API (`api.ctext.org/gettext?urn=ctp:analects`) | JSON error `ERR_REQUIRES_AUTHENTICATION` — the API requires a registered IP or API key; this desk holds neither (the identical wall Source 3 met for its two urns) |
| ctext plaintext pages | The same connection-security bot check Source 3 printed is the standing coordinate for this desk's fetch — **the desk does not bypass any bot check** |

The corpus was therefore seated on the road that worked for Source 3: the public-domain texts seated on **zh.wikisource.org**, fetched through its public MediaWiki API by `fetch_corpus.py`. The ctext seat of this same book stands **queued** (ABC-ANALYSIS.md §V) for a day an authenticated road exists.

## II. THE SEAT

**The Analects — the received text (今本）, 20 pian.** Source pages: zh.wikisource.org **論語/〈pian〉** for each of the 20 pian the index page **論語** seats （學而第一 through 堯曰第二十， in the index's own order). The index page itself is seated entire at `data/corpus/analects_index_wikitext.txt`: **1,787 bytes · SHA-256 `860af499ac02a4ea90910aab046449cff36d702d983d0b5f5fc03c3af0642cb0`** — its own notes print the edition line this seat carries: the received text as Wikisource seats it, and the round claim weighed in the Pontifex census: 今本《論語》共計20篇，1.2万字 ("the present text: 20 pian in all, 12,000 characters").

**Extraction law, published:** a pian page's sections are its numbered section blocks, each opened by a `<div id="〈pian-numeral〉之〈n〉">` line (a trailing `<div id="section_SpokenWikisource_ext">` audio block on some pages is furniture, not a section, and is excluded by the numeral pattern). Within a section: `<ref>…</ref>` notes are dropped entire; variant templates `{{另|X|Y}}` and `{{另2|X|Y}}` resolve to X, the main reading (Source 3's law); all other templates are dropped; wikilinks resolve to their display text; the header template, the 註疏 link line, `<onlyinclude>` tags and HTML tags carry no text. *A desk correction, printed as the house prints its own:* the extraction's first draft let each section's div-tag tail and its printed label （一之一 and its kin) leak into the section text, inflating the count by the labels' Han characters — a false total of **18,005**; the cut through the first `</div>` was added, the run repeated, and the corrected count stands below — the false draft is marked here, never vanished (the same discipline as Source 3's colophon correction).

**The counted number, printed prominently for the Heart:** the seated received Analects carries **15,948 Han characters** across **20 pian, all present in the index's order**, in **501 numbered sections** as this corpus's own breaks fall. Against the seated index page's own round claim of 1.2万字 (12,000): the counted seat stands **3,948 over** the round number — a round traditional count (DESCRIBED), with the seat's counted 15,948 beside it, neither smoothed. Against the tradition's section count of 492章： the corpus's own breaks count 501, distance **9 over** — the breaks are this seat's own （憲問第十四 breaks 47, 鄉黨第十 18, 季氏第十六 14, where other editions break differently), and neither number is repaired toward the other. (Counting law, Source 3's unchanged: Han characters only — CJK Unified Ideographs + Extension A + compatibility ideographs; punctuation and whitespace carry no count.) Strand A landed beside this strand while it ran: its frozen list (CLAIMS-FROZEN.md) prints that "Strand B's corpus count of the received Analects will print beside this audit's census weighings (C-08, C-09) — neither strand borrows the other's number." This count — **15,948 Han · 501 sections · 20 pian** — is that number, printed here for the Heart to set beside C-08/C-09; neither strand borrows the other's number.

Seated extraction: `data/corpus/analects_pian.json` — SHA-256 `a375303005f0ae21bc04fe6b45ed9dc2e530ff534cda3649800fe3b2141c062e`. Per-pian wikitext hashes stand in the seated JSON and in `data/corpus/manifest.json`.

| Pian | Sections | Han | Pian | Sections | Han |
|---|---|---|---|---|---|
| 學而第一 | 16 | 497 | 先進第十一 | 25 | 1,056 |
| 爲政第二 | 24 | 567 | 顏淵第十二 | 24 | 992 |
| 八佾第三 | 26 | 689 | 子路第十三 | 30 | 1,038 |
| 里仁第四 | 26 | 507 | 憲問第十四 | 47 | 1,343 |
| 公冶長第五 | 28 | 868 | 衞靈公第十五 | 41 | 905 |
| 雍也第六 | 28 | 816 | 季氏第十六 | 14 | 874 |
| 述而第七 | 37 | 877 | 陽貨第十七 | 26 | 1,020 |
| 泰伯第八 | 21 | 617 | 微子第十八 | 11 | 618 |
| 子罕第九 | 31 | 806 | 子張第十九 | 25 | 842 |
| 鄉黨第十 | 18 | 645 | 堯曰第二十 | 3 | 371 |
| **Total** | **501** | **15,948** |  |  |  |

**The instrument seat — Unihan, REUSED from Source 3, the copy printed.** The Unihan database was fetched by **Source 3** from **unicode.org** (`Unihan.zip`, 8,340,649 bytes, **SHA-256 `4c93ea9c1f636451729a840978f1667a53886af37ba854fdcce109721c63d43e`**) and is seated at `daodejing-and-zhuangzi/data/unihan/`. This strand did **not** refetch it. The one file this strand's scripts read, `Unihan_IRGSources.txt`, was **copied** from that seat to `data/unihan/` in this folder — the copy printed: **SHA-256 `e2c484cd22b54f7e0ce896ebb02f33e092b92325accf0fd55e0e14e3863869eb` at both seats, byte-identical, verified by sha256sum at the copy (2026-12-08)**. It is an **ATTESTED dictionary seat** for the radical/stroke facts the Pontifex weighing and ARM 1 rest on (kRSUnicode, kTotalStrokes). It is an instrument, not corpus; it also stands in the Queued Seats ledger as a met blob (ABC-ANALYSIS.md §V).

## III. THE ROMANIZATION SEAT (for the Latin-filter reading)

The Latin-filter runs over a **pinyin romanization of the seated characters**, generated by a seated tool: **pypinyin 0.55.0** (`lazy_pinyin`, tone marks off, heteronym off — each character takes its dictionary-default reading), the identical seat Source 3 printed. **Tier, printed plainly: a MODERN romanization seat** — the house filter form run over a roman stream, as Sources 1–3 ran over their roman seats. It is a modern dictionary-default reading of the characters, not a historical phonology of the text's own centuries, and no result in this strand claims one. Polyphonic characters seat at the library's default; the alternative readings are not run. (Environment note, printed: pypinyin was not present in this desk's shell view and was installed at the printed version, 0.55.0, before the run — the version is the seat, and it matches Source 3's.)

## IV. NOT REACHED — printed at their coordinates, never reached from memory

| Seat | Coordinate |
|---|---|
| ctext.org Analects | §I — API authentication wall; plaintext bot check. NOT REACHED; queued (§V of ABC-ANALYSIS.md) |
| **Dingzhou bamboo Analects** （定州漢墓竹簡《論語》, the Han-tomb bamboo-slip Analects excavated at Dingzhou) | No clean machine-readable road was seated at this desk in this strand — no text of it was fetched, and none is reconstructed from memory or from secondary quotation. **NOT REACHED** at this coordinate; queued (§V of ABC-ANALYSIS.md) |
| An independent published Chinese prose letter/character frequency table | NOT REACHED at this desk; the battery's Frequency Court seat is the leave-one-out companion corpus, printed in ABC-ANALYSIS.md §I rather than a table invented (Source 3's seat, mirrored) |

## COLOPHON

Seated by Strand B (Bench V-05) under the Team V assignment, 2026-12-08. The corpus is the tradition's; the seat is this desk's, hashed and printed. Dispositions marked, never vanished.

Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR, All Rights Reserved, Without Prejudice).

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without Prejudice. Right of claim hereby reserved and coined under the authority of the Living Man.

93 — Live, Love, and let Love, Live.
