# Mohawk (Kanien'kéha) phrase-level corpus hunt — provenance

Founder: Johnathan 'Qasparr' Monroe. Hunt date: 2026-12-21 (EST).
Purpose: seat composition for the house native-arms Mohawk instrument
(word seats BUILT, composition NOT-SEATED for want of phrase-level text).
Rule applied: public / open / public-domain only. No illicit or dark-web
sources. Nothing below was taken from a source whose rights were unstated
or copyrighted; those are recorded in §3 only, not downloaded.

All downloaded files are in `raw/`, byte-as-fetched, unedited. OCR layers
are machine text from page scans — expect character errors (e.g. `0` for
`o`, `8` misread) and verify any quoted line against the scan image.

## 1. Downloaded — public domain / open licence

Token counts are whitespace tokens in the fetched OCR/TSV, including
front matter and, where bilingual, English. They are size measures, not
clean Mohawk word counts.

| File in raw/ | Work | Date | Source (Internet Archive id / URL) | Rights | Size fetched | Orthography |
|---|---|---|---|---|---|---|
| `holygospelstrans00onas_djvu.txt` | *The Holy Gospels* — Matthew, Mark, Luke, John, trans. Chief Joseph (Sosé) Onasakenrat of Kanesatake, Montreal: John Lovell & Son for British & Foreign Bible Society. 324 pp., text entirely Mohawk | 1880 | IA `holygospelstrans00onas` (Univ. of Toronto / Thomas Fisher copy); alt copy IA `cihm_02122`; Smithsonian copy `holygospels00mont`, "No Copyright - United States" | Public domain: published 1880 (pre-1930 US); translator d. 1881 (Canada life+70 expired 1951). Bible.com MHK notice likewise: the four Gospels text "is in the public domain" | 591,609 B; 18,151 lines; 67,552 tokens. Matthew alone counted elsewhere as 28 ch., 1,071 verses, ~16,350 words | Pre-standard Kanesatake missionary spelling; figure **8 = w-sound** (e.g. *shok8atak8en*); no long-vowel colon, no tone accents |
| `gospelaccording00nortgoog_djvu.txt` | *The Gospel According to Saint John in the Mohawk Language*, New-York: American Bible Society (attrib. John Norton) | 1818 | IA `gospelaccording00nortgoog` | Public domain (Google Books PD notice in file; pre-1930) | 259,262 B; 9,941 lines; 40,264 tokens (incl. English chapter heads) | Early-19th-c. English-missionary spelling: `gh`, `ts`, `y` glides, no colon/accent system |
| `cihm_49595_djvu.txt` | *Nene Karighwiyoston tsinihorighhoten ne Saint John* = John, London: British & Foreign Bible Society, Mohawk attrib. John Norton; Mohawk and English on opposite pages | 1804 | IA `cihm_49595` (Canadiana) | Public domain (1804) | 285,250 B; 14,509 lines; 44,594 tokens (bilingual, ~half English) | Same early missionary spelling as 1818 John; bilingual facing text makes it the best early alignment witness |
| `cihm_27976_djvu.txt` | *The Acts of the Apostles in the Mohawk Language* (*Ne ne jinihodiyeren ne rodiyatadog...*), trans. William Hess & John A. Wilkes Jr., New-York: Young Men's Bible Society; 121 pp. | 1835 | IA `cihm_27976` (Canadiana oocihm.27976) — identity verified from title page inside file | Public domain (1835) | 238,289 B; 9,269 lines; 27,329 tokens | 1830s missionary spelling, `j` for affricate, no colon/accent |
| `cihm_01022_djvu.txt` | *Ne Paul yehshakohyahtonny ne Romanhahka* — Epistle to the Romans, trans. A. Martin | 1879 | IA `cihm_01022` (Canadiana) | Public domain (1879; Canadian PD notice on file record) | 79,285 B; 3,845 lines; 10,744 tokens | Late missionary spelling, hyphenated syllable breaks in print |
| `collectionofpsal00comp_djvu.txt` | *A Collection of Psalms and Hymns in the Mohawk Language, for the Use of the Six Nation Indians*, Hamilton: Ruthven, for New-England Corporation, attrib. Henry Aaron Hill; English/Mohawk opposite pp.1–62, Mohawk only pp.63–80 | 1839 | IA `collectionofpsal00comp`; alt IA `cihm_90639` | Public domain (1839) | 133,991 B; 6,087 lines; 25,243 tokens (bilingual) | 1830s Six Nations missionary spelling; sung verse — phrase lines, not prose sentences |
| `collectionpsalm00_djvu.txt` | *A Collection of Psalms and Hymns in the Mohawk Language* (later ed., Toronto: New England Co.; Isaac Barefoot), 63 pp. | 1871 | IA `collectionpsalm00` (Smithsonian Libraries; record: "Possible copyright status: Public domain") | Public domain (1871) | 139,239 B; 9,671 lines; 29,516 tokens | Later missionary spelling; OCR noisier at front matter |
| `cihm_06388_djvu.txt` | Horatio Hale (ed.), *The Iroquois Book of Rites*, Philadelphia: D. G. Brinton. **Canienega (Mohawk) Book pp.116–139**: condolence/installation oratory, Mohawk text with English translation on opposite pages; Onondaga Book pp.140–145 is NOT Mohawk — exclude that span | 1883 | IA `cihm_06388`; alt IA `cu31924099385514` / `iroquoisbookofri00hale` (1969 AMS reprint `iroquoisbookofri0000hale` is access-restricted — not used) | Public domain (1883) | 418,113 B; 12,199 lines; 67,323 tokens (mostly English introduction/notes; Mohawk span is pp.116–139 only) | Hale's 19th-c. scholarly transcription of an 18th-c. Mohawk manuscript tradition; no colon/accent standard |
| `Ayer_PM1883_C86_1883_djvu.txt` | Jean-André Cuoq, *Lexique de la langue iroquoise, avec notes et appendices*, Montréal: J. Chapleau & Fils. Mohawk of Lac des Deux-Montagnes (Kanesatake/Oka), roots + derivatives with French glosses and phrase examples | 1882 | IA `Ayer_PM1883_C86_1883` (Newberry Ayer Collection) | Public domain: 1882 pre-1930 US; Cuoq d.1898, Canada life+70 expired 1968 | 524,453 B; 25,628 lines; 78,363 tokens (Mohawk headwords + French) | French-missionary spelling (Sulpician, Oka); dictionary, not running text — phrase examples embedded in entries |
| `moh_sentences.tsv` + `moh_sentences_detailed.tsv` (+ `.bz2` originals) | Tatoeba Mohawk (`moh`) sentence export | sentences added 2014– , export fetched 2026-12-21 | https://downloads.tatoeba.org/exports/per_language/moh/moh_sentences.tsv.bz2 | **CC BY 2.0 FR** (Tatoeba sentence licence; attribute Tatoeba contributors) | **75 sentences** (site search shows 76 results; export holds 75), 232 Mohawk tokens, ~170 types | **Modern standard orthography** (1993 Tyendinaga standard family): long-vowel colon, acute/grave tone, glottal `'` — the only clean modern-orthography phrase set downloaded |

