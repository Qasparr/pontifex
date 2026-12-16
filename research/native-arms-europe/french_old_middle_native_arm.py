#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge."
# FRENCH_OLD_MIDDLE_NATIVE_ARM.PY — phonology-native ABC arm for Old/Middle French.
# MECHANISM: pitch = place of articulation (consonants C labial,
# D alveolar/dental, E palatal/postalveolar, F velar, G glottal/
# uvular) or vowel height/backness; register = sonority (vowels
# upper/lowercase, sonorants middle/capital, obstruents low/
# capital+comma); accidental = voicing/aspiration/rounding/
# nasalization; duration = manner and phonemic length. Every
# chair seated incl. chairs prior VALUE arms dropped; length/
# tone/nasalization never folded where phonemic. Nasal vowels seated contextually; ch/j/z stratum partings printed.
# DOCTRINE: mapping CONSTRUCTED (desk proposal under Founder
# order 2026-12-16 "Build them until its finished or you can't"),
# inventory ATTESTED, counts DERIVED. ORDER (chairs dealt mod 7)
# and VALUE (foreign bank) are not native — Aymara pattern,
# ~/workspace/pontifex/research/aymara-native-arm/COURT.md.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XVI day of December, Dies Mercurii, Sol in Sagittarius,
# Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# Wells: Who founder order; What Old/Middle French native arm; Where Europe
# leg; When XVI Dec 2026; Why UNBUILT native seat; How articulation
# axes onto ABC pitch/register/accidental/duration.
# Inputs seated lawful corpus words. Processes tokenize to chairs,
# encode ABC, decode exact. Outputs notes/ABC. Tolerances:
# injective map, roundtrip exact, foreign counted apart.
# =====================================================================

TONGUE = 'Old/Middle French'
GREEK = False
SOFT = True
FRENCH = True
ITALIAN = False
GEMINATE = False
NASALS = {'ein', 'in', 'on', 'un', 'en', 'oin', 'ain', 'an'}

import collections, re, unicodedata
from fractions import Fraction

