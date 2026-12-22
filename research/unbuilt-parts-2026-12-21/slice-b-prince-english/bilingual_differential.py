#!/usr/bin/env python3
# 93
# Epigraph: "Method of Science, Aim of Religion."
# BILINGVAL_DIFFERENTIAL.PY — generalized bilingual ABC differential
# instrument: one frozen battery, many corpora/tongues, verdict per corpus
# and differential coordinates against a reference corpus.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XXI day of December, Dies Lunae, Sol in Sagittario, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
#
# MECHANISM: A-G filter entire (house Whole-Book ABC Audit method, seated
# 2026-12-02, first bilingual strike Prince MAGVS 2026-12-21): keep letters
# A-G/a-g, uppercase = notes. No key/rhythm/barline added; the filter is
# the experiment. Tests FROZEN before any re-strike and never tuned:
#   (1) key holds iff modal note is modal in >=2/3 of chapters AND its
#       whole-corpus share >= 20%;
#   (2) musical candidates: repeated >=8-note phrases whose occurrences
#       come from differing word cores (count > 0 required);
#   (3) distribution NOT tongue-frequency iff chi-square p<0.001 (df 6)
#       AND total-variation distance >= 0.05 vs the tongue's published
#       letter frequencies renormalized over A-G.
# Composition BUILT only if all three pass; otherwise UNBUILT, with the
# failing coordinate named. The differential layer then reports, per
# corpus vs a named reference: delta notes, delta modal share, delta TVD,
# TVD distance to the frozen floor, and per-note percentage-point deltas —
# the coordinate where tongues/translations part, never a verdict blob.
# DOCTRINE: negative at full size is honour; thresholds never tuned to
# rescue a corpus; a re-strike that crosses the floor moves the seat, a
# re-strike that does not confirms it. Reasoning rides with every number.
# Inputs: chapter-segmented plain text (list[str]) + tongue key ('en'/'it'
# seated; new tongues seat their published A-G frequencies here, cited).
# Processes: filter, three frozen tests, differential coordinates.
# Outputs: plain dicts (JSON-seatable) per corpus and per differential.
# Tolerances: exact integer counts; chi2 p via regularized upper gamma;
# TVD/modal share rounded only at print, verdicts on unrounded values
# (identical to the seated Prince instrument, which rounded TVD to 4dp
# before comparing — 0.0368/0.0575 sit far from the floor, no seat turns
# on the rounding; recorded here so the seam is named, never hidden).
import collections
import math
import re

# --- Frozen battery constants (seated Prince MAGVS, 2026-12-21) ----------
# MECHANISM: these four numbers ARE the battery. Changing any one is a new
# instrument requiring a new seating, never an edit in place.
KEY_CHAPTER_FRACTION = 2 / 3     # modal note modal in >= 2/3 of chapters
KEY_MODAL_SHARE_FLOOR = 0.20     # modal share >= 20%
CHI2_P_CEILING = 0.001           # df 6
TVD_FLOOR = 0.05                 # effect-size floor vs tongue frequency
PHRASE_LEN = 8                   # repeated-phrase length in notes

# Published letter frequencies (percent), renormalized over A-G in audit.
# EN: standard English letter frequency table as seated in the Prince
# instrument. IT: standard Italian letter frequency table, same seating.
# DOCTRINE: same tables for every re-strike — a new table is a new battery.
FREQ = {
    "en": dict(A=8.17, B=1.49, C=2.78, D=4.25, E=12.70, F=2.23, G=2.02),
    "it": dict(A=11.74, B=0.92, C=4.50, D=3.73, E=11.79, F=0.95, G=1.64),
}
NOTES = "ABCDEFG"


def chi2_p(x, df=6):
    """Regularized upper incomplete gamma Q(df/2, x/2).

    MECHANISM: series below a+1, continued fraction above (Numerical
    Recipes gammp/gammq), identical to the seated Prince instrument so
    re-strikes reproduce seated p-values digit for digit.
    """
    a = df / 2
    xx = x / 2
    if xx < a + 1:
        s = 1 / a
        t = s
        for n in range(1, 200):
            t *= xx / (a + n)
            s += t
        return 1 - s * math.exp(-xx + a * math.log(xx) - math.lgamma(a))
    b = xx + 1 - a
    c = 1e300
    d = 1 / b
    h = d
    for i in range(1, 200):
        an = -i * (i - a)
        b += 2
        d = an * d + b
        if abs(d) < 1e-300:
            d = 1e-300
        c = b + an / c
        if abs(c) < 1e-300:
            c = 1e-300
        d = 1 / d
        delta = d * c
        h *= delta
        if abs(delta - 1) < 1e-12:
            break
    return math.exp(-xx + a * math.log(xx) - math.lgamma(a)) * h


