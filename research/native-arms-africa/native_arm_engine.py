#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93

    "Method of Science, Aim of Religion."

NATIVE ARM ENGINE -- shared mechanism for the Africa phonology-native
ABC arms. Authorship attributed exclusively to Johnathan 'Qasparr'
Monroe (Greek, -ARR, All Rights Reserved, Without Prejudice).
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

WHY: ORDER mod7 dealt chairs by alphabet arithmetic; VALUE imposed a
foreign bank. This engine sounds each tongue's own axes instead:
place -> pitch class, manner/phonation -> accidental, register/tone
-> octave, phonemic length/gemination -> duration. The per-tongue
modules seat the chairs and reasoning; this engine only tokenizes
(longest match, digraph = one chair), encodes ABC 2.1, decodes as
exact inverse, counts foreign glyphs (marked, never vanished), and
runs the frozen battery (TVD>=0.10, key, 8-gram phrase>=3,
conjunction in one unit -- Aymara pattern, criteria unchanged).
Instrument BUILT is not composition BUILT: the battery verdict is
printed honest, whatever it says.
Inputs: native-dress text. Processes: longest-match chairs, map,
word barlines, phrase lines. Outputs: ABC, decoded chairs, stats,
battery JSON. Tolerances: roundtrip EXACT on chair sequences;
unknown ABC note on decode is a hard error, named.
93 -- Live, Love, and let Love, Live.
"""
from __future__ import annotations
import collections, re, unicodedata

NOTE_RE = re.compile(r"(\^\^|__|[_^=])?([A-Ga-g])([',]*)(\d*)(/\d*)?")
PHRASE_END = set(".;:?!\n")
SEPARATORS = set(", \t\r\"()[]{}<>«»“”‘’—–-/\\|_=+*&%$#@~°…0123456789")


def note(pitch, accidental="", register=0):
    """MECHANISM: pitch class + accidental + octave register -> ABC.
    DOCTRINE: register 0 = mid (C), -1 = C, , +1 = c, +2 = c'."""
    if register >= 1:
        return accidental + pitch.lower() + "'" * (register - 1)
    return accidental + pitch.upper() + "," * (-register)


def pitch_class(note_token):
    return [c for c in note_token if c.isalpha()][0].upper()


