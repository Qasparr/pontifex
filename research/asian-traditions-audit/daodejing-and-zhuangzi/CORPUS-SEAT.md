[LOGO — the Doctrine's mark: ~/workspace/templates/doctrine-logo.png]

**CORPUS SEAT — THE DAODEJING & ZHUANGZI (Daoist Bench V-04)**
*A Scientific Illuminist seating of the machine-readable corpus of record for Source 3 of the Asian Traditions Audit Program — Strand B (Pontifex + ABC)*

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

The assignment's first road was the **Chinese Text Project (ctext.org)**. Both of its roads were tried by this desk on 2026-12-08 and both print **NOT REACHED**, at their coordinates, never substituted silently:

| Road | Result |
|---|---|
| ctext API (`api.ctext.org/gettext?urn=ctp:dao-de-jing` and `urn=ctp:zhuangzi`) | JSON error `ERR_REQUIRES_AUTHENTICATION` — the API requires a registered IP or API key; this desk holds neither |
| ctext plaintext pages (`ctext.org/dao-de-jing/zh`) | A connection-security bot check ("Checking the security of your connection…") is served to this desk's fetch instead of text; the page's own notice states scraping is against its terms — the desk does not bypass it |

The corpus was therefore seated on the assignment's **fallback road**: GitHub-class public seats of public-domain texts — here, the public-domain texts seated on **zh.wikisource.org**, fetched through its public MediaWiki API by `fetch_corpus.py`. The ctext seat of these same two books stands **queued** (§IV) for a day an authenticated road exists.

## II. THE SEAT

**Daodejing — the Wang Bi text.** Source page: zh.wikisource.org **道德經 (王弼本)** (《老子道德經注》 — the base text with Wang Bi's commentary interleaved). Wikitext: **88,656 bytes · SHA-256 `ca8e149577bd5c81cb95d2a145696754eb5cb90ecc428786e6a9b59318a89a3b`**, seated entire at `data/corpus/daodejing_wangbi_wikitext.txt`. **Extraction law, published:** a line is base text iff it does not begin with `:` (the commentary lines are the `:`-indented `{{*|…}}` blocks), is not a heading/template/file line; chapter sections are the `==N章==` headings; a level-1 heading after the chapters (the two colophons 跋 and the 經典釋文 sound-gloss appendix the page appends) **ends** the base text. *A desk correction, printed as the house prints its own:* the extraction's first draft lacked the stop rule and absorbed 1,563 Han characters of colophon into "chapter 81" (a false total of 6,803); the rule was added, the run repeated, and the corrected count stands below — the false draft is marked here, never vanished.

**The counted number, printed prominently for the Heart:** the seated Wang Bi Daodejing carries **5,297 Han characters** — 道經 (chapters 1–37) **2,376** · 德經 (chapters 38–81) **2,921** — across **81 chapters, chapters 1–81 all present in order**. Against Strand A's frozen 五千言 claim: the tradition's "five thousand characters" name stands **297 over** the round number — a round traditional count (DESCRIBED), with the seat's counted 5,297 beside it, neither smoothed. (Counting law: Han characters only — CJK Unified Ideographs + Extension A + compatibility ideographs; punctuation and whitespace carry no count.)

Seated extraction: `data/corpus/daodejing_chapters.json` — SHA-256 `6d7164c5017f3486e87e8c6a9cacab8fd2b2b050f26283948bdf0ed6c2193110`.

**Zhuangzi — the Guo Xiang recension, 33 pian.** Source pages: zh.wikisource.org **莊子/〈pian〉** for each of the 33 pian the index page seats (its own notes print the Guo Xiang recension's shape: 內篇 7 · 外篇 15 · 雜篇 11). The subpages carry base text only; variant templates `{{另|X|Y}}` resolve to X, the main reading. Per-pian wikitext hashes stand in `data/corpus/manifest.json` and in the seated JSON. **65,153 Han characters** — 內篇 **13,770** · 外篇 **28,032** · 雜篇 **23,351**. Seated extraction: `data/corpus/zhuangzi_pian.json` — SHA-256 `95b129494d22879c7088767e72b9878630a084cc1d84a174921ef468a07d7e88`.

| Pian | Han | Pian | Han | Pian | Han |
|---|---|---|---|---|---|
| 內·逍遙遊 | 1,464 | 外·駢拇 | 1,044 | 雜·庚桑楚 | 2,450 |
| 內·齊物論 | 2,997 | 外·馬蹄 | 559 | 雜·徐無鬼 | 3,440 |
| 內·養生主 | 569 | 外·胠篋 | 1,280 | 雜·則陽 | 2,533 |
| 內·人間世 | 2,796 | 外·在宥 | 2,301 | 雜·外物 | 1,519 |
| 內·德充符 | 1,862 | 外·天地 | 3,149 | 雜·寓言 | 933 |
| 內·大宗師 | 2,993 | 外·天道 | 2,302 | 雜·讓王 | 2,707 |
| 內·應帝王 | 1,089 | 外·天運 | 2,530 | 雜·盜跖 | 3,106 |
|  |  | 外·刻意 | 658 | 雜·說劍 | 869 |
|  |  | 外·繕性 | 639 | 雜·漁父 | 1,545 |
|  |  | 外·秋水 | 2,821 | 雜·列禦寇 | 1,592 |
|  |  | 外·至樂 | 1,419 | 雜·天下 | 2,657 |
|  |  | 外·達生 | 2,344 |  |  |
|  |  | 外·山木 | 2,193 |  |  |
|  |  | 外·田子方 | 2,179 |  |  |
|  |  | 外·知北遊 | 2,614 |  |  |

**The instrument seat — Unihan.** The Unihan database was fetched from **unicode.org** (`https://www.unicode.org/Public/UCD/latest/ucd/Unihan.zip`, 8,340,649 bytes, **SHA-256 `4c93ea9c1f636451729a840978f1667a53886af37ba854fdcce109721c63d43e`**) and is seated at `data/unihan/` — an **ATTESTED dictionary seat** for the radical/stroke facts the Pontifex weighing and ARM 1 rest on (kRSUnicode, kTotalStrokes, from `Unihan_IRGSources.txt`). It is an instrument, not corpus; it also stands in the Queued Seats ledger as a met blob (ABC-ANALYSIS.md §V).

## III. THE ROMANIZATION SEAT (for the Latin-filter reading)

The Latin-filter runs over a **pinyin romanization of the seated characters**, generated by a seated tool: **pypinyin 0.55.0** (`lazy_pinyin`, tone marks off, heteronym off — each character takes its dictionary-default reading; e.g. 為 seats as *wei*). **Tier, printed plainly: a MODERN romanization seat** — the house filter form run over a roman stream, as Sources 1–2 ran over their roman seats. It is a modern dictionary-default reading of the characters, not a historical phonology of the texts' own centuries, and no result in this strand claims one. Polyphonic characters seat at the library's default; the alternative readings are not run.

## IV. NOT REACHED — printed at their coordinates, never reached from memory

| Seat | Coordinate |
|---|---|
| ctext.org Daodejing (Wang Bi) & Zhuangzi (Guo Xiang) | §I — API authentication wall; plaintext bot check. NOT REACHED; queued (§V of ABC-ANALYSIS.md) |
| **Mawangdui silk-text Laozi** (帛書甲本 / 乙本) | A Wikisource seat exists (`老子 (帛書本)`) but its 甲本 page is a **transclusion of scanned plate PDFs** (`{{transclude pages|…圖版.pdf}}`), not clean machine-readable text. **NOT REACHED as a text seat** at this desk; never reconstructed from memory; queued |
| **Guodian Chu-slip Laozi** (郭店楚簡本) | Met as a named seat on the Wikisource 道德經 index; no clean machine-readable text road was seated from it in this strand. **NOT REACHED**; queued |
| An independent published Chinese prose letter/character frequency table | NOT REACHED at this desk; the battery's Frequency Court seat is the leave-one-out companion corpus, printed in ABC-ANALYSIS.md §I rather than a table invented |

## COLOPHON

Seated by Strand B (Bench V-04) under the Team V assignment, 2026-12-08. The corpus is the tradition's; the seat is this desk's, hashed and printed. Dispositions marked, never vanished.

Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR, All Rights Reserved, Without Prejudice).

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without Prejudice. Right of claim hereby reserved and coined under the authority of the Living Man.

93 — Live, Love, and let Love, Live.