SHA-256 (first 16 hex) at fetch: holygospelstrans00onas `036f4e2111a5407c`;
gospelaccording00nortgoog `3a520cf324040233`; cihm_49595 `7802a6f111c6a4e5`;
cihm_27976 `974d747c54fd9394`; cihm_01022 `a85fe029b9d63c2b`;
collectionofpsal00comp `9dd66afff341e30f`; collectionpsalm00 `0ee6ea3811c302ee`;
cihm_06388 `70263f35b0fa7f4c`; Ayer_PM1883_C86_1883 `7849bb86542d5bb2`;
moh_sentences.tsv `89dcd31daa98518b`.

Fetch pattern for IA items: `https://archive.org/download/<id>/<id>_djvu.txt`.

## 2. Best candidates for seating composition

1. **Bulk phrase text — Onasakenrat 1880 Gospels.** Largest entirely-Mohawk
   running text that is unambiguously public domain (~67.5k OCR tokens,
   four Gospels, verse-numbered so phrase boundaries are given). Cost:
   pre-standard orthography (`8` = w, no length/tone marks) and OCR noise.
   A normalization map (8→w, then length/tone only where a modern witness
   attests it — never invented) is required before it can feed the modern
   instrument. Verse alignment to any English Gospel gives free glossing.
2. **Modern-orthography seed — Tatoeba 75 sentences, CC BY.** Tiny, but
   clean, current-standard, sentence-level, with translations on site.
   Enough to test composition mechanics in modern spelling; not enough
   to cover the instrument alone.
3. **Non-biblical oratory — Hale 1883, Canienega Book pp.116–139.**
   Condolence-council oratory in Mohawk with facing English: the best
   public-domain witness that is neither scripture nor hymnody. Extract
   only that page span; the Onondaga span and English apparatus must not
   be counted as Mohawk.