class Arm:
    """One tongue's phonology-native arm: chairs -> ABC notes."""

    def __init__(self, name, title, chairs, merge_doubles=(),
                 merge_max=2, aliases=None):
        self.name, self.title = name, title
        self.chairs = dict(chairs)          # chair -> ABC note token
        self.merge_doubles = set(merge_doubles)
        self.merge_max = merge_max
        self.aliases = aliases or {}        # counted normalizations
        notes = list(self.chairs.values())
        assert len(notes) == len(set(notes)), \
            f"{name}: note collision {[n for n in notes if notes.count(n)>1]}"
        self.inverse = {v: k for k, v in self.chairs.items()}
        for c in self.merge_doubles:        # length = duration, exact
            for d in range(2, merge_max + 1):
                tok = self.chairs[c] + str(d)
                assert tok not in self.inverse, f"{name}: {tok} collision"
                self.inverse[tok] = c * d
        self._order = sorted(self.chairs, key=len, reverse=True)

    def tokenize(self, text):
        text = unicodedata.normalize("NFC", text).lower()
        norm = 0
        for a, b in self.aliases.items():
            norm += text.count(a)
            text = text.replace(a, b)
        phrases, phrase, word = [], [], []
        foreign = collections.Counter()

        def end_word():
            nonlocal word
            if word:
                phrase.append(self._merge(word)); word = []

        def end_phrase():
            nonlocal phrase
            end_word()
            if phrase:
                phrases.append(phrase); phrase = []

        i = 0
        while i < len(text):
            ch = text[i]
            if ch in PHRASE_END:
                end_phrase(); i += 1; continue
            hit = next((c for c in self._order
                        if text.startswith(c, i)), None)
            if hit is not None:
                word.append(hit); i += len(hit); continue
            if ch in SEPARATORS or ch in "'`ʼ’":
                end_word(); i += 1; continue
            foreign[ch] += 1; end_word(); i += 1
        end_phrase()
        return {"phrases": phrases, "foreign": foreign,
                "normalizations": norm}

    def _merge(self, word):
        """Adjacent identical length/geminate chairs -> one token of
        duration 2 (or 3 where seated): length is time, never folded.
        Decode expands it back, so roundtrip stays exact."""
        out, i = [], 0
        while i < len(word):
            c = word[i]
            if c in self.merge_doubles:
                j = i
                while j < len(word) and word[j] == c and \
                        j - i < self.merge_max:
                    j += 1
                if j - i >= 2:
                    out.append(c * (j - i)); i = j; continue
            out.append(c); i += 1
        return out

    def chair_note(self, token):
        if token in self.chairs:
            return self.chairs[token]
        # merged double/triple: base note + duration
        for d in (3, 2):
            if len(token) % d == 0:
                base = token[:len(token) // d]
                if base in self.merge_doubles and base * d == token:
                    return self.chairs[base] + str(d)
        raise KeyError(f"{self.name}: unseated chair {token!r}")

    def encode(self, text, title=None):
        tok = self.tokenize(text)
        lines = ["X:1", f"T:{title or self.title}",
                 "C:Johnathan 'Qasparr' Monroe -ARR (native arm, "
                 "XVI Dec 2026)", "M:none", "L:1/8", "K:C"]
        if tok["foreign"]:
            lines.append("% foreign counted, not sounded: " + ", ".join(
                f"{c!r}x{n}" for c, n in sorted(tok["foreign"].items())))
        if tok["normalizations"]:
            lines.append(f"% alias normalizations counted: "
                         f"{tok['normalizations']}")
        for phrase in tok["phrases"]:
            bars = [" ".join(self.chair_note(c) for c in w)
                    for w in phrase]
            lines.append(" | ".join(bars) + " |")
        if len(lines) == 6 or lines[-1].startswith("%"):
            lines.append("z |")
        else:
            lines[-1] = lines[-1][:-1] + "|]"
        return "\n".join(lines) + "\n", tok

    def decode(self, abc_text):
        phrases, phrase, word = [], [], []

        def end_word():
            nonlocal word
            if word:
                phrase.append(word); word = []

        def end_phrase():
            nonlocal phrase
            end_word()
            if phrase:
                phrases.append(phrase); phrase = []

        for raw in abc_text.splitlines():
            line = raw.strip()
            if not line or line.startswith("%") or \
                    re.match(r"^[A-Za-z]:", line):
                continue
            i = 0
            while i < len(line):
                ch = line[i]
                if ch == "%":
                    break
                if ch == "|":
                    if i + 1 < len(line) and line[i+1] == "]":
                        end_phrase(); i += 2
                    else:
                        end_word(); i += 1
                    continue
                if ch in " \t":
                    i += 1; continue
                if ch == "z":
                    i += re.match(r"z\d*(/\d*)?", line[i:]).end(); continue
                m = NOTE_RE.match(line, i)
                if not m or m.end() == i:
                    raise ValueError(f"undecodable ABC glyph {ch!r}")
                token = m.group(0)
                bare = token[:-1] if token.endswith("1") else token
                chair = self.inverse.get(token) or self.inverse.get(bare)
                if chair is None:
                    raise ValueError(
                        f"ABC note {token!r} is not a seated "
                        f"{self.name} chair")
                # expand merged length back to its chairs
                if chair not in self.chairs:
                    d = 3 if chair[:len(chair)//3] * 3 == chair and \
                        len(chair) % 3 == 0 else 2
                    base = chair[:len(chair)//d]
                    word.extend([base] * d)
                else:
                    word.append(chair)
                i = m.end()
            end_phrase()
        end_phrase()
        return phrases

    def chairs_of(self, phrases):
        return [c for p in phrases for w in p for c in w]

    def flat_chairs(self, text):
        """Chair sequence with merged length expanded (roundtrip unit)."""
        out = []
        for tok in self.chairs_of(self.tokenize(text)["phrases"]):
            if tok in self.chairs:
                out.append(tok)
            else:
                d = 3 if len(tok) % 3 == 0 and \
                    tok[:len(tok)//3] * 3 == tok else 2
                out.extend([tok[:len(tok)//d]] * d)
        return out

    def pitch_stream(self, text):
        return "".join(pitch_class(self.chair_note(c)) for c in
                       self.chairs_of(self.tokenize(text)["phrases"]))

    def stats(self, text):
        abc, tok = self.encode(text)
        original = self.flat_chairs(text)
        decoded = self.chairs_of(self.decode(abc))
        return {"arm": self.name, "chairs_seated": len(self.chairs),
                "notes": len(self.chairs_of(tok["phrases"])),
                "chair_tokens": len(original),
                "foreign_counted": dict(sorted(tok["foreign"].items())),
                "foreign_total": sum(tok["foreign"].values()),
                "normalizations": tok["normalizations"],
                "roundtrip_exact_percent":
                    100.0 if original == decoded else 0.0,
                "roundtrip_sequence_identical": original == decoded}


NOTES = "ABCDEFG"
FIFTH = dict(zip(NOTES, "EFGABCD"))


def battery(arm, units):
    """Frozen courts (Aymara pattern): TVD vs pooled-other >=0.10;
    key modal>=20%, quarter agreement>=2/3, tonal>=50%, TVD>=0.05;
    phrase top 8-gram >=3; BUILT iff all three in one unit."""
    streams = [(label, arm.pitch_stream(text)) for label, text in units]
    rows, built = [], []
    for idx, (label, s) in enumerate(streams):
        other = collections.Counter()
        for j, (_, s2) in enumerate(streams):
            if j != idx:
                other.update(s2)
        ot = sum(other.values()) or 1
        ref = {L: other.get(L, 0) / ot for L in NOTES}
        c = collections.Counter(s); n = len(s) or 1
        d = sum(abs(c.get(L, 0)/n - ref[L]) for L in NOTES) / 2
        mode, mn = c.most_common(1)[0] if s else ("-", 0)
        share = mn / n
        segs = [s[i*len(s)//4:(i+1)*len(s)//4] for i in range(4)]
        agree = sum(1 for seg in segs if seg and
                    collections.Counter(seg).most_common(1)[0][0] == mode) / 4
        devs = {L: c.get(L, 0)/n - ref[L] for L in NOTES}
        pos = sum(max(0, x) for x in devs.values())
        tonal = (max(0, devs[mode]) + max(0, devs[FIFTH[mode]])) / pos \
            if pos and mode in FIFTH else 0
        key = share >= 0.20 and agree >= 2/3 and tonal >= 0.50 and d >= 0.05
        grams = collections.Counter(s[i:i+8] for i in range(len(s)-7))
        top = grams.most_common(1)[0] if grams else ("", 0)
        phrase, notfreq = top[1] >= 3, d >= 0.10
        if notfreq and key and phrase:
            built.append(label)
        rows.append({"unit": label, "notes": len(s), "tvd": round(d, 4),
                     "not_frequency": notfreq, "key": key, "modal": mode,
                     "modal_pct": round(100*share, 1),
                     "seg_agree_pct": round(100*agree, 1),
                     "tonal_pct": round(100*tonal, 1), "phrase": phrase,
                     "top8": top[0], "top8_n": top[1]})
    pooled = collections.Counter("".join(s for _, s in streams))
    total = sum(pooled.values()) or 1
    return {"arm": arm.name, "instrument": "BUILT",
            "units": len(streams), "notes": sum(pooled.values()),
            "pct": {L: round(100*pooled.get(L, 0)/total, 1)
                    for L in NOTES},
            "max_tvd": max((r["tvd"] for r in rows), default=0),
            "not_frequency_units": sum(r["not_frequency"] for r in rows),
            "key_units": sum(r["key"] for r in rows),
            "phrase_units": sum(r["phrase"] for r in rows),
            "built_units": built,
            "composition_verdict": "BUILT" if built else "UNBUILT",
            "criteria": "TVD>=0.10 + key(modal>=20%,seg>=2/3,tonal>=50%,"
                        "TVD>=0.05) + 8-gram>=3, conjunction in one unit",
            "rows": rows}
# 93 -- Live, Love, and let Love, Live.
