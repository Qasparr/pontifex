#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
    "Method of Science, Aim of Religion."
    -- the house motto, seated above every instrument this desk builds

NATIVE CORE -- shared machinery of the Asia native ABC arms
===========================================================

Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
XVI day of December, Dies Mercurii, Sol in Sagittarius,
Anno V:xii e.n. (2026 e.v.)

Classification: Enterprise - Educational - Research & Development
Method of Science, Aim of Religion

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All
Rights Reserved, Without Prejudice. Right of claim hereby reserved
and coined under the authority of the Living Man.

All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 -- Free to Learn, Visible Credit, Billions Clause
SPDX: LicenseRef-EE-ARR-FR-1.2

Scientific Illuminism: every assignment carries its reasoning inline
(the 777 law: a value without its reasoning is not shippable), tiers
printed ATTESTED / DERIVED / CONSTRUCTED, dispositions marked never
vanished. Founder order 2026-12-16: "Build them until its finished
or you can't" -- the UNBUILT native arms of the Asia leg, Aymara
pattern (../aymara-native-arm/): ORDER (chairs dealt mod 7) and
VALUE (foreign bank) are not native; this arm is dug from the
tongue's own phonology.

MECHANISM: one ABC note token per chair; pitch letter A-G, register
by case and ,/' octave marks, accidental ^ _ =, duration suffix.
DOCTRINE: place of articulation -> pitch class (front of mouth to
back, C-D-E-F-G, A/B reserved for glottal/fricative and liquid
bands as in the Aymara arm); manner -> register (aspiration breath
rises an octave, voicing sounds from below, plain mid); frication
sharpens (^), glides and nasals flatten (_); phonemic length ->
duration, never folded; vowels sound in the sub-anchor band (,,),
the drone the tongue rides on. The mapping tables themselves live
in each tongue module with reasoning per assignment; this core only
renders, parses, and courts them.

INPUTS / PROCESSES / OUTPUTS / TOLERANCES (the four-element spec)
Inputs:     chair tables + word lists from the tongue modules
Processes:  longest-match chair tokenization; chair -> ABC note by
            place/manner/register/duration axes; barline per word.
Outputs:    ABC 2.1 (X: T: M:none L:1/8 K:C), decoded chair text,
            pitch-class stream for the frozen battery courts.
Tolerances: roundtrip EXACT on chair sequences (100.0%); unknown
            ABC note on decode is a hard error, named; foreign
            material counted and reported, never sounded, never
            silently dropped.