def stream(text):
    """A-G filter: keep A-G/a-g letters, uppercase = notes.

    MECHANISM: accented letters (à, ù) are not A-G and drop out, exactly
    as in the seated instrument; the filter is the experiment.
    """
    return "".join(c.upper() for c in text if c.upper() in NOTES and c.isalpha())


def audit_chapters(chapters, tongue):
    """Run the frozen battery on chapter-segmented text.

    Inputs: chapters (list[str], body text per chapter, headings as the
    edition prints them), tongue key into FREQ.
    Outputs: dict with counts, pct, modal, key/musical/tongue-frequency
    verdicts, composition_built, failing_coordinates, finalis string.
    """
    freq = FREQ[tongue]
    streams = [stream(c) for c in chapters]
    whole = "".join(streams)
    counts = collections.Counter(whole)
    n = len(whole)
    tot = sum(freq.values())
    exp = {k: n * v / tot for k, v in freq.items()}
    chi = sum((counts[k] - exp[k]) ** 2 / exp[k] for k in NOTES)
    tvd = 0.5 * sum(abs(counts[k] / n - freq[k] / tot) for k in NOTES)
    modal_note, modal_count = counts.most_common(1)[0]
    seg_modal = sum(
        1 for s in streams
        if s and collections.Counter(s).most_common(1)[0][0] == modal_note
    )
    # Repeated PHRASE_LEN-grams with word-core diversity: a phrase counts
    # as a musical candidate only if its occurrences sit in differing word
    # cores, so one repeated word cannot mint a candidate alone.
    words = re.findall(r"[A-Za-zÀ-ÿ']+", " ".join(chapters))
    note_word = []
    for wi, w in enumerate(words):
        note_word += [wi] * len(stream(w))
    grams = collections.defaultdict(list)
    for i in range(len(whole) - (PHRASE_LEN - 1)):
        grams[whole[i:i + PHRASE_LEN]].append(i)
    reps = {g: v for g, v in grams.items() if len(v) >= 2}
    musical = 0
    examples = []
    for g, idxs in reps.items():
        cores = set()
        for i in idxs[:20]:
            ws = [words[note_word[j]].lower() for j in range(i, i + PHRASE_LEN)]
            cores.add(" ".join(ws[1:-1]))
        if len(cores) > 1:
            musical += 1
            if len(examples) < 5:
                examples.append([g, len(idxs)])
    key_holds = bool(
        seg_modal >= KEY_CHAPTER_FRACTION * len(chapters)
        and modal_count / n >= KEY_MODAL_SHARE_FLOOR
    )
    p = chi2_p(chi)
    not_tongue = bool(p < CHI2_P_CEILING and tvd >= TVD_FLOOR)
    failing = []
    if not key_holds:
        failing.append("key")
    if musical == 0:
        failing.append("musical_candidates")
    if not not_tongue:
        # Name the exact sub-coordinate: significance vs effect floor.
        failing.append("tvd_floor" if p < CHI2_P_CEILING else "chi2_significance")
    return dict(
        tongue=tongue,
        chapters=len(chapters),
        notes=n,
        counts={k: counts[k] for k in NOTES},
        pct={k: round(100 * counts[k] / n, 2) for k in NOTES},
        modal=modal_note,
        modal_share=round(modal_count / n, 4),
        chapters_modal_agree=f"{seg_modal}/{len(chapters)}",
        key_holds=key_holds,
        chi2=round(chi, 1),
        p=p,
        tvd=round(tvd, 4),
        tvd_margin_to_floor=round(tvd - TVD_FLOOR, 4),
        not_tongue_frequency=not_tongue,
        repeated_8grams=len(reps),
        musical_candidates=musical,
        examples=examples,
        chapter_notes=[len(s) for s in streams],
        finalis="".join(s[-1] for s in streams if s),
        composition_built=bool(key_holds and musical > 0 and not_tongue),
        failing_coordinates=failing,
    )


def differential(corpus, reference):
    """Differential coordinates of one audit dict vs a reference audit.

    MECHANISM: deltas are corpus minus reference; per-note deltas in
    percentage points. DOCTRINE: report where they part (the coordinate),
    never a blended verdict — each corpus keeps its own BUILT/UNBUILT.
    """
    return dict(
        delta_notes=corpus["notes"] - reference["notes"],
        delta_modal_share=round(corpus["modal_share"] - reference["modal_share"], 4),
        delta_tvd=round(corpus["tvd"] - reference["tvd"], 4),
        delta_pct={k: round(corpus["pct"][k] - reference["pct"][k], 2) for k in NOTES},
        same_modal=corpus["modal"] == reference["modal"],
        same_verdict=corpus["composition_built"] == reference["composition_built"],
    )


def weigh(word):
    """Ordinal bank weighing (A=1..Z=26), inscriptional dress as given."""
    return sum(ord(c) - 64 for c in word.upper() if "A" <= c <= "Z")
# 93 — Live, Love, and let Love, Live.
