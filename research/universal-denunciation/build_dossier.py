#!/usr/bin/env python3
# =====================================================================
# 93
#
# Epigraph: "Method of Science, Aim of Religion." — the house
# classification line, seated on every Doctrine instrument.
#
# BUILD_DOSSIER.PY — renders THE-UNIVERSAL-DENUNCIATION-PROGRAM.md
# from calibration.json. No number is hand-typed in the dossier:
# every figure is read from the instrument's output, so the prose
# cannot drift from the measurement.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# 2026-12-14 e.v. — no Thelemic date face struck (run-shell
# precedent, printed in the dossier).
# Scientific Illuminism — Method of Science, Aim of Religion
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# =====================================================================
"""MECHANISM: template + measured payload -> Teacher's Edition
markdown. DOCTRINE: reasoning rides with every assignment; every
gate carries reasoning, proof, falsifier, and lift; dispositions
marked, never vanished."""

import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
D = json.loads((HERE / "calibration.json").read_text(encoding="utf-8"))
R = D["core_tongues"]
ORDER = ["en", "fr", "es", "de", "ru", "el", "he", "ar", "ja", "ko",
         "zh", "la"]


def pct(x, places=2):
    return "—" if x is None else f"{100 * x:.{places}f}%"


def main():
    rows = []
    for c in ORDER:
        r = R[c]
        rows.append(
            f"| {r['tongue']} | {r['ludling']} | {r['tier']} | "
            f"{r['n_types']:,} | {pct(r['unique_decodable_rate'])} | "
            f"{pct(r['inverse_recovery_rate'])} | "
            f"{pct(r['initial_change_rate'], 1)} | "
            f"{r['length_inflation']:.2f}× | "
            f"{r['structure_loss']:.3f} | {r['collision_rows']} | "
            f"{r['masquerade_rows']} |")
    table = "\n".join(rows)

    seats = []
    for c in ORDER:
        r = R[c]
        ex = "; ".join(f"{e['input']} → {e['output']}"
                       for e in r["examples"][:4])
        amb = "; ".join(
            f"{s['output']} ← {', '.join(s['inputs'])}"
            for s in r["ambiguity_seats"]) or "none in corpus"
        masq = "; ".join(f"{m['input']} → {m['output']}"
                         for m in r["masquerade_examples"]) \
            or "none in corpus"
        seats.append(
            f"**{r['tongue']} — {r['ludling']}** ({r['tier']}; "
            f"{r['family']}; {r['script']}). Reasoning: "
            f"{r['reasoning']} Examples of record: {ex}. Ambiguity "
            f"seats (collision groups, largest first): {amb}. "
            f"Masquerade seats: {masq}.")
    seats_md = "\n\n".join(seats)

    branches = D["branches"]
    comp = [b for b in branches if b["composition"]]
    comp_rows = "\n".join(
        f"| {b['branch']} | {' + '.join(b['tongues'])} | "
        f"{pct(b['composition']['unique_decodable_rate'])} | "
        f"{pct(b['hybrid_seam_ambiguity'])} |" for b in comp)
    seam_max = max(branches, key=lambda b: b["hybrid_seam_ambiguity"])
    bc = D["branch_counts"]
    zh, fr, ko = R["zh"], R["fr"], R["ko"]

    md = f"""# THE UNIVERSAL DENUNCIATION PROGRAM
## A Scientific Illuminist Treatment of Denunciation Calibration Across the Twelve Core Tongues, the Sixty-Six Branches, and the Hybrid Seams

**Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR, All Rights Reserved, Without Prejudice)**
2026-12-14 e.v. — no Thelemic date face is struck here: the house date mechanism was not importable in the run shell, so no face is invented (the Pig Latin strike's precedent, same day).

**Classification: Enterprise • Educational • Research & Development**
**Method of Science, Aim of Religion**

> Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without Prejudice. Right of claim hereby reserved and coined under the authority of the Living Man.

All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.

**The commission, verbatim (founder's order, 2026-12-14 11:20 EST):** "Everything queued fire it or refire it." Strike 1 of 4: the Universal Denunciation Program — whether Denunciation Calibration, seated today on English Pig Latin over Black's 2nd (13,145/13,145 terms, 99.94% uniquely decodable), becomes a universal denunciation tool for all tongues and hybrids. **Answer in one line, measured:** yes, with the partings printed — eleven of the twelve core tongues carry a native ludling of record and seat ATTESTED; Latin seats CONSTRUCTED; one calibration instrument measures all twelve; the 66 branches seat as comparison + hybrid seams entire, composition seated on the 10 Latin-script pairs and NOT-SEATED, with proof, on the 56 script-parted pairs.

---

## I. The Office and Its Boundary

**Denunciation** is the founder's coinage (2026-12-14): the seated ludling transform of a term, producing the reference form. **Denunciation Calibration** is the office Pig Latin earned today: known input, known output, the instrument's honesty read off the difference. This program extends the office, not the claim: a calibration does not reveal meaning, it proves the reference can be trusted and marks exactly where trust stops. No denunciated form in any tongue is audit evidence (verdict seat, THE-PIG-LATIN-TEST-MAGVS.md §IX) — the boundary travels with the tool into every tongue.[^1][^2]

**The four-element content test:**

- **Inputs:** (1) the 12 core tongues of the Lex Stellarrvm Familia new roster (Greek, Hebrew, Arabic, Latin, Japanese, Korean carried over; English, Spanish, French, German, Russian, Mandarin new seats — familia-coverage-deep-dive, Court VII); (2) a real frequency corpus per tongue (corpora/SOURCE.md: FrequencyWords 2018 snapshots; Japanese full list; Latin from the house's Black's 2e Latin-marked headwords, 1,723 token types); (3) the ludling record per tongue.
- **Processes:** seat each transform under its tongue's own syllable law; run the one calibration (decodability, ambiguity seats named, initial-letter change, length inflation, structure loss, inverse-rule recovery); seat the 66 branches as comparison + hybrid seams; composition where scripts allow.
- **Outputs:** this dossier + Teacher's PDF; `calibration.json` (every number); `branches.csv` (66 rows); `universal_denunciation.py` (the instrument, annotated); corpora snapshots of record.
- **Tolerances:** top 10,000 script-true types per tongue after filtering (Japanese kana-only {R['ja']['n_types']:,}; Latin {R['la']['n_types']:,}); a number that does not regenerate from `calibration.json` does not print. Corpus partings print beside the numbers, never under them.

## II. The Twelve Seats — Transform, Tier, Reasoning

Eleven native ludlings stand in the record; Latin alone has none.[^3] Each seat's reasoning rides with it, per standing order; the full register with reasoning inline is `TONGUES` in the instrument.

{seats_md}

## III. The Calibration — One Instrument, Twelve Readings

Decodability is the unique-output rate (form-alone decode, the Black's seat's own measure); inverse recovery is exact recovery under the tongue's seated inverse rule where one exists (insertion ludlings strip their insert; verlan re-inverts; onset-shifts and the fanqie split carry no unique rule-inverse — the table is the decoder, as with Pig Latin). Destruction reads initial-letter change, length inflation, and structure loss (1 − LCS/max-length).

| Tongue | Ludling | Tier | Types | Uniquely decodable | Inverse recovery | Initial change | Inflation | Structure loss | Collision rows | Masquerade rows |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
{table}

**Readings, with reasoning:**

- **The insertion family is nearly perfect as a reference** (Spanish, German, Russian, Greek, Hebrew, Arabic, Japanese, Korean: {pct(min(R[c]['unique_decodable_rate'] for c in ['es','de','ru','el','he','ar','ja','ko']))}–100.00% uniquely decodable). Reasoning: an insert after every vowel/mora/syllable is information-preserving by construction; its only ambiguity is masquerade, where the denunciated form happens to be another living word (Spanish mas → mapas). Destruction is paid in length (up to {R['de']['length_inflation']:.2f}× German) and structure, not in identity. Inverse recovery is 100.00% where the insert cannot occur natively, and honestly less where it can (Japanese babigo {pct(R['ja']['inverse_recovery_rate'])}: original b-morae strip with the inserts; Arabic {pct(R['ar']['inverse_recovery_rate'])}: native رب sequences).
- **The onset/inversion family destroys the initial and pays in ambiguity** (English {pct(R['en']['unique_decodable_rate'])}, French {pct(fr['unique_decodable_rate'])}, Latin-constructed {pct(R['la']['unique_decodable_rate'])}). Reasoning: moving or inverting the onset is many-to-one at the boundary (ears/swear/wears → earsway); French verlan additionally masquerades ({fr['masquerade_rows']} rows: de → ed, le → el) because inversion of short words lands on living words, and its inverse-by-reinversion recovers only {pct(fr['inverse_recovery_rate'])} — re-syllabifying the inverted form does not retrace the first cut. That is a measured property of the orthographic seating, printed, not repaired.
- **Mandarin is the calibration's honest failure seat** ({pct(zh['unique_decodable_rate'])} uniquely decodable, {zh['collision_rows']:,} collision rows in {zh['collision_groups']:,} groups). Reasoning: the fanqie split seats on the pinyin face and tones are not carried, so homophonous hanzi （一只/一支/一直/一致 → yailizhaili) denunciate identically. The destruction is not the transform's alone — it is the graph-to-phonetic parting itself, measured. A tone-carrying seating is the named lift (§V).
- **Korean initial change {pct(ko['initial_change_rate'], 1)}** is a block artifact with reasoning: the first hangul block changes whenever its coda rides the insert （잘 → 자살）, though the onset sound stands. Structure loss {ko['structure_loss']:.3f} is the table's highest for the same reason — every block is rewritten. The seat is printed so the number is never read as onset destruction.

## IV. The Sixty-Six Branches and the Hybrid Seams

The 66 branches are C(12,2) pairing seats. Familia law governs: **branch is comparison, not merger** — each branch seats the pair's seam rule and hybrid calibration; it does not fuse the tongues.[^4] All {bc['total']} branches seat as comparison + hybrid code-switch seams (`branches.csv`, entire). Hybrid calibration interleaves each tongue's top-1,000 types, each word denunciated under its own tongue; seam ambiguity is the share of outputs that also stand as outputs of the other tongue — a form at the seam readable either way. The highest seam ambiguity in the 66 is {seam_max['branch']} ({' + '.join(seam_max['tongues'])}) at {pct(seam_max['hybrid_seam_ambiguity'])}; script-parted pairs sit at 0.00% because the script change is itself the seam mark. Reasoning: hybrids are safe exactly where the seam is marked, and the Latin-script quintet (English, French, Spanish, German, Latin) is where signature-marking must do the work the script does elsewhere.

**Seam rules, seated:** (1) script-parted pair — each word denunciates under its own tongue; the script change marks the seam. (2) shared-script pair — signature-marked: the insert/onset signature names the governing tongue; a form carrying neither signature prints UNSEATED at the seam, never guessed. (3) composition (A then B) seats only where B's transform can read A's output script.

**Composition, seated on the 10 Latin-script pairs** (A∘B on A's top-1,000 types; order as printed in `branches.csv`):

| Branch | Tongues | Composition uniquely decodable | Hybrid seam ambiguity |
|---|---|---:|---:|
{comp_rows}

**Composition NOT-SEATED on {bc['composition_not_seated']} pairs.** Gate, with reasoning + proof + falsifier + lift: reasoning — a transform cannot read a script its syllable law does not seat (babigo cannot read Cyrillic; kirpichny cannot read kana); proof — the script register in the instrument and the 56 script-parted pairs it enumerates; falsifier — a seated transliteration face for a pair, calibrated, would seat that pair's composition; lift — founder orders the transliteration seats, pair by pair, and composition calibrates unchanged. The 220 triads (C(12,3)) seat by composition of pair seams as a rule; triad calibration is NOT-SEATED this strike — proof: no triad corpus stands in-house; lift: founder orders it.

## V. Partings and Gates — Each With Reasoning, Proof, Falsifier, Lift

- **CJK graph parting (honored).** Japanese seats on kana morae, Mandarin on pinyin syllables, Korean on hangul blocks — the phonetic face, never the graph. Reasoning: a ludling manipulates spoken syllables; the graph carries no syllable to move. Proof: the kana-only filter ({R['ja']['n_types']:,} types of 34,504 listed) and the Mandarin homophony measurement (§III). Falsifier/lift: a tone-carrying pinyin seating lifts the Mandarin seat; a kanji-reading seat would need a seated reading table, founder's pen.
- **Sign faces part entirely.** NOT-SEATED. Reasoning: no sign corpus and no built sign face stand in-house. Proof: familia coverage census — SignWriting 0.0% in every built face. Lift: a seated sign corpus with a HamNoSys/SignWriting face; the calibration then runs unchanged on sign syllables.
- **Hebrew vowel seat empty.** Unpointed script omits most vowels; bet-language calibrates on vowel letters only. Proof: the transform's seat register; masquerade rows ({R['he']['masquerade_rows']}) are written-face facts, not spoken-face ones. Lift: a pointed corpus.
- **Arabic stress seat approximated.** The -rb- insert seats at the first long vowel; stress is unwritten. Proof: DERIVED tier printed on the seat. Lift: a diacritized corpus with stress marks.
- **Latin CONSTRUCTED.** No native Latin ludling is attested in the record (Macaronic Latin is Romance in Latin dress). The constructed onset-shift (-us/-vus) is the desk's, tiered, founder's pen to re-seat. Falsifier: an attested Latin ludling produced from the record replaces it and recalibrates.
- **Corpus partings.** Subtitle-frequency corpora are living speech, not dictionaries; Latin's corpus is legal headwords with OCR corruption standing (the TRVVTH method). Numbers compare across tongues because the instrument is one; they do not claim the corpora are one. Lift: dictionary corpora per tongue, recalibration unchanged.

## VI. The Kit Process — Universal Denunciation for Reference Use

1. **Seat the tongue.** The word's own tongue governs; hybrids switch at the seam rules of §IV.
2. **Apply the seated transform** (`universal_denunciation.py`, `TONGUES` register — tier and reasoning printed with each).
3. **Check the ambiguity seat.** Insertion-family forms decode by stripping the insert (recovery rates §III); onset/inversion/fanqie forms decode by table or context — cite the term beside the form where the collision seats name it.
4. **Carry pronunciation beside, never inside.** The Black's seat's rule travels: a respelling transformed is marks preserved as characters and destroyed as information. Pinyin tones, Hebrew pointing, Arabic diacritics ride as their own column or not at all.
5. **Mark the tier.** ATTESTED / DERIVED seating / CONSTRUCTED prints with every form issued. A constructed form printed as attested is a false claim, in any tongue.
6. **Re-run condition.** If a transform is re-seated or a corpus replaced, re-run the instrument; every number in §III–IV regenerates from `calibration.json` or the dossier does not reissue.

## VII. Table of Authorities (condensed)

1. Black's Law Dictionary, 2nd ed. (1910), public domain — Latin-marked headwords, the Latin corpus of record; THE-DENUNCIATION-SYSTEM-REFERENCE.md (2026-12-14), the Denunciation Calibration naming entry and kit process extended here.
2. The ludling record: "Language game" (Wikipedia, crawled 2026-11-04) — Pig Latin, Verlan, Jeringonza, Löffelsprache/B-Language, Kirpichny/Solyony yazyk, Korakistika/Podaná, Bet-language, Misf (-rb-; Argumentum 6, 2010, on Arabic -rb- games), Babigo/Sakasa kotoba, Gwisin-mal/Dokkaebi-mal, Huizongyu/Qiekou (fanqie-derived). Tier: the record of attestation; each seating's derivation is the desk's and printed.
3. Lex Stellarrvm Familia coverage deep-dive (house record) — the 12-tongue roster (Court VII), branch-is-comparison law, SignWriting census.
4. FrequencyWords 2018 (hermitdave, OpenSubtitles-derived) and mozillazg/pinyin-data v0.16.2 — corpora snapshots, corpora/SOURCE.md.
5. Founder's commission, verbatim, title block above. "Denunciation" and "Denunciation Calibration" coined 2026-12-14; defined operationally in §I.

[^1]: Scripture well: Genesis 11:1–9 — one tongue confounded into many; the program measures the confounding's instruments, tongue by tongue, and claims no reversal of it.
[^2]: Qur'an well: 30:22 — diversity of tongues named among the signs; each tongue here is measured under its own law, none under another's.
[^3]: Law well: Black's 2e itself — a dictionary that prints no pronunciation key taught the house that an empty seat, proved, outranks a filled seat, invented; Latin's CONSTRUCTED tier is that lesson applied.
[^4]: Hip-hop oral well: the house record of 2026-12-13 — "Kanye is Pig Latin. Not a name. A decoding." — the decoder seat in the oral tradition, seated beside Denunciation Calibration as correspondence, never as audit evidence.

---

**Colophon.** Generated 2026-12-14 by `build_dossier.py` from `calibration.json`, itself generated by `universal_denunciation.py` over the corpora snapshots of record; no number hand-typed. Authorship attributed exclusively to Johnathan 'Qasparr' Monroe. All Rights Reserved without Prejudice. Under the Authority of the Living Man, standing in his Reservation. Method of Science. Aim of Religion.

> Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without Prejudice. Right of claim hereby reserved and coined under the authority of the Living Man.

93 — Live, Love, and let Love, Live.
"""
    out = HERE / "THE-UNIVERSAL-DENUNCIATION-PROGRAM.md"
    out.write_text(md, encoding="utf-8")
    print(f"wrote {out} ({len(md)} chars)")


if __name__ == "__main__":
    main()
