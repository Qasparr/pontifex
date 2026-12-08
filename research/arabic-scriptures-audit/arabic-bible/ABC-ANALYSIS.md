[LOGO — the Doctrine's mark: ~/workspace/templates/doctrine-logo.png]

**ABC-ANALYSIS — SOURCE 2: THE ARABIC BIBLE (HOLY)**
*Subtitle:* A Scientific Illuminist treatment of the Van Dyck Arabic Bible entire through the Arabic-letter ABC filter — the 1611 Whole-Book ABC Audit's charter, mapping, and three tests carried to the Arabic text, with the run data published entire so that every number in this instrument can be reconstructed by any reader

Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Sol in 16° 46' Sagittarius (256° 46' ecliptical), Luna in 14° 49' Sagittarius (254° 49' ecliptical), dies Martis, Moon 10 / Day 12 of 28, Anno V:xii e.n. (2026-12-08 e.v.)

Classification: Enterprise • Educational • Research & Development
Method of Science, Aim of Religion

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights
Reserved, Without Prejudice. Right of claim hereby reserved and coined under
the authority of the Living Man.

All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.

---

## SCOPE — PRINTED ON THE FACE, PER THE SCOPE LAW

**Corpus processed: the Van Dyck Arabic Bible ENTIRE — all 66 books, 31,104 verses, 718,212 notes** — the eBible.org USFM edition (`https://ebible.org/Scriptures/arb-vd_usfm.zip`, SHA-256 `0087206217730faf6f835e022eaf4186ae2234a4c071dfe50af238a4c14f7c6d`; translation by the Syrian Mission, public domain), seated at `data/usfm/` beside this instrument. Nothing outside this corpus was processed, and the verdict below is bounded to it: **the Van Dyck Arabic Bible as published in that edition**. NOT REACHED items stand at §IX — no other Arabic edition (the Jesuit Bible, the Sharif Bible, the Book of Life) was reached or tested, and no claim in this instrument extends to them.

## I. THE PRECEDENT, PRINTED ENTIRE AS METHOD