# MECHANISM: chair table — grapheme, IPA, pitch, register(u/m/l),
# accidental, duration, reasoning inline per assignment (777 law).
CHAIRS = [('a', 'a', 'A', 'u', '', '', 'vowel a: upper register (sonority nucleus), pitch A by height/backness'), ('à', 'a', 'A', 'u', '_', '', 'vowel a: upper register (sonority nucleus), pitch A by height/backness'), ('â', 'ɑ', 'A', 'u', '^', '', 'back a â: sharp = backing'), ('e', 'ə~e', 'D', 'u', '_', '', 'e mute/schwa seat flat vs é'), ('é', 'e', 'D', 'u', '', '', 'vowel e: upper register (sonority nucleus), pitch D by height/backness'), ('è', 'ɛ', 'B', 'u', '', '', 'vowel ɛ: upper register (sonority nucleus), pitch B by height/backness'), ('ê', 'ɛ', 'B', 'u', '^', '', 'vowel ɛ: upper register (sonority nucleus), pitch B by height/backness'), ('ë', 'ɛ', 'B', 'u', '^^', '', 'diaeresis ë hiatus seat'), ('i', 'i', 'E', 'u', '', '', 'vowel i: upper register (sonority nucleus), pitch E by height/backness'), ('ï', 'i', 'E', 'u', '_', '', 'diaeresis ï hiatus'), ('î', 'i', 'E', 'u', '^', '', 'vowel i: upper register (sonority nucleus), pitch E by height/backness'), ('o', 'o~ɔ', 'F', 'u', '', '', 'vowel o~ɔ: upper register (sonority nucleus), pitch F by height/backness'), ('ô', 'o', 'F', 'u', '^', '', 'vowel o: upper register (sonority nucleus), pitch F by height/backness'), ('u', 'y', 'E', 'u', '^^', '', 'French u = /y/ front rounded: double-sharp seat, pitch E front — not back u'), ('ù', 'y', 'E', 'u', '__', '', 'vowel y: upper register (sonority nucleus), pitch E by height/backness'), ('ü', 'y', 'E', 'u', '^^', '2', 'ü foreign/diaeresis seat duration 2'), ('y', 'i~j', 'E', 'u', '^', '3/2', 'y chair duration seat vs î'), ('œ', 'œ', 'D', 'u', '^', '', 'œ front rounded mid'), ('ou', 'u', 'G', 'u', '', '', 'ou = /u/ back: pitch G, the true back-u chair'), ('oi', 'wa~wɛ', 'A', 'u', '^', '2', 'oi diphthong (OF /oi/ > /wɛ/): duration 2, stratum parting printed'), ('ai', 'ɛ', 'B', 'u', '', '2', 'ai = /ɛ/ duration seat vs è'), ('ei', 'ɛ', 'B', 'u', '^', '2', 'vowel ɛ: upper register (sonority nucleus), pitch B by height/backness'), ('au', 'o', 'F', 'u', '', '2', 'au = /o/'), ('eau', 'o', 'F', 'u', '^', '2', 'eau = /o/ seat distinct'), ('eu', 'ø', 'D', 'u', '^^', '', 'eu = /ø/'), ('an', 'ɑ̃', 'A', 'u', '_', '2', 'nasal vowel /ɑ̃/: flat = nasalization, duration 2; seated only before consonant/end, never before vowel'), ('en', 'ɑ̃', 'B', 'u', '_', '2', 'en nasal seat distinct from an'), ('in', 'ɛ̃', 'E', 'u', '_', '2', 'vowel ɛ̃: upper register (sonority nucleus), pitch E by height/backness'), ('on', 'ɔ̃', 'F', 'u', '_', '2', 'vowel ɔ̃: upper register (sonority nucleus), pitch F by height/backness'), ('un', 'œ̃', 'D', 'u', '^^', '2', 'un = /œ̃/ (later merged toward /ɛ̃/, parting printed)'), ('ain', 'ɛ̃', 'B', 'u', '__', '2', 'vowel ɛ̃: upper register (sonority nucleus), pitch B by height/backness'), ('ein', 'ɛ̃', 'B', 'u', '^^', '2', 'vowel ɛ̃: upper register (sonority nucleus), pitch B by height/backness'), ('oin', 'wɛ̃', 'G', 'u', '_', '2', 'vowel wɛ̃: upper register (sonority nucleus), pitch G by height/backness'), ('p', 'p', 'C', 'l', '', '', 'obstruent p: low register, pitch C by place; accidental marks voicing/aspiration, duration manner'), ('b', 'b', 'C', 'l', '^', '', 'obstruent b: low register, pitch C by place; accidental marks voicing/aspiration, duration manner'), ('t', 't', 'D', 'l', '', '', 'obstruent t: low register, pitch D by place; accidental marks voicing/aspiration, duration manner'), ('d', 'd', 'D', 'l', '^', '', 'obstruent d: low register, pitch D by place; accidental marks voicing/aspiration, duration manner'), ('c', 'k', 'F', 'l', '', '', 'hard c'), ('c+', 's', 'D', 'l', '^^', '2', 'soft c /s/ before e/i/y seat'), ('ç', 's', 'D', 'l', '_', '2', 'ç = /s/ flat seat'), ('qu', 'k', 'F', 'l', '^^', '', 'qu = /k/ seat'), ('g', 'ɡ', 'F', 'l', '^', '', 'obstruent ɡ: low register, pitch F by place; accidental marks voicing/aspiration, duration manner'), ('g+', 'ʒ~dʒ', 'E', 'l', '^^', '3/2', 'soft g: OF /dʒ/ > MF /ʒ/, stratum parting printed'), ('k', 'k', 'F', 'l', '', '/2', 'foreign k'), ('f', 'f', 'C', 'l', '', '2', 'obstruent f: low register, pitch C by place; accidental marks voicing/aspiration, duration manner'), ('v', 'v', 'C', 'l', '^', '2', 'obstruent v: low register, pitch C by place; accidental marks voicing/aspiration, duration manner'), ('s', 's', 'D', 'l', '', '2', 'obstruent s: low register, pitch D by place; accidental marks voicing/aspiration, duration manner'), ('z', 'z~ts', 'D', 'l', '^', '2', 'z: OF /ts/ > /z/, parting printed'), ('ch', 'tʃ~ʃ', 'E', 'l', '', '3/2', 'ch: Roland /tʃ/, Villon /ʃ/ — one chair, stratum parting printed, affricate duration'), ('j', 'ʒ~dʒ', 'E', 'l', '^', '3/2', 'obstruent ʒ~dʒ: low register, pitch E by place; accidental marks voicing/aspiration, duration manner'), ('h', 'h~∅', 'G', 'l', '', '/2', 'h aspirate/mute orthographic chair'), ('x', 'ks~s', 'F', 'l', '_', '2', 'obstruent ks~s: low register, pitch F by place; accidental marks voicing/aspiration, duration manner'), ('w', 'w', 'C', 'l', '^', '/2', "foreign w chair — VALUE's 18 dropped notes restored"), ('q', 'k', 'F', 'l', '=', '', 'bare q seat'), ('m', 'm', 'C', 'm', '', '2', 'sonorant m: middle register, pitch C by place'), ('n', 'n', 'D', 'm', '', '2', 'sonorant n: middle register, pitch D by place'), ('gn', 'ɲ', 'E', 'm', '', '2', 'palatal nasal gn'), ('l', 'l', 'D', 'm', '', '1', 'sonorant l: middle register, pitch D by place'), ('r', 'r', 'D', 'm', '', '3/2', 'r trill in OF/MF seat')]
CHAIR_TO_NOTE = {}
NOTE_TO_CHAIR = {}
def _dur(s):
    return Fraction(1,2) if s=="/2" else Fraction(s) if s else Fraction(1)
