# CORPUS PROVENANCE — Strand B (Pontifex + ABC), Source 7: Nag Hammadi

**Corpus of record:** `thomas_coptic_raw.txt` — the Coptic text of the
Gospel of Thomas ENTIRE (prologue, numbered 0, and logia 1–114; Nag
Hammadi Codex II, tractate 2, NHC II 32–51), one logion per line,
logion number followed by the Coptic in Unicode.

**Source / edition:** the Unicode transcription of the Gospel of
Thomas released into the **public domain** by its transcriber at
gospelofthomas.eu ("The transcription of the gospel of Thomas
(Unicode)"), fetched 2026-12-08 from
https://www.gospelofthomas.eu/blog/the-transcription-of-the-gospel-of-thomas-unicode/
(raw fetched page preserved beside this note as
`thomas_gospelofthomas_eu.html`). The transcriber states the text was
checked against the papyrus scans and the transcriptions of Grondin,
DeConick, Gathercole and Layton; segmentation into bound groups
follows Layton's; scribal errors are marked {} and lacunae [] in the
source. The ancient Coptic text is public; no modern translation is
used as corpus anywhere in this strand.

**Cross-witness:** the Coptic Scriptorium edition of the same
tractate (Paul Dilley, CC BY 4.0; urn:cts:copticLit:nh.thomas.
NHAM02:0-114; version 6.2.0, 2025-11-25; 6,842 tokens in its own
tokenization) was opened at data.copticscriptorium.org; its incipit
and the sampled logia 7, 77 and 95 agree letter-for-letter with the
corpus of record at those coordinates.

**Extraction and normalization (published, never silent):** the
transcription block was extracted from the fetched page (logia 0–114
all present, none missing); combining marks (supralinear stroke,
diaeresis — Unicode category Mn) are stripped by the battery as
scribal marks, not letters; editorial brackets [] and braces {} are
removed but the letters inside them are kept (the editor's
restorations of the manuscript's own letters); U+FFFD (illegible
letter in the source) is dropped as a hole, not a letter. Logion
numbers are structure, not text.

**Coordinates printed, not repaired:** (1) the manuscript's
subscriptio title ⲡⲉⲩⲁⲅⲅⲉⲗⲓⲟⲛ ⲕⲁⲧⲁ ⲑⲱⲙⲁⲥ (NHC II 51, in the
tradition) is NOT a line of this corpus — Part 1 weighs it as a cited
form; (2) token counts differ between editions by tokenization
(this corpus: 3,453 bound groups after normalization; Scriptorium:
6,842 tokens) — a tokenization coordinate, not a text coordinate.

SHA-256 of `thomas_coptic_raw.txt`:
67bd705c2f8a6f221dece176ea01d2d94a56a9bfcbc4fb2c7fb5c02dddf905bb
(also printed by the battery at run time).
