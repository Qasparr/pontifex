#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93

    "Method of Science, Aim of Religion."

ARABIC NATIVE ARM -- phonology-native ABC for the Arabic-scriptures seats
========================================================================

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

Scientific Illuminism: every assignment carries its reasoning inline.
Seats served: Quran, Hadith (Bukhari Arabic), Arabic Bible (Van Dyck),
Shams al-Ma'arif (OCR layer, scope printed), Suhuf attestation
micro-corpus; and the Picatrix Ghaya seat as INSTRUMENT ONLY -- its
Arabic corpus stands NOT-SEATED (Ritter text not reached), so no
battery runs there. ORDER mod-7 / VALUE abjad arms of the audit are
not phonology-native: abjad order/value is number, not articulation.

THE MAP (place -> pitch class, manner -> accidental/register,
emphasis & pharyngeal depth -> register depth, length -> duration)
-------------------------------------------------------------------
STOPS, place front-to-back C-D-E-F-G: ba C (bilabial), ta D
  (dental), jiim E (palatal affricate dZ; dialectal g printed as
  parting, chair unchanged), kaaf F (velar), qaaf G (uvular).
  Voiced partners rise a register (voice lifts the seat): daal d.
  Emphatic taa is sharpened AND sunk: ^D, -- pharyngealization is
  a second, deeper constriction, so the note drops below plain ta.
  Hamza (glottal stop) ^G: back of the back, sharpened closure.