def _fmt(fr):
    if fr == 1: return ""
    if fr.denominator == 1: return str(fr.numerator)
    return f"{fr.numerator}/{fr.denominator}" if fr.numerator != 1 else "/2"
for _g,_ipa,_p,_r,_a,_d,_why in CHAIRS:
    _note = _a + (_p.lower() if _r=="u" else _p + ("," if _r=="l" else "")) + _d
    CHAIR_TO_NOTE[_g] = _note
    NOTE_TO_CHAIR[(_p,_r,_a,_dur(_d))] = _g
assert len(NOTE_TO_CHAIR) == len(CHAIRS), "collision: arm not invertible"
GRAPHEMES = sorted((c[0] for c in CHAIRS if "+" not in c[0] and c[0] != "h" or not GREEK),
                   key=len, reverse=True)
ACCENT_DECOR = {"acute":"!accent!","grave":"!marcato!","circ":"!tenuto!","long":"!tenuto!","smooth":"!breath!"}
DECOR_ACCENT = {"!accent!":"acute","!marcato!":"grave","!tenuto!":"circ","!breath!":"smooth"}

def _note(chair, mult=Fraction(1), accent=""):
    g,ipa,p,r,a,d,why = next(c for c in CHAIRS if c[0]==chair)
    return "".join(ACCENT_DECOR.get(x,"") for x in accent.split("+") if x) + a + (p.lower() if r=="u" else p+("," if r=="l" else "")) + _fmt(_dur(d)*mult)

def tokenize_word(word):
    """MECHANISM: word -> [(chair, duration_multiplier, accent)],
    foreign Counter. Longest-match digraphs; context rules per
    tongue flags; nothing native dropped, foreign counted apart."""
    foreign = collections.Counter(); toks = []
    if GREEK:
        return _tokenize_greek(word)
    w = unicodedata.normalize("NFC", word.lower())
    i = 0
    while i < len(w):
        ch = w[i]
        if unicodedata.combining(ch):
            if ch == "\u0304" and toks:  # macron: length sounded x2
                c,m,a = toks[-1]; toks[-1] = (c, m*2, a)
            i += 1; continue
        rest = w[i:]
        # DOCTRINE context seats: soft c/g/sc (Italian/French)
        if SOFT and rest[:2] == "sc" and len(rest)>2 and rest[2] in "ei" and "sc+" in CHAIR_TO_NOTE:
            toks.append(("sc+",Fraction(1),"")); i+=2; continue
        if SOFT and ch in "cg" and len(rest)>1 and rest[1] in "ei" + ("y" if FRENCH else "") and ch+"+" in CHAIR_TO_NOTE:
            toks.append((ch+"+",Fraction(1),"")); i+=1; continue
        matched = None
        for g in GRAPHEMES:
            if rest.startswith(g):
                if FRENCH and g in NASALS:
                    nxt = rest[len(g):len(g)+1]
                    if nxt and (nxt in "aeiouyàâéèêëîïôùûüœ" or nxt == g[-1]):
                        continue  # oral vowel + nasal consonant, not nasal chair
                if ITALIAN and g in ("ch","gh") and not (len(rest)>2 and rest[2] in "ei"):
                    continue
                matched = g; break
        if matched is None:
            if ch.isalpha(): foreign[ch] += 1
            i += 1; continue
        i += len(matched)
        mult = Fraction(1)
        # DOCTRINE: Italian gemination is phonemic length — double
        # consonant sounds at double duration, decode restores both.
        accent = ""
        if GEMINATE and len(matched)==1 and matched not in "aeiouàèéìòùh" and i < len(w) and w[i]==matched:
            accent = "long"; i += 1  # tenuto = geminate length seat
        toks.append((matched, mult, accent))
    return toks, foreign

