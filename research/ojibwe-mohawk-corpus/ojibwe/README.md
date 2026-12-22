# Ojibwe / Anishinaabemowin phrase-level corpus hunt — provenance

Founder: Johnathan 'Qasparr' Monroe. Hunt date: 2026-12-21 (fetched 2026-12-21/22 EST).
Purpose: seat composition for the BUILT Ojibwe native arm
(`~/workspace/pontifex/research/native-arms-north-america/ojibwe_native_arm.py`,
25 chairs, double-vowel orthography), previously NOT-SEATED for want of
phrase-level text. Public / open / public-domain sources only. No illicit
or dark-web sources. Restricted Midewiwin material not sought, not downloaded.

## Verdict up front

**Best ABC-battery corpus: Ojibwe People's Dictionary (OPD) example
sentences, via ELF-Lab OjibweLexicon.** 4,645 unique sentences,
18,968 whitespace words, double-vowel orthography = exact arm input.
Measured through the arm: 163,033 notes, all 25 chairs present,
foreign counted 41 (proper names: c/f/l/r/u/v), roundtrip 100.0% exact.
Licence is **CC BY-NC-SA** (see below) — noncommercial + share-alike:
fine for research/education battery; **not** cleared for commercial
bookshop sale without permission. For a commercial-clean battery, use
the public-domain 1838–1917 texts after orthography transliteration
(work not yet done; OCR is noisy).

## Downloaded (raw/)

### 1. OPD example sentences via ELF-Lab OjibweLexicon — PRIMARY
- Files: `raw/opd-elf-example_sentences.csv` (Ojibwe, English, Speaker,
  Link per row), `raw/opd-elf-example_sentences.txt`,
  `raw/opd-elf-LICENSE.md`; derived one-per-line list
  `derived/opd-example-sentences.unique.txt`.
- Source: https://github.com/ELF-Lab/OjibweLexicon (`OPD/example_sentences/`),
  commit fe2eae30587a94dd5c5999ccb78e25dc53f1f333 (2026-12-07), cloned
  2026-12-21. Underlying dictionary: Ojibwe People's Dictionary,
  University of Minnesota, https://ojibwe.lib.umn.edu
  (Nora Livesay, editor; John D. Nichols, founder/linguistic editor).
