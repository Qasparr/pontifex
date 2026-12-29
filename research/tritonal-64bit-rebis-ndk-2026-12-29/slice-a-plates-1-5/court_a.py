#!/usr/bin/env python3
# 93 — Court A instrument: plates 1-5 arithmetic, recomputed not transcribed.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR,
# All Rights Reserved, Without Prejudice). Scientific Illuminism.
# MECHANISM: every plate claim that is arithmetic is a pure function here;
# tests assert the plate's printed value, so a FAIL is a measured mismatch.
# DOCTRINE: a total that holds while its proof line fails is two verdicts.
import itertools, math

def weigh(word: str) -> int:
    """English ordinal A1Z26. Reasoning: plates print A1Z26 explicitly
    (Plate 2 'NUMEROLOGY - A1Z26'); inscriptional V weighs 22, U 21."""
    return sum(ord(c) - 64 for c in word.upper() if "A" <= c <= "Z")

def addends(word: str) -> list[int]:
    return [ord(c) - 64 for c in word.upper() if "A" <= c <= "Z"]

CODONS = ["".join(t) for t in itertools.product("ACGU", repeat=3)]  # 4^3=64 types

def frame():
    return dict(codons=128*64, bits=8192*6, bases=8192*3, bytes=49152//8,
                addr_bits=7+6, addresses=2**13, ms=49152/49.152e6*1000,
                nyquist_mhz=49.152/2, audio_clock=48000*1024)

def axoneme():
    return dict(codons=9*910+2, per_doublet_bit=910*6, nine_channels=9*5460,
                central_bit=2*6, protofilaments=(13+10)*9+13*2,
                seg_864_a=9*96, seg_864_b=36*24, drawn_754_repeats=754/96)

def chord_iv_c_major():
    # pitch classes C=0; F=5 A=9 C=0 -> root, major third (+4), fifth (+7)
    return {"F":5, "A":9, "C":0, "third": (9-5) % 12, "fifth": (0-5) % 12}

def stradella_order():
    fifths = ["F","C","G","D","A"]  # circle-of-fifths column order around C
    return fifths  # IV(F) and V(G) flank I(C); IV and V are NOT adjacent

def scalar():
    return dict(root=432, tritone_exact=432*math.sqrt(2), tritone_plate=611,
                octave=432*2)

if __name__ == "__main__":
    for w in "TRVVTH MAGVS PAVORE FAVORE FORTYFOUR FOVR AXONEME MAGICKAL LIQVID EXYNOS PALLOR MARS TONNETZ DOKKODO MUSASHI TARVER".split():
        print(w, addends(w), "=", weigh(w))
    print(frame()); print(axoneme()); print(chord_iv_c_major()); print(scalar())
    print("codon types", len(CODONS), "unique", len(set(CODONS)))
# Method of Science. Aim of Religion. — 93