FRICATIVES sharpened (^ = frication noise), register by voicing/
  emphasis: faa ^C, thaa ^D, (dental low), dhaal ^d (voiced high),
  siin ^E, zaay ^e, shiin ^F, khaa ^g (uvular voiceless high),
  ghayn _g (voiced uvular flattens toward voice), haa ^A
  (glottal breath), Haa ^B, (pharyngeal voiceless, sunk), cayn _B,
  (voiced pharyngeal, flattened and sunk -- never folded to hamza
  or haa). Emphatics sunk a register under their plain partners:
  saad ^E, (under siin ^E), daad ^e, (under zaay's band, voiced),
  zaa ^d, (under dhaal ^d). Emphasis is depth, sounded as depth.
NASALS class A: miim A, (bilabial low), nuun A (alveolar).
LIQUIDS class B: laam B, raa b (trill, vibrant high seat).
GLIDES flattened toward their vowels, held (duration 2) because
  waaw/yaa are the long-vowel matres as well as w/j: waaw _B,2
  (leans to uu), yaa _a2 (leans to ii). The dual seat is the
  orthography's own; it is printed, never disambiguated by fiat.
VOWEL ANCHORS sub-register (,,), the drone under the consonants:
  fatha A,, (a), damma B,, (u), kasra C,, (i) -- traversal
  a-u-i climbs A-B-C as in the Aymara arm. Long seats duration 2:
  alif A,,2 (aa), dagger alif ^A,,2 (aa written superscript --
  sharpened seat for the raised glyph), alif maksura _A,,2 (aa
  bent to yaa-shape, flattened), alif madda A,,4 (hamza+aa held
  four), wasla A,,3? NO -- wasla is connective, duration 1 seat
  distinguished by natural sign: =A,, (elidable alif, marked).
  Small waaw _B,,2 / small yaa _a,2 (Quranic superscript matres,
  sunk a register under full waaw/yaa), maddah sign A,,3 (madd =
  prolongation beyond long, duration 3), hamza-above sign ^G,,
  (hamza written as sign, sunk under full hamza).
TANWIN lifts the anchor to the nasal register: fathatan =A,
  (an), dammatan =B, (un), kasratan =C, (in) -- vowel + nuun
  sounded in the register nuun owns. Sukun =G,, (closure/silence
  seat, low). Teh marbuta _D (t in construct, h in pause --
  flattened dental, the pausal lean printed). Hamza carriers
  inflect hamza's seat by carrier place: 'alif-above ^g,
  'alif-below _G, waaw-carrier _G,, yaa-carrier _F, -- carrier
  is a chair distinction, never folded to bare hamza.
SHADDA = duration 2 on its consonant (gemination IS length):
  chair ba+shadda sounds C2, distinct from C and from C C.
  Never folded. Tatweel =C,, (graphic elongation held seat,
  counted as sounded chair, never dropped).
QURANIC RECITATION MARKS each seated distinct (small high/low
  seen/meem/noon/yeh, rounded zeros, stops): register = height
  of the mark on the page, accidental = its family. They sound
  in the stream because the corpus seats them; dropping them
  would be folding by silence.
Foreign glyphs (Persian letters in OCR, digits, Latin) counted
and reported, never sounded as Arabic chairs.

Inputs: vocalized or unvocalized Arabic UTF-8 (absence of harakat
is the text's own; no vowel is invented). Processes: longest-match
chairs (base+shadda one chair). Outputs: ABC, chairs, stats.
Tolerances: roundtrip exact 100.0%; uniqueness asserted in tests.

93 -- Live, Love, and let Love, Live.
"""
from __future__ import annotations

import engine

# chair: (note, phonology, reasoning) -- reasoning rides with assignment.
CHAIR_INFO = {
    # Vowel anchors: a-u-i traversal A-B-C, sub-register drone.
    "َ": ("A,,", "/a/ fatha", "open anchor, lowest seat"),
    "ُ": ("B,,", "/u/ damma", "back-close anchor"),
    "ِ": ("C,,", "/i/ kasra", "front-close anchor"),
    "ا": ("A,,2", "/a:/ alif", "long a, duration 2, never folded"),
    "ٰ": ("^A,,2", "/a:/ dagger alif", "superscript long a, sharpened seat"),
    "ى": ("_A,,2", "/a:/ alif maksura", "bent long a, flattened seat"),
    "آ": ("A,,4", "/ʔa:/ alif madda", "hamza+long a held four"),
    "ٱ": ("=A,,", "wasla", "connective/elidable alif, natural-marked"),
    "ً": ("=A,", "/an/ fathatan", "tanwin lifts anchor to nasal register"),
    "ٌ": ("=B,", "/un/ dammatan", "tanwin on u anchor"),
    "ٍ": ("=C,", "/in/ kasratan", "tanwin on i anchor"),
    "ْ": ("=G,,", "sukun", "closure/silence seat, low"),
    "ٓ": ("A,,3", "maddah sign", "madd prolongation, duration 3"),
    "ٔ": ("^G,,", "hamza above (sign)", "sign-hamza sunk under full hamza"),
    # Stops: place C-D-E-F-G front to back; voiced rises; emphatic sinks+sharp.
    "ب": ("C", "/b/ ba", "bilabial stop, front place C"),
    "ت": ("D", "/t/ ta", "dental stop D"),
    "د": ("d", "/d/ dal", "voiced dental rises a register"),
    "ج": ("E", "/dʒ/ jim", "palatal affricate E (dialectal g parting printed)"),
    "ك": ("F", "/k/ kaf", "velar stop F"),
    "ق": ("G", "/q/ qaf", "uvular stop G, back of mouth"),
    "ط": ("^D,", "/tˤ/ ta emphatic", "emphatic: sharpened and sunk under ta"),
    "ء": ("^G", "/ʔ/ hamza", "glottal closure, sharpened back seat"),
    "أ": ("^G'", "/ʔ/ hamza on alif above", "carrier inflects hamza seat high"),
    "إ": ("_G", "/ʔ/ hamza on alif below", "below-carrier flattens hamza"),
    "ؤ": ("_G,", "/ʔ/ hamza on waw", "waw carrier, sunk flattened"),
    "ئ": ("_F,", "/ʔ/ hamza on ya", "ya carrier pulls seat palatal F"),
    "ة": ("_D", "/t~h/ teh marbuta", "pausal lean, flattened dental"),
    # Fricatives sharpened; emphatics sunk under plain partners.
    "ف": ("^C", "/f/ fa", "labiodental fricative sharpened C"),
    "ث": ("^D", "/θ/ tha", "dental fricative; register parts it from emphatic ta ^D,"),
    "ذ": ("^d", "/ð/ dhal", "voiced dental fricative rises"),
    "س": ("^E", "/s/ sin", "alveolar fricative E"),
    "ز": ("^e", "/z/ zay", "voiced alveolar rises"),
    "ش": ("^F", "/ʃ/ shin", "postalveolar fricative F"),
    "خ": ("^g", "/x/ kha", "uvular voiceless fricative high"),
    "غ": ("_g", "/ɣ/ ghayn", "voiced uvular flattens toward voice"),
    "ه": ("^A", "/h/ ha", "glottal breath above tone"),
    "ح": ("^B,", "/ħ/ ha pharyngeal", "pharyngeal voiceless, sunk -- never folded"),
    "ع": ("_B,", "/ʕ/ ayn", "voiced pharyngeal, flattened and sunk"),
    "ص": ("^E,", "/sˤ/ sad emphatic", "emphatic sunk under sin"),
    "ض": ("^e,", "/dˤ/ dad emphatic", "voiced emphatic sunk under zay band"),
    "ظ": ("^d,", "/ðˤ/ za emphatic", "emphatic sunk under dhal"),
    # Nasals A, liquids B, glides flattened+held (matres dual seat).
    "م": ("A,", "/m/ mim", "bilabial nasal low A"),
    "ن": ("A", "/n/ nun", "alveolar nasal A"),
    "ل": ("B", "/l/ lam", "lateral liquid B"),
    "ر": ("b", "/r/ ra", "trill vibrant high B"),
    "و": ("_B2", "/w~u:/ waw", "glide/mater dual seat, held, leans to u"),
    "ي": ("_a2", "/j~i:/ ya", "glide/mater dual seat, held, leans to i"),
    "ۥ": ("_B,,2", "small waw", "superscript mater sunk under waw"),
    "ۦ": ("_a,2", "small ya", "superscript mater sunk under ya"),
    "ـ": ("=C,,", "tatweel", "graphic elongation, held seat, not dropped"),
    # Quranic recitation marks: register = page height, family accidental.
    "۟": ("=G,", "small high rounded zero", "high zero seat"),
    "۠": ("=G", "small high upright zero", "upright zero, mid seat"),
    "ۢ": ("^A'", "small high mim", "nasal mark high above"),
    "ۭ": ("^A,,", "small low mim", "nasal mark low"),
    "ۧ": ("_a'", "small high ya", "ya mark high"),
    "ۜ": ("^E'", "small high sin", "sin mark high"),
    "ۣ": ("^E,,", "small low sin", "sin mark low"),
    "۪": ("=D,,", "empty centre low stop", "low stop mark"),
    "۫": ("=D'", "empty centre high stop", "high stop mark"),
    "ۨ": ("^a'", "small high nun", "nun mark high"),
    "۬": ("=E,,", "rounded high stop filled", "filled stop mark low seat"),
    "ّ": ("=A,,,", "shadda standalone", "orphan shadda (OCR) seated, not dropped"),
}

SHADDA = "ّ"


def _double(note):
    # MECHANISM: shadda/gemination doubles duration. DOCTRINE: length
    # is time; a geminate is the same seat held twice as long.
    import re
    m = re.search(r"(\d+)$", note)
    if m:
        return note[:m.start()] + str(int(m.group(1)) * 2)
    return note + "2"


# Generated chairs: every base letter + shadda (geminate), reasoning
# inherited from base + duration law above. Vowel signs take no shadda.
_BASES = [c for c in "بتدجكقطءأإؤئةفثذسزشخغهحصضظم نلروي".replace(" ","")]
for _b in _BASES:
    _note, _phon, _why = CHAIR_INFO[_b]
    CHAIR_INFO[_b + SHADDA] = (_double(_note), _phon + " geminate",
                              "shadda: " + _why + "; duration doubled")

CHAIR_TO_NOTE = {c: v[0] for c, v in CHAIR_INFO.items()}


def tokenize(text):
    # MECHANISM: Tanzil/Bukhari order vowel-before-shadda (lam+fatha+
    # shadda); canonical chair order is base+shadda, then vowel.
    # Reordering is declared and counted -- gemination must sound on
    # its consonant (duration 2), never as an orphan mark.
    import re as _re
    marks = "ًٌٍَُِْٰٓٔ"
    text2, n = _re.subn(r"([^\s])((?:[" + marks + r"])+)(ّ)",
                        r"\1\3\2", text)
    tok = engine.tokenize_generic(text2, CHAIR_TO_NOTE.keys(), nfc=False)
    tok["normalizations"] += n
    return tok