- Licence/rights: OPD site licenses most content **CC BY-NC-SA 3.0**
  (https://ojibwe.lib.umn.edu/content/copyright-usage-restrictions);
  ELF-Lab repo LICENSE.md states **CC BY-NC-SA 4.0**, copyright ELF-Lab
  (UBC) with ALT-Lab (UAlberta) and OPD (UMN). Attribution required,
  noncommercial, share-alike. Contributed photos/videos etc. excluded —
  not taken.
- Size (measured): 4,645 rows = 4,645 unique Ojibwe sentences;
  18,968 whitespace words; speakers es 2,136 / nj 1,808 / rg 516 /
  gh 82 / lw 60 / gj 23 / ls 11 / lsa 7 / blank 2.
  Note: Diederichsen & Hammerly (LREC 2026) report OPD itself holds
  "over 8,000 unique example sentences from 8 speakers" — the ELF
  extract seated here is a subset/earlier cut; the remaining ~3,400+
  would need a fresh OPD-side harvest under the same CC terms.
- Orthography: Nichols double-vowel (aa/ii/oo, e long-only, ch/j/sh/zh,
  glottal '), Southwestern/Minnesota Ojibwe. Exact match to arm chairs.

### 2. Tatoeba Ojibwe (oji) — SECONDARY, small
- File: `raw/tatoeba-oji_sentences.tsv.bz2`;
  derived `derived/tatoeba-oji-sentences.txt`.
- Source: https://downloads.tatoeba.org/exports/per_language/oji/oji_sentences.tsv.bz2
  (Tatoeba weekly export; also mirrored as OPUS Tatoeba en-oj,
  https://opus.nlpl.eu/legacy/Tatoeba/v2026-07-08/en-oj_sample.html).
- Licence: Tatoeba sentences CC BY 2.0 FR (per-sentence licence shown
  on tatoeba.org). Attribution required; commercial use allowed by CC BY.
- Size (measured): 112 sentences, 256 words, all unique.
  Arm: 1,985 notes, 25/25 chairs, foreign 1, roundtrip 100%.
- Orthography: mixed — mostly double-vowel, some Eastern syncopated
  forms (Gdi-anishnaabem-na?, ndi anishnabem) and learner spellings.
  Usable, but speaker authority is weaker than OPD.

### 3–8. Public-domain print texts (archive.org OCR, _djvu.txt only)
All published before 1930; public domain in the US. OCR token counts
include English front matter / facing translation — **not** Ojibwe-only
counts. Orthographies are missionary/phonetic, **not** double-vowel:
each needs a transliteration seat before the arm can sound it honestly.
PDFs not downloaded (size); identifiers below retrieve them.

| File | Work | Date | Archive ID | OCR tokens |
|---|---|---|---|---|
| `raw/john1838-minuajimouin_djvu.txt` | Gospel of John, trans. John & Peter Jones, American Board orthography (La Pointe) | 1838 | minuajimouingaiz00jone | 17,040 |
| `raw/matthew1839-minuajimouin_djvu.txt` | Gospel of Matthew, American Board orthography; Newberry open-access terms | 1839 | Ayer_BS345_C51_1839 | 21,352 |
| `raw/hymns-cihm_07845_djvu.txt` | Peter Jones (Kahkewaquonaby) Ojebway hymns, English facing, syllable-divided English-letter spelling (1877 reprint of 1840) | 1840/1877 | cihm_07845 | 47,544 |
| `raw/nt1844-ojibwa_djvu.txt` | New Testament, American Bible Society | 1844 | P000215 | 165,019 |
| `raw/nt1854-omeara-chippewa_djvu.txt` | New Testament, trans. F. A. O'Meara, Toronto (SPCK); uh/ah phonetic spelling | 1854 | biblechippewa00unknuoft | 153,343 |
| `raw/jones1917-ojibwa-texts-part1_djvu.txt` | William Jones, *Ojibwa Texts* Part I (Nanabushu tales etc.), ed. Michelson, AES vol. VII; phonetic diacritics, Ojibwa/English interleaved leaves, OCR diacritics corrupt | 1917 | ojibwatextsvolu00michgoog | 126,690 |

Also located, not downloaded (duplicate witnesses): 1875 NT
(OJIB75_DBS_HS), Jones Part II / alternate scan
(ojibwatextscoll07jonerich, 1917–19), Matthew Moosonee 1880
(cihm_06642). Cornell Huntington copy of the 1856 NT (hunt0040) is
stated public domain by Cornell University Library.

Cultural note: Jones's tales are Ojibwa narrators' traditional literature
in print; public-domain copyright status does not transfer cultural
authority. Credit narrators/communities in any publication.

## Located but NOT downloaded — with reasoning and lift

- **Wiigwaas / Wiigwaasaatig corpus (ELF-Lab, UBC)** — ~250,000 words of
  contemporary Ojibwe planned, "stay tuned"; not released as of hunt.
  Lift: public release. https://elf-lab.github.io/projects/
- **Modern Ojibwe Bible (OJBR)** — Shorter OT + NT, © 2008 Canadian
  Bible Society (NT 1988); personal use, ≤500 verses quotation.
  Excluded: copyrighted. Lift: CBS permission.
- **Eastern/Southwestern dialect corpus** (Person, AmericasNLP 2023) —
  611 Southwestern (Oshkaabewis Native Journal vol. 8) + 434 Eastern
  (Corbiere & Jones 2012) sentences; permission was granted to those
  authors, not a public licence; the paper's GitHub link
  (evanperson/OjibweDialect) returned "Repository not found" 2026-12-21.
  Lift: editor/author permission. (The Oshkaabewis/ folder in
  OjibweLexicon is lexicon CSVs, not story sentences.)
- **lecslab/monoling_oji (Hugging Face)** — sentence list resembling
  Tatoeba material, no dataset card / no licence stated. Excluded:
  rights unknown. Lift: licence statement from uploader.
- **Densmore, *Chippewa Music* (BAE Bull. 45, 1910; Bull. 53, 1913)** —
  public domain (US govt), 340 songs analysed across both volumes,
  but includes Midewiwin ceremonial songs. **Not downloaded**: house
  restricted-Midewiwin gate stands uncrossed. Lift: founder ruling
  scoping non-ceremonial songs only.
- **OPD full site scrape** — not done; ELF extract suffices and is the
  holder-collaborating channel. Remaining OPD sentences (see §1) are
  the obvious expansion under CC BY-NC-SA.

## Counts file
`counts.json` — measured sizes and arm statistics above, machine-readable.

## Recommended battery seating
1. Primary (research/education): `derived/opd-example-sentences.unique.txt`
   — seat composition now; print CC BY-NC-SA attribution + NC limit
   wherever the battery prints.
2. Commercial-clean path: transliterate John 1838 or Matthew 1839
   (smallest, key to orthography printed in-book) to double-vowel,
   proof against OPD headwords, then battery. Jones 1917 is the
   richest native-narrator prose but the hardest OCR/diacritic repair.
3. Tatoeba 112 as a CC BY smoke-test set only.

All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
(Provenance compilation only; corpus texts retain their own licences above.)