4. **Alignment / dialect witnesses:** Norton John 1804 (bilingual facing),
   Acts 1835, Romans 1879, hymns 1839/1871 (sung phrase lines), Cuoq 1882
   (entry-embedded phrases, French gloss, Oka dialect).

Recommended seating: Tatoeba for modern-spelling composition tests +
Onasakenrat 1880 (normalized, verse-segmented) for bulk + Hale Canienega
span for oratory register. That combination can lift composition from
NOT-SEATED, with orthography tier marked per source.

## 3. Recorded, NOT downloaded — rights gated or unstated

- **Complete Mohawk Bible, MHK (bible.com v2345):** first complete Bible;
  only the 1880 Onasakenrat Gospels are PD. 2001–2014 books © Mohawk Bible
  Translation Team; remainder © Harvey Satewas Gabriel 2023. Not taken.
  A separate MOH1880 edition (bible.com v3373) carries the PD Gospels only.
- **kanienkeha.org vocabulary:** many example sentences in modern spelling,
  stated as taken from Deering & Harries-Delisle, *Mohawk: A Teaching
  Grammar* (preliminary version). No open licence found — purchase/permission
  road, not copied.
- **tsitsho.com dictionary:** "Everyday sentences" category, 556 entries,
  modern spelling; rights unstated — not copied.
- ***A Dictionary of Kanien'kéha with Connections to the Past*** (Univ. of
  Toronto Press, Aug 2024, $70 CAD): some entries carry example sentences;
  in copyright — not taken.
- **NRC Canada / Onkwawénna Kentyóhkwa:** Kawennón:nis verb conjugator and
  UniMorph Kanien'kéha dataset (1,419K generated conjugations, 2024) —
  "not publicly available by default; available upon request for research
  and educational purposes" (community preference). Word-level anyway.
- **Kanyen'kéha speech corpus** (Interspeech 2025 evaluation): 4,011
  utterances / 5.1 h audio, 5 speakers, plus 1.6k written sentences used
  by permission. Not open — request road only.
- **Ohèn:ton Karihwatéhkwen (Thanksgiving Address), Kahnawà:ke Community
  Wellness Plan 2024–2032:** full modern-spelling Mohawk text with English,
  proofed by Aronhiióstha Deer & Mary McComber 2024. Community document,
  rights unstated — recorded, not copied. Ask Kahnawà:ke before any use.
- **Great Law (Kaianere'kó:wa) web guides** (e.g. handsomelake.ca): short
  Mohawk/Onondaga gloss lines per law, rights unstated, mixed-nation
  spelling — recorded only. No open full Mohawk Great Law text was found;
  the PD oratory witness is Hale 1883 above.
- **FirstVoices (Kanehsatà:ke), KORLCC audio archives, Kanehsatà:ke Voices:**
  community-held recordings/lessons — link, never copy, without partnership.
- **NYPL, Joseph Brant (Thayendenegea) Speech of the Six Nations,
  23 Oct 1783:** item believed PD in the US; Mohawk transcript + modern
  translation via NYPL exhibition page — a single-speech witness, fetch
  from NYPL if wanted.
- **Omniglot sample songs** (2 short songs, sourced to kahonwes.com):
  rights unstated — named only, not reproduced here.
- **Book of Common Prayer in English and Mohawk with Brant's Mark (1787)**
  and **Daniel Claus, Mohawk Primer (1828)**: PD, on IA/HathiTrust per
  Online Books Page; not fetched this pass — next fetch candidates.
- **Bruyas, *Radical Words of the Mohawk Language* (1862/63):** PD
  dictionary, HathiTrust/IA; Cuoq 1882 was fetched instead this pass.

## 4. Orthography summary

- **Modern standard (1993, Tyendinaga):** 12 letters + nasal `en/on`,
  colon = long vowel, acute = short high tone, grave+colon = long falling,
  `'` = glottal stop; east/centre/west vary `ts/tsi/tsy` and `i/y`.
  Only Tatoeba (downloaded) and the gated modern sources use it.
- **1880 Onasakenrat:** `8` = w-sound; otherwise plain Latin letters,
  no length/tone. Kanesatake.
- **1804–1879 missionary texts:** English- or French-based spellings
  (`gh`, `j`, `y`, doubled vowels), inconsistent between printers.
  Every pre-1900 source needs a stated normalization map; none may be
  silently respelled into the modern standard.
