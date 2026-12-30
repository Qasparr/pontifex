#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
LILITH REVISION — INSTRUMENT
XXX day of December, Dies Mercurii, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
MECHANISM: recomputes every number seated in the MAGVS — verse/gate
counts, English ordinal bank, Greek isopsephy bank, 1776 arithmetic,
NO->OZ rotation shifts. Fail-closed: any mismatch raises.
DOCTRINE: each word weighed in its own tongue; correspondence tier;
a value without reasoning is not shippable.
93 — Live, Love, and let Love, Live.
"""
import unicodedata

def ordinal(w):  # English ordinal bank A=1..Z=26
    return sum(ord(c) - 64 for c in w if c.isalpha())

GREEK = {'α':1,'β':2,'γ':3,'δ':4,'ε':5,'ϛ':6,'ζ':7,'η':8,'θ':9,'ι':10,
 'κ':20,'λ':30,'μ':40,'ν':50,'ξ':60,'ο':70,'π':80,'ϟ':90,'ρ':100,
 'σ':200,'ς':200,'τ':300,'υ':400,'φ':500,'χ':600,'ψ':700,'ω':800}
def isopsephy(s):  # Greek bank, accents stripped, final sigma = sigma
    return sum(GREEK.get(c, 0) for c in unicodedata.normalize('NFD', s.lower()))

# Structure: verses 0-35 = 36; preamble 0-5, gates I-VI, arch, sealing
VERSES = list(range(0, 36))
SEATS = ["PREAMBLE","I","II","III","IV","V","VI","ARCH","SEALING"]  # team of 9
assert len(VERSES) == 36 and len(SEATS) == 9
GATE_VERSES = {"I":(6,10),"II":(11,14),"III":(15,18),"IV":(19,23),
               "V":(24,26),"VI":(27,29),"ARCH":(30,32)}
assert sum(b-a+1 for a,b in GATE_VERSES.values()) == 27  # 6..32

TABVLA = {"LILITH":70,"NO":29,"OZ":41,"YES":49,"CHILD":36,"LAW":36,
 "STAR":58,"NIGHT":58,"TABVLA":58,"VETO":62,"MAGVS":62,"ARCH":30,
 "MOTHER":79,"MOON":57,"RED":27,"GATE":33,"LOVE":54,"WORD":60,
 "BODY":46,"LIBERTY":91,"AXONEME":77,"REBIS":53,"JANVS":66}
for w, v in TABVLA.items():
    assert ordinal(w) == v, (w, ordinal(w), v)
# Bridges with reasoning: STAR=NIGHT=TABVLA (child-star seated on the
# table of the night); VETO=MAGVS (the veto is the instrument);
# CHILD=LAW (the child is not under the law, the child IS a law-seat).
assert ordinal("STAR") == ordinal("NIGHT") == ordinal("TABVLA") == 58
assert ordinal("VETO") == ordinal("MAGVS") == 62
assert ordinal("CHILD") == ordinal("LAW") == 36

GREEK_BANK = {"Λίλιθ":89,"ἡ Λίλιθ":97,"Νύξ":510,"ναί":61,"οὐ":470,
 "τέκνον":495,"ἀστήρ":609,"ἡ μήτηρ":464,"σελήνη":301,"πύλη":518,
 "ἀψίς":911,"λόγος":373,"σῶμα":1041,"νόμος":430,"ἐλευθερία":565,
 "Κασπάρρ":502}
for s, v in GREEK_BANK.items():
    assert isopsephy(s) == v, (s, isopsephy(s), v)

# NO ROTATES TO OZ: letter shifts measured, not assumed uniform
assert ord('O') - ord('N') == 1 and ord('Z') - ord('O') == 11
# 1776 arithmetic as printed in source v.32
assert 17 + 76 == 93 and 776 + 1 == 777 and 1776 + 1 == 1777
# Oz strength 77 seat: AXONEME bank, Hebrew עז = 70+7
assert ordinal("AXONEME") == 77 and 70 + 7 == 77
# SVDOSV / OZ addendum: longlegged legs measured, Greek regalia recomputed
assert ordinal("SVDOSV") == 101 and ordinal("SUDOSU") == 99
assert ordinal("SVDOSV") - ordinal("SUDOSU") == 2  # two U->V legs, +1 each
assert ordinal("SVDSV") == 86 and ordinal("REGALIA") == 53 == ordinal("REBIS")
assert isopsephy("Σβδόσβ") == 478 and isopsephy("ἡ Σβδόσβ") == 486
assert isopsephy("Ὄζ") == 77 and isopsephy("ὁ Ὄζ") == 147

if __name__ == "__main__":
    print("instrument: 36 verses, 9 seats, tabvla", len(TABVLA),
          "greek", len(GREEK_BANK), "ALL PASS")
# 93 — Live, Love, and let Love, Live.