This analysis follows, and does not improvise upon, the house's precedent: **the 1611 Whole-Book ABC Audit** (`pontifex/research/whole-book-abc-audit/THE-WHOLE-BOOK-ABC-AUDIT.md`). Its charter, carried here in its own words: **"TRVVTH BUILT vs UNBUILT — RAW == RECONSTRUCTED — Synergy Not Argument. ADMITTED does not mean ATTESTED."** Its method: keep only the letters A–G of the text and map them as ABC notes; **no key is in the text, no rhythm is in the text, no barlines are in the text — the filter is the experiment**; the result is filtered data, not a hidden tune, **UNLESS** it passes three tests in the same book: **(1) a key that holds, (2) a repeated 8+ phrase that is musical and not just a repeated prose word, (3) a distribution that is not the language's own letter frequency** — genealogy and refrain repeats being prose repeats, not composed phrases. Its verdict on the 1611 Bible: **UNBUILT as a hidden ABC tune**, floor-independent, with the **Song of Solomon the nearest miss** (a key that holds at 71.0% concentration, the canon's cleanest collision — EADEEEEEEFE, eleven notes, three times, from unrelated texts — printed as a collision, and a distribution that is English at TVD 0.0692, so the conjunction refused there as everywhere). Its calibration history is this run's inheritance: run 1's tests failed against the sheets' own samples (a key test that passed everything, a chi-square that rejected English on register alone, a phrase test that counted prose), and the amended instruments — test 3′ on effect size (TVD floor 0.10), test 1′ on stability plus modal-and-fifth excess concentration, test 2 on four sieves with every survivor read and accounted — are the instruments used here, unchanged in form, re-referenced to Arabic.

## II. THE MAPPING — THE ARABIC LETTER SEATS

The precedent kept the Latin alphabet's first seven letters. The Arabic analogue seats **the first seven letters of the tongue's own canonical ordering — the abjad order**, the order of the house's Arabic bank itself:

| Note | A | B | C | D | E | F | G |
|---|---|---|---|---|---|---|---|
| Letter | ا | ب | ج | د | ه | و | ز |
| Abjad seat | 1 | 2 | 3 | 4 | 5 | 6 | 7 |

Reasoning: the filter's question is what the projection of the text onto its alphabet's first seven seats looks like; for Arabic the alphabet's own weighed order is the abjad order (the hijā'ī order is a dictionary order, and the house's Arabic work — bank, weighing, the Pontifex instrument beside this one — already rides the abjad). Tier: **DERIVED** — the precedent's rule carried across tongues by the tongue's own ordering; ADMITTED does not mean ATTESTED, and the mapping is printed here, before the results, because the run may not fit it after. Variant graphs fold before mapping, by published rule (`vd_corpus.fold_variants`): hamza-seated alifs (أ إ آ) and the wasla alif (ٱ) and alif maqṣūra (ى) to ا; ؤ to و; ئ to ي (no seat — it vanishes, as every letter past the seventh does); ة to ه, its written base. The printing is fully vocalized; diacritics are stripped, because the filter reads consonantal letters as the precedent read letters and not accents. Every other letter vanishes. No key, rhythm, or barline is imposed anywhere.

## III. THE GATE

No Arabic front sheets exist, so the precedent's sheet-sample gate cannot run; in its place a **dual-parse gate**, stated before the run: two independent parses of the seated USFM — the line parser of `vd_corpus.py` and a separately written whole-file regex parse — must produce byte-identical note streams, and the corpus must resolve to 66 books. **Result: EXACT on all three gate books** — Genesis 35,206 notes, Psalms 34,357, John 18,258, identical under both parses — and 66 books resolved. The corpus is admitted. One calibration coordinate is printed, per the precedent's practice of printing its amendments in the open: **the battery's first run timed out at 1,500 seconds** because the sieve rebuilt the book's word-span table for every candidate occurrence; the amendment — spans built once per book, occurrences located by bisection — changed no threshold, no sieve, and no verdict rule, and the amended run completed in 60 seconds. The timeout is recorded here, not vanished.

## IV. THE THREE TESTS, AS RUN

- **Test 3′ (distribution).** Reference: general Arabic letter frequency — the published table (Wikipedia, "Arabic letter frequency": the Intellaren counts over Ibn Kathir's *Al-Bidāya*, *Al-Raḥīq Al-Makhtūm* and *Tuhfat Al-Arūsayn*, 5,122,132 letters), folded by this filter's own fold rule: A-seat 17.83 (ا 12.50 + أ 2.89 + إ 1.00 + آ 0.15 + ى 1.29) · B 4.67 · C 1.23 · D 2.67 · E 6.50 (ه 5.08 + ة 1.42) · F 5.89 (و 5.80 + ؤ 0.09) · G 0.52 — sum 59.31, renormalized over the seven seats. A book reads NOT ARABIC only if its total-variation distance from this reference reaches **0.10**; chi-square is computed and published in the data as witness, never as verdict.
- **Test 1′ (a key that holds).** The book's modal note is modal in at least two-thirds of its chapters, **and** at least half of the book's positive excess over the reference is carried by the modal note and its fifth in the seven-note cycle (A→E, B→F, C→G, D→A, E→B, F→C, G→D), with TVD at least 0.05.
- **Test 2′ (a repeated phrase that is musical).** Candidates: repeated note-strings of length 10+, or length 8–9 recurring at least five times, maximal (a shorter string contained in a longer at the same count is the longer phrase's shadow). Four sieves, the precedent's: (i) identical source-word core over ≥80% of occurrences → prose; (ii) one word-frame common to all occurrences covering ≥80% of the candidate's notes → formula at shifting offsets; (iii) shuffle controls — the candidate's count must beat the maximum same-length repeat count in **each** of ten letter-shuffles and ten word-shuffles of its own book (seed 777); (iv) shared vocabulary — words appearing in at least two occurrences must cover at least half the candidate's notes in every sampled occurrence. Survivors are printed with their sources and **accounted by reading** (§VII); none is anointed by survival.
- **The conjunction** is the precedent's: a hidden tune stands only where all three tests pass in the same book.

## V. TEST 3 — THE DISTRIBUTION

The whole corpus through the filter: **718,212 notes** — A 46.9 · B 11.1 · C 3.7 · D 6.1 · E 13.3 · F 17.9 · G 1.0; A+F 64.8; total-variation distance from general Arabic **0.0492**. The modal note of the corpus is **A — alif, Arabic's own most frequent letter**, exactly as the precedent's modal note was E, English's own. Per book, TVD runs from 0.0147 (Leviticus) to 0.1240 (Obadiah), median ≈ 0.057.

**ARABIC FREQUENCY in 62 of 66 books. Four books clear the 0.10 floor and read NOT ARABIC**, and their drivers are named, not hidden: **1 Chronicles (0.1051)** and **Nehemiah (0.1028)** — genealogy- and list-dense books, where name strings load the rarer seats against the prose reference; **Obadiah (0.1240)** and **Philemon (0.1115)** — the corpus's two shortest books (488 and 409 notes), where a single chapter's vocabulary swings the distance. These are register and sample-size coordinates, printed at full size: the precedent found no English book clearing its floor; the Arabic run finds four, and the difference is itself data — three of the four are the corpus's most list-bound or shortest books. What the deviations do not require, in any book, is a composer: everything in every book's distribution is what Arabic, filtered to its first seven abjad letters, looks like — the article ال and the conjunction و loading A and F exactly as *the* and *-eth* loaded the precedent's E and A.

## VI. TEST 1 — A KEY THAT HOLDS

The modal note is **A in the overwhelming run of books** (alif is the text's centre because it is the language's centre — the article, the conjunction's neighbour, the carrier of the divine name itself), and modal-chapter stability is correspondingly broad. Under test 1′ the canon parts: **KEY HOLDS in 16 books; NO KEY in 50.** The sixteen are John and the epistles — John (conc. 72.5%), Romans (97.5%), 1 Corinthians (69.4%), 2 Corinthians (84.1%), Galatians (100%), Philippians (69.0%), Colossians (83.8%), 1–2 Thessalonians (77.0% · 58.5%), 1–2 Timothy (74.4% · 81.7%), Philemon (75.6%), James (73.9%), 1 John (100%), 2 John (93.3%), 3 John (74.8%). The decomposition disciplines the reading, as the precedent's did: the positive excess in all sixteen is **A-led, with F second** — the epistolary books' Arabic is *more alif-and-wāw-heavy than Arabic*, its connectives (و، في، أن، لا) doing the loading. Genesis, the control coordinate, reads NO KEY at 33.3% concentration. A key that holds on the language's own definite article is the precedent's E-key in Arabic dress: stability is real, and it is the language's, not a composer's.

## VII. TEST 2 — THE REPEATED PHRASES, AND WHAT THEY ARE

The filter's raw yield, Bible-wide: **33,757 testable candidates** across the 66 books. The sieves speak in order — identical core and formula frame class the prose formulas; the shuffle controls refuse the chance level of the projection itself (the great majority of candidates in every book); the shared-vocabulary sieve refuses the word-carried residue. There remain **114 residual candidates in 18 books**, and every one was read with its sources and accounted. The classes tally:

| Accounting class | Candidates |
|---|---|
| FORMULA | 66 |
| NAME | 37 |
| VERBATIM | 11 |
| COLLISION | **0** |

The headline cases, at their coordinates. **Exodus's twelve are the tabernacle materials list** — اسمانجوني وارجوان وقرمز (blue, purple and scarlet, with the fine linen) recurring through chapters 25–39 as the text specifies the same work twice. **Ezekiel's twenty-one are the prophetic superscriptions** — وكان الي كلام الرب قائلا يا ابن ادم ("and the word of the LORD came unto me, saying, Son of man", ×34 at length 10) and هكذا قال السيد الرب ("thus saith the Lord GOD") — the book's own prose machinery, photographed at every offset. **1 Chronicles' eighteen are its lot and division lists** (بنوه واخوته اثنا عشر — "his sons and his brethren were twelve", chapters 25–27). **1–2 Kings' thirteen and 2 Chronicles' one are the regnal closing formula** ("are they not written in the book of the chronicles of the kings…"). **Jeremiah's five long survivors are one oracle twice spoken** — the Sodom oracle of 49:18 repeated at 50:40, VERBATIM, a passage the text itself repeats. **Psalms' two are Psalm 57 // Psalm 108** — the awakening-the-lute passage both psalms carry, VERBATIM. **Matthew's two are the parable of the talents' parallel commendations** (25:20–23), VERBATIM. **The Song of Solomon's two** are its own parallel simile (4:2 // 6:6) and its adjuration refrain — prose by the precedent's refrain rule. **Zephaniah's two are windows inside a single verse** (2:14, the fauna list of Nineveh's ruin) — repeats within one passage, not across the book.

**The collision register is empty.** The 1611 audit's most instructive object was one clean collision — unrelated texts projecting to one string in the dense core. The Arabic run produces **none**: no survivor's occurrences come from unrelated texts. The difference is printed as a coordinate, not a moral: the Arabic projection's dense core (A+F at 64.8%) is carried by two letters where the English core was carried by two also — but every Arabic survivor's sources, read one by one, shared their words. Collisions may exist below the testable population's thresholds; within the stated population, none stands.

**Test 2's verdict of record: no book certifies a musical phrase.** 48 books read PROSE REPEATS ONLY on the sieves alone; 18 books read PROSE only after the accounting of their 114 residual candidates; every candidate in every book is accounted — NAME, FORMULA, or VERBATIM — and none is left unclassed.

## VIII. THE CONJUNCTIVE VERDICT — BUILT OR UNBUILT

The conjunction fails, and it fails at two independent joints, either of which suffices:

1. **Tests 1′ and 2′ never meet.** The sixteen KEY HOLDS books (John and the epistles) produce **zero** accounted survivors between them — every candidate in them died at the sieves, most at the shuffle controls. The eighteen survivor books produce no key. The intersection is empty before test 3 is even consulted.
2. **Test 3′ meets neither.** The four NOT ARABIC books are 1 Chronicles (survivors, but NO KEY at 0.0% concentration), Nehemiah (no survivors, no key), Obadiah (no testable candidates at all; 2 John likewise), and Philemon — the nearest miss, below.

The verdict is therefore **floor-independent in the strong form**: no choice of the distribution floor produces a joint pass, because the joint failure sits in tests 1 and 2, which no floor touches.

**The verdict: UNBUILT as a hidden ABC tune** — in the Torah, in the Prophets and Writings, in the Gospels and Epistles, and entire, over the corpus named on the face of this instrument. **The nearest miss is named for the record: Philemon** — one chapter, 409 notes — where test 3′ clears its floor (TVD 0.1115, a small-book coordinate) and test 1′ holds (concentration 75.6%), and test 2 refuses outright: the book carries exactly one testable candidate, and it does not beat its own shuffles. Two tests of three, and the third not close. The mirror miss stands beside it: **1 Chronicles**, the only book besides Philemon's companions to clear test 3 with survivors standing (18, all lists), whose key concentration is 0.0% — the canon's most list-bound book is its most tune-distant by the key test, which is the audit's whole finding in one coordinate. What the filter finds in the Van Dyck Bible is the Van Dyck Bible: its formulas, its lists, its refrains, its twice-spoken oracles — the prose's own music, accounted phrase by phrase, and no other.

## IX. NOT REACHED — PRINTED, NEVER FILLED

- **Other Arabic editions: NOT REACHED.** The Jesuit (Beirut) Bible, the Sharif Bible, and the Book of Life (Arabic NLT) were not fetched and not tested. The verdict binds the Van Dyck corpus only; a claim about "the Arabic Bible" in any wider sense would require those runs, and none is made here.
- **The Arabic Psalter's own musical register: NOT REACHED as a register audit.** The precedent's §IX audited the KJV Psalms claim (Selah, superscriptions, the Psalm 150 ensemble) as a claim in its own register. The Van Dyck Psalms carry their own chapter labels (`\cl` — المزمور الأول and its fellows, printed in the text as psalm titles), which this run's verse-only parse excludes by stated rule; a register audit of the Arabic Psalms' own music — its titles, its سِلَاه (Selah) count, its named instruments — was not commissioned in this strand and is not smuggled in here. It stands as named future work, not as a gap papered over.
- **The deuterocanonical books: NOT REACHED — by canon, not by failure.** The Van Dyck Protestant canon is 66 books; the eBible edition carries no deuterocanon files, and none was sought. Catholic Arabic editions carry them; that is a different corpus and a different run.
- **Diacritic-level analysis: NOT REACHED by design.** The filter reads consonantal letters; the Van Dyck pointing (its full vocalization) is a second text layer this instrument does not test, and no verdict here touches it.

## X. THE SIXTY-SIX BOOKS — PER-BOOK TABLE

Test 3′ verdicts: ARABIC FREQUENCY everywhere except 1CH, NEH, OBA, PHM (NOT ARABIC — §V). Test 1 prints its verdict with the modal+fifth concentration of §VI. Test 2 prints PROSE, PROSE with the accounted-survivor count, or NONE (no testable candidate). Every number is read from the published run data (`data/per_book_abc.json`); the per-book note streams stand at `data/streams/`, one file per book, so RAW == RECONSTRUCTED is satisfiable by any reader.

| Book | Ch. | Notes | A % | F % | A+F % | TVD | Test 1 — key (conc. %) | Test 2 — phrases |
|---|---|---|---|---|---|---|---|---|
| GEN | 50 | 35206 | 47.0 | 17.9 | 64.9 | 0.0508 | NO KEY · 33.3 | PROSE |
| EXO | 40 | 28529 | 45.2 | 18.9 | 64.1 | 0.0459 | NO KEY · 0.0 | PROSE (12 surv, accounted) |
| LEV | 27 | 19966 | 45.2 | 15.8 | 61.0 | 0.0147 | NO KEY · 0.9 | PROSE (4 surv, accounted) |
| NUM | 36 | 29033 | 43.9 | 19.3 | 63.2 | 0.0466 | NO KEY · 0.0 | PROSE (14 surv, accounted) |
| DEU | 34 | 23708 | 47.5 | 17.2 | 64.7 | 0.0508 | NO KEY · 42.0 | PROSE (8 surv, accounted) |
| JOS | 24 | 17941 | 43.7 | 20.2 | 63.9 | 0.0673 | NO KEY · 0.0 | PROSE |
| JDG | 21 | 17395 | 46.3 | 17.6 | 63.9 | 0.0481 | NO KEY · 20.3 | PROSE (1 surv, accounted) |
| RUT | 4 | 2187 | 47.8 | 15.8 | 63.6 | 0.0462 | NO KEY · 52.5 | PROSE |
| 1SA | 31 | 23594 | 47.5 | 18.3 | 65.8 | 0.0752 | NO KEY · 28.3 | PROSE |
| 2SA | 24 | 19768 | 46.4 | 18.0 | 64.4 | 0.0710 | NO KEY · 14.3 | PROSE |
| 1KI | 22 | 22833 | 47.7 | 16.5 | 64.2 | 0.0504 | NO KEY · 46.8 | PROSE (4 surv, accounted) |
| 2KI | 25 | 21519 | 47.3 | 17.0 | 64.3 | 0.0444 | NO KEY · 43.5 | PROSE (9 surv, accounted) |
| 1CH | 29 | 21785 | 40.8 | 23.7 | 64.5 | 0.1051 | NO KEY · 0.0 | PROSE (18 surv, accounted) |
| 2CH | 36 | 25339 | 45.5 | 19.5 | 65.0 | 0.0471 | NO KEY · 3.3 | PROSE (1 surv, accounted) |
| EZR | 10 | 7395 | 42.9 | 22.2 | 65.1 | 0.0837 | NO KEY · 0.0 | PROSE (1 surv, accounted) |
| NEH | 13 | 10679 | 42.8 | 24.7 | 67.5 | 0.1028 | NO KEY · 0.0 | PROSE |
| EST | 10 | 5512 | 47.7 | 16.9 | 64.6 | 0.0494 | NO KEY · 47.7 | PROSE (2 surv, accounted) |
| JOB | 42 | 14545 | 46.4 | 16.8 | 63.2 | 0.0406 | NO KEY · 25.0 | PROSE |
| PSA | 150 | 34357 | 48.1 | 14.3 | 62.4 | 0.0434 | NO KEY · 63.7 | PROSE (2 surv, accounted) |
| PRO | 31 | 12380 | 47.5 | 13.5 | 61.0 | 0.0332 | NO KEY · 65.5 | PROSE |
| ECC | 12 | 4699 | 49.5 | 14.7 | 64.2 | 0.0452 | NO KEY · 92.0 | PROSE |
| SNG | 8 | 2141 | 44.4 | 13.1 | 57.5 | 0.0632 | NO KEY · 0.0 | PROSE (2 surv, accounted) |
| ISA | 66 | 30728 | 45.4 | 18.3 | 63.7 | 0.0423 | NO KEY · 1.4 | PROSE |
| JER | 52 | 38085 | 47.7 | 17.5 | 65.2 | 0.0538 | NO KEY · 42.6 | PROSE (8 surv, accounted) |
| LAM | 5 | 2844 | 47.2 | 15.4 | 62.6 | 0.0418 | NO KEY · 43.8 | PROSE |
| EZK | 48 | 33646 | 46.2 | 17.6 | 63.8 | 0.0467 | NO KEY · 19.0 | PROSE (21 surv, accounted) |
| DAN | 12 | 10705 | 46.9 | 18.9 | 65.8 | 0.0603 | NO KEY · 25.0 | PROSE |
| HOS | 14 | 4454 | 45.9 | 17.7 | 63.6 | 0.0425 | NO KEY · 12.6 | PROSE |
| JOL | 3 | 1858 | 45.4 | 19.4 | 64.8 | 0.0587 | NO KEY · 1.2 | PROSE |
| AMO | 9 | 3722 | 48.5 | 17.5 | 66.0 | 0.0630 | NO KEY · 49.8 | PROSE |
| OBA | 1 | 488 | 40.2 | 22.7 | 62.9 | 0.1240 | NO KEY · 0.0 | NONE |
| JON | 4 | 1163 | 48.8 | 15.7 | 64.5 | 0.0437 | NO KEY · 77.7 | PROSE |
| MIC | 7 | 2612 | 44.8 | 18.8 | 63.6 | 0.0550 | NO KEY · 0.0 | PROSE |
| NAM | 3 | 1064 | 45.4 | 19.3 | 64.7 | 0.0617 | NO KEY · 0.6 | PROSE |
| HAB | 3 | 1189 | 47.4 | 15.7 | 63.1 | 0.0407 | NO KEY · 49.0 | PROSE |
| ZEP | 3 | 1344 | 44.7 | 18.6 | 63.3 | 0.0604 | NO KEY · 0.0 | PROSE (2 surv, accounted) |
| HAG | 2 | 1119 | 45.6 | 17.3 | 62.9 | 0.0599 | NO KEY · 3.7 | PROSE (3 surv, accounted) |
| ZEC | 14 | 5652 | 46.1 | 18.7 | 64.8 | 0.0567 | NO KEY · 12.9 | PROSE |
| MAL | 4 | 1519 | 44.0 | 18.4 | 62.4 | 0.0667 | NO KEY · 0.0 | PROSE |
| MAT | 28 | 22663 | 49.3 | 18.8 | 68.1 | 0.0859 | NO KEY · 45.7 | PROSE (2 surv, accounted) |
| MRK | 16 | 14236 | 47.1 | 19.4 | 66.5 | 0.0738 | NO KEY · 23.9 | PROSE |
| LUK | 24 | 23841 | 48.2 | 18.6 | 66.8 | 0.0720 | NO KEY · 38.8 | PROSE |
| JHN | 21 | 18258 | 50.9 | 17.1 | 68.0 | 0.0765 | KEY HOLDS · 72.5 | PROSE |
| ACT | 28 | 25586 | 48.4 | 18.5 | 66.9 | 0.0720 | NO KEY · 41.7 | PROSE |
| ROM | 16 | 9281 | 50.9 | 15.1 | 66.0 | 0.0572 | KEY HOLDS · 97.5 | PROSE |
| 1CO | 16 | 8899 | 51.4 | 16.8 | 68.2 | 0.0874 | KEY HOLDS · 69.4 | PROSE |
| 2CO | 13 | 5497 | 51.8 | 13.9 | 65.7 | 0.0768 | KEY HOLDS · 84.1 | PROSE |
| GAL | 6 | 3063 | 52.2 | 14.6 | 66.8 | 0.0681 | KEY HOLDS · 100.0 | PROSE |
| EPH | 6 | 2921 | 48.2 | 15.4 | 63.6 | 0.0394 | NO KEY · 73.1 | PROSE |
| PHP | 4 | 2102 | 51.4 | 16.7 | 68.1 | 0.0879 | KEY HOLDS · 69.0 | PROSE |
| COL | 4 | 1881 | 50.4 | 15.1 | 65.5 | 0.0601 | KEY HOLDS · 83.8 | PROSE |
| 1TH | 5 | 1854 | 51.9 | 16.2 | 68.1 | 0.0848 | KEY HOLDS · 77.0 | PROSE |
| 2TH | 3 | 991 | 48.8 | 16.2 | 65.0 | 0.0595 | KEY HOLDS · 58.5 | PROSE |
| 1TI | 6 | 2541 | 50.8 | 16.8 | 67.6 | 0.0727 | KEY HOLDS · 74.4 | PROSE |
| 2TI | 4 | 1646 | 50.0 | 15.8 | 65.8 | 0.0568 | KEY HOLDS · 81.7 | PROSE |
| TIT | 3 | 1023 | 47.8 | 16.5 | 64.3 | 0.0412 | NO KEY · 59.3 | PROSE |
| PHM | 1 | 409 | 53.8 | 15.2 | 69.0 | 0.1115 | KEY HOLDS · 75.6 | PROSE |
| HEB | 13 | 6901 | 48.9 | 14.3 | 63.2 | 0.0452 | NO KEY · 79.1 | PROSE |
| JAS | 5 | 2234 | 50.7 | 16.9 | 67.6 | 0.0725 | KEY HOLDS · 73.9 | PROSE |
| 1PE | 5 | 2468 | 49.6 | 15.0 | 64.6 | 0.0459 | NO KEY · 93.1 | PROSE |
| 2PE | 3 | 1671 | 47.3 | 15.9 | 63.2 | 0.0285 | NO KEY · 67.2 | PROSE |
| 1JN | 5 | 2483 | 48.1 | 13.9 | 62.0 | 0.0661 | KEY HOLDS · 100.0 | PROSE |
| 2JN | 1 | 298 | 51.3 | 14.4 | 65.7 | 0.0641 | KEY HOLDS · 93.3 | NONE |
| 3JN | 1 | 300 | 50.7 | 13.0 | 63.7 | 0.0710 | KEY HOLDS · 74.8 | PROSE |
| JUD | 1 | 717 | 45.5 | 18.1 | 63.6 | 0.0501 | NO KEY · 2.2 | PROSE |
| REV | 22 | 11745 | 47.5 | 19.1 | 66.6 | 0.0656 | NO KEY · 32.9 | PROSE |

## XI. THE FOUR-ELEMENT TEST

- **Inputs.** The Van Dyck Arabic Bible entire, eBible.org USFM edition, SHA-256 printed on the face of this instrument, seated at `data/usfm/`; the precedent (the 1611 Whole-Book ABC Audit, its charter, calibrated tests and verdict rule); the published general-Arabic letter-frequency table, folded by the filter's stated fold; the abjad-order mapping of §II, stated before the run.
- **Processes.** The seven-letter abjad filter over 31,104 verses in 66 books; the dual-parse gate; test 3′ on effect size (TVD floor 0.10), test 1′ on stability plus modal-and-fifth excess concentration, test 2′ on four sieves (seed 777) with a complete reading-accounting of the 114 residual candidates; the conjunctive verdict per the precedent's rule.
- **Outputs.** This instrument; the run data (`data/per_book_abc.json`); the 66 per-book note streams (`data/streams/`); the battery (`abc_arabic_bible.py` with `vd_corpus.py`, thelemic-annotated) and its printed output (`battery_abc_output.txt`).
- **Tolerances.** Gate: byte-identical dual parses, or the run stops — met on all three gate books. Thresholds stated before the run they governed; the one amendment (span precomputation after the first run's timeout) changed no threshold and is printed at §III. A candidate the accounting cannot class is printed unclassed rather than forced — none arose; a survivor whose sources share their words is never classed a collision — none was.

## TABLE OF AUTHORITIES

- The 1611 Whole-Book ABC Audit — `pontifex/research/whole-book-abc-audit/THE-WHOLE-BOOK-ABC-AUDIT.md` — the precedent entire: charter, house rule, three tests, calibration history, conjunctive verdict, and the Song of Solomon nearest miss this instrument's Philemon answers.
- The Van Dyck Arabic Bible, eBible.org USFM edition (`arb-vd`) — the corpus; provenance and SHA-256 on the face of this instrument.
- Wikipedia, "Arabic letter frequency" (the Intellaren general-Arabic counts: Ibn Kathir, *Al-Bidāya wa-l-Nihāya*; Almubarakfuri, *Al-Raḥīq Al-Makhtūm*; Al-shuri, *Tuhfat Al-Arūsayn* — 5,122,132 letters) — test 3′'s reference table, folded as printed at §IV. http://en.wikipedia.org/wiki/Arabic_letter_frequency
- The Ruth pilot — `pontifex/research/ruth-pilot/` — the normalization precedent: the seated spelling is the base layer; normalization is published, never silent.

## COLOPHON

Generated by `abc_arabic_bible.py` from the corpus named on the face of this instrument; every number in this instrument is read from `data/per_book_abc.json`, which the battery writes, so the instrument and its data cannot part. Seat: ~/workspace/pontifex/research/arabic-scriptures-audit/arabic-bible/ — Source 2 of the Arabic Scriptures Audit Program, Strand B, Part 2. The companion Pontifex weighing stands at PONTIFEX-WEIGHING.md in the same seat.

Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR, All Rights Reserved, Without Prejudice).

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without Prejudice. Right of claim hereby reserved and coined under the authority of the Living Man.

93 — Live, Love, and let Love, Live.