def _tokenize_greek(word):
    # MECHANISM: NFD; rough breathing -> h chair, accent -> decoration
    # (pitch accent never folded), diaeresis breaks diphthong,
    # iota subscript -> iota chair at half duration.
    foreign = collections.Counter(); toks = []
    w = unicodedata.normalize("NFD", word.lower()).replace("ς","σ")
    bases = []  # (letter, marks)
    for ch in w:
        if unicodedata.combining(ch):
            if bases: bases[-1][1].append(ch)
        elif ch.isalpha() and ch != "ʼ": bases.append([ch,[]])  # elision mark: punctuation seat, counted in code not sounded
    i = 0
    while i < len(bases):
        letter, marks = bases[i]
        if "\u0314" in marks and "h" in CHAIR_TO_NOTE:
            toks.append(("h",Fraction(1),""))
        _parts = [x for x,mk in (("smooth","\u0313"),("acute","\u0301"),("grave","\u0300"),("circ","\u0342")) if mk in marks]
        accent = "+".join(_parts)
        chair = None
        if i+1 < len(bases) and "\u0308" not in bases[i+1][1]:
            pair = letter + bases[i+1][0]
            if pair in CHAIR_TO_NOTE and not bases[i+1][1]:
                chair = pair; i += 1
        if chair is None:
            chair = letter if letter in CHAIR_TO_NOTE else None
        if chair is None:
            foreign[letter] += 1
        else:
            toks.append((chair, Fraction(1), accent))
            if "\u0345" in marks:
                toks.append(("ι",Fraction(1,2),""))
        i += 1
    return toks, foreign

def encode_word(word):
    toks, foreign = tokenize_word(word)
    return [_note(c,m,a) for c,m,a in toks], foreign

def encode_words(words):
    notes, foreign = [], collections.Counter()
    for w in words:
        n,f = encode_word(w); notes += n; foreign.update(f)
    return notes, foreign

def pitch_class(note):
    return re.search(r"[A-Ga-g]", re.sub(r"!\w+!", "", note)).group(0).upper()  # decorations stripped: !accent! is not pitch A

_NOTE_RE = re.compile(r"((?:!\w+!)*)(\^\^|__|[_^=])?([A-Ga-g])(,*)(\d+(?:/\d+)?|/\d+)?")
def decode_notes(notes):
    """MECHANISM: ABC notes -> grapheme string; exact inverse."""
    out = []
    for _idx, note in enumerate(notes):
        m = _NOTE_RE.fullmatch(note); assert m, note
        decor, acc, letter, commas, dur = m.groups()
        reg = "u" if letter.islower() else ("l" if commas else "m")
        nd = Fraction(dur) if dur and not dur.startswith("/") else Fraction(1,int(dur[1:])) if dur else Fraction(1)
        exact = NOTE_TO_CHAIR.get((letter.upper(),reg,acc or "",nd))
        base = (exact, Fraction(1)) if exact else None
        if base is None:
            for (p,r,a,d),g in NOTE_TO_CHAIR.items():
                if (p,r,a) == (letter.upper(),reg,acc or "") and nd/d in (Fraction(2),Fraction(1,2)):
                    base = (g, nd/d); break
        assert base, note
        g, ratio = base
        if GREEK and g=="ι" and ratio==Fraction(1,2):
            out.append("\u0345"); continue
        if decor == "!tenuto!" and not GREEK:
            g = g+g if GEMINATE and len(g)==1 and g not in "aeiouàèéìòù" else g + "̄"
            decor = None
        if decor:
            for _d in re.findall(r"!\w+!", decor):
                acc_ch = {"acute":"\u0301","grave":"\u0300","circ":"\u0342","smooth":"\u0313"}[DECOR_ACCENT[_d]]
                g = unicodedata.normalize("NFC", g + acc_ch)
        if GREEK and g=="σ" and _idx==len(notes)-1: g="ς"  # final sigma glyph seat
        out.append(g.replace("+",""))
    return "".join(out)

def render_abc(title, words, max_words=60):
    # MECHANISM: bar per word, K:C no imposed accidentals, L:1/8.
    bars, foreign = [], collections.Counter()
    for w in words[:max_words]:
        n,f = encode_word(w); foreign.update(f)
        if n: bars.append(" ".join(n))
    head = [f"X:1", f"T:{title} -- {TONGUE} native arm",
            "C:Johnathan 'Qasparr' Monroe -ARR (native arm, XVI Dec 2026)",
            "M:none","L:1/8",
            f"N:CONSTRUCTED mapping; pitch=place/quality register=sonority accidental=voicing/aspiration/rounding/nasal duration=manner/length; foreign counted not sounded: {dict(foreign)}",
            "K:C"]
    lines, cur = [], ""
    for b in bars:
        if len(cur)+len(b) > 110: lines.append(cur+"|"); cur=""
        cur += b+" | "
    if cur: lines.append(cur+"|]")
    return "\n".join(head+lines)+"\n"
# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