93 -- Live, Love, and let Love, Live.
"""

from __future__ import annotations
import collections, re

# MECHANISM: register -2..+2 rendered ABC-style. DOCTRINE: register
# is the manner axis; five bands keep every chair recoverable.
def note(pitch, register=0, accidental="", duration=""):
    if register == 0: body = pitch
    elif register == -1: body = pitch + ","
    elif register == -2: body = pitch + ",,"
    elif register == -3: body = pitch + ",,,"
    elif register == 1: body = pitch.lower()
    elif register == 2: body = pitch.lower() + "'"
    else: raise ValueError(register)
    return accidental + body + duration

_NOTE_RE = re.compile(r"(\^\^|__|\^=|\^_|_=|\^|_|=)?([A-Ga-g])([',]*)(/\d+|\d+)?")

def parse_notes(abc_body):
    """ABC body -> note tokens. MECHANISM: barlines/spaces separate
    words and carry no chair; every note token is one chair."""
    out = []
    for tok in re.split(r"[\s|]+", abc_body.strip()):
        if not tok: continue
        pos = 0
        while pos < len(tok):
            m = _NOTE_RE.match(tok, pos)
            if not m: raise ValueError(f"unparseable ABC at {tok[pos:]!r}")
            out.append(m.group(0)); pos = m.end()
    return out

def pitch_class(note_token):
    return [c for c in note_token if c.isalpha()][0].upper()

class Arm:
    """MECHANISM: a tongue arm = chair->note table + tokenizer.
    DOCTRINE: uniqueness is proved, not asserted -- construction
    fails loud on any collision, so decode is the exact inverse."""
    def __init__(self, tongue, chairs, reasoning, tokenize_word):
        self.tongue, self.chairs, self.reasoning = tongue, chairs, reasoning
        self.tokenize_word = tokenize_word
        notes = list(chairs.values())
        assert len(set(notes)) == len(notes), \
            f"{tongue}: note collision {[n for n,c in collections.Counter(notes).items() if c>1]}"
        assert set(reasoning) == set(chairs), f"{tongue}: reasoning seat missing"
        self.note_to_chair = {v: k for k, v in chairs.items()}
    def chairs_of_words(self, words):
        chairs, foreign = [], collections.Counter()
        for w in words:
            cs, fo = self.tokenize_word(w)
            chairs.extend(cs); foreign.update(fo)
        return chairs, foreign
    def pitch_stream(self, words):
        chairs, foreign = self.chairs_of_words(words)
        return "".join(pitch_class(self.chairs[c]) for c in chairs), chairs, foreign
    def encode_abc(self, words, title):
        lines, cur = [], []
        foreign = collections.Counter()
        for w in words:
            cs, fo = self.tokenize_word(w); foreign.update(fo)
            if cs: cur.append("".join(self.chairs[c] for c in cs))
            if len(cur) >= 8: lines.append(" | ".join(cur) + " |"); cur = []
        if cur: lines.append(" | ".join(cur) + " |")
        head = [f"X:1", f"T:{title}", "M:none", "L:1/8", "K:C",
                f"% {self.tongue} phonology-native arm; foreign counted "
                f"not sounded: {dict(sorted(foreign.items()))}"]
        return "\n".join(head + lines) + "\n", foreign
    def decode_abc(self, abc):
        body = "\n".join(l for l in abc.splitlines()
                          if l and not re.match(r"^[A-Z]:", l) and not l.startswith("%"))
        chairs = []
        for tok in parse_notes(body):
            if tok not in self.note_to_chair:
                raise ValueError(f"{self.tongue}: unknown ABC note {tok!r}")
            chairs.append(self.note_to_chair[tok])
        return chairs

# MECHANISM: the Indic varnamala feature map shared by Sanskrit,
# Pali, Prakrit, Punjabi -- five places, five manners. DOCTRINE:
# the varnamala IS a phonetic table (place x manner grid attested
# in the tradition itself); sounding its axes is not ORDER mod 7.
INDIC_PLACE = {"labial": "C", "dental": "D", "retroflex": "E",
               "palatal": "F", "velar": "G"}
INDIC_MANNER = {  # manner -> (register, accidental, reasoning)
 "vu": (0, "", "voiceless unaspirated: plain mid seat"),
 "va": (1, "", "voiceless aspirated: breath rises an octave"),
 "du": (-1, "", "voiced unaspirated: voicing from below"),
 "da": (-1, "=", "voiced aspirated: below, breath marked with natural sign"),
 "nas": (0, "_", "nasal: resonance flattened at mid seat"),
}
INDIC_SERIES = {  # place -> [vu, va, du, da, nas] chairs
 "velar": "k kh g gh \u1e45".split(), "palatal": "c ch j jh \u00f1".split(),
 "retroflex": "\u1e6d \u1e6dh \u1e0d \u1e0dh \u1e47".split(),
 "dental": "t th d dh n".split(), "labial": "p ph b bh m".split(),
}
def indic_chairs(vowels, sonorants, extra=None):
    """Build chair/reasoning tables. vowels: {chair:(pitch,acc,dur,why)}
    sonorants/extra: {chair:(note,why)} explicit seats."""
    chairs, reasoning = {}, {}
    for place, row in INDIC_SERIES.items():
        for manner, chair in zip(INDIC_MANNER, row):
            reg, acc, why = INDIC_MANNER[manner]
            chairs[chair] = note(INDIC_PLACE[place], reg, acc)
            reasoning[chair] = (f"{place} {manner}: place->{INDIC_PLACE[place]} "
                                f"(front-to-back C..G); {why}")
    for chair, (pitch, acc, dur, why) in vowels.items():
        chairs[chair] = note(pitch, -2, acc, dur)
        reasoning[chair] = f"vowel sub-anchor band: {why}"
    for table in (sonorants, extra or {}):
        for chair, (nt, why) in table.items():
            chairs[chair] = nt; reasoning[chair] = why
    return chairs, reasoning

# Sonorant/fricative seats common to the Indic tongues. Reasoning:
# glides flatten toward their vowel (Aymara law), frication
# sharpens, liquids take the B band / flattened place pitch.
INDIC_SONORANTS = {
 "y": ("_F,", "palatal glide: flattened, below palatal pitch F, leaning to i"),
 "r": ("^D,", "alveolar tap/trill: sharpened vibration below dental D"),
 "l": ("_D,", "alveolar lateral: flattened below dental D"),
 "v": ("_C,", "labiodental approximant: flattened below labial C, leaning to u"),
 "\u015b": ("^F", "palatal fricative: frication sharpens palatal F"),
 "\u1e63": ("^E", "retroflex fricative: frication sharpens retroflex E"),
 "s": ("^D", "dental fricative: frication sharpens dental D"),
 "h": ("^A,", "glottal fricative: pure breath, sharpened A below mid"),
 "\u1e43": ("_A,,", "anusvara/niggahita: nasal resonance flattened in sub-anchor band"),
}
def indic_tokenizer(chairs, normalize):
    """Longest-match tokenizer over roman chairs. MECHANISM: digraph
    aspirates kh..bh are single chairs; foreign counted apart."""
    order = sorted(chairs, key=len, reverse=True)
    pat = re.compile("|".join(re.escape(c) for c in order))
    def tokenize_word(word):
        w = normalize(word)
        chairs_out, foreign, pos = [], collections.Counter(), 0
        for m in pat.finditer(w):
            for ch in w[pos:m.start()]:
                if ch.isalpha(): foreign[ch] += 1
            chairs_out.append(m.group(0)); pos = m.end()
        for ch in w[pos:]:
            if ch.isalpha(): foreign[ch] += 1
        return chairs_out, foreign
    return tokenize_word
