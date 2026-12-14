#!/usr/bin/env python3
# 93
# THE SHTUKI SEAT — recomputation instrument
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice).
# Scientific Illuminism: Method of Science, Aim of Religion.
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
#
# MECHANISM: every arithmetic claim in John Daniel's "Full Shtuki" post
# (2026-12-13) recomputed from first principles — polynomial values,
# differences, primality by trial division, prime indices by sieve,
# triangular numbers, Carmichael property, exact fractions.
# DOCTRINE: a claim courts by recomputation or it does not court at all;
# correspondence is never promoted to derivation; flanks print unrounded.
import json
from fractions import Fraction
from math import isqrt, gcd

def f(n): return 128*n*n + 24*n + 1      # upper strand, as posted
def g(n): return 128*n*n + 24*n - 1      # lower strand, as posted

def is_prime(n):
    if n < 2: return False
    for p in range(2, isqrt(n)+1):
        if n % p == 0: return False
    return True

def prime_index(n):
    # sieve to n, return pi(n) if n prime else None
    if n < 2: return None
    sieve = [True]*(n+1); sieve[0:2] = [False, False]
    for i in range(2, isqrt(n)+1):
        if sieve[i]:
            sieve[i*i::i] = [False]*len(sieve[i*i::i])
    return sum(sieve) if sieve[n] else None

def ordinal(word): return sum(ord(c)-64 for c in word.upper() if c.isalpha())

def denunciate(word):
    # Pig Latin calibration transform, house rule
    w = word.lower(); vowels = "aeiou"
    if w[0] in vowels: return w + "way"
    i = 0
    while i < len(w) and w[i] not in vowels: i += 1
    return w[i:] + w[:i] + "ay"

R = {}
# Strand values and the invariant
R["f(-5)"], R["f(-3)"] = f(-5), f(-3)
R["g(-5)"], R["g(-3)"] = g(-5), g(-3)
R["f_diff"] = f(-5) - f(-3)
R["g_diff"] = g(-5) - g(-3)
R["2000_factor"] = [16, 125, 16*125]
# f factorization: (8n+1)(16n+1) = 128n^2+24n+1 — composite for |n|>=1
R["f_factorizes"] = all(f(n) == (8*n+1)*(16*n+1) for n in range(-50, 51))
R["f_prime_values_-20_20"] = [n for n in range(-20, 21) if is_prime(f(n))]
R["g_prime_examples"] = {str(n): [g(n), is_prime(g(n)), prime_index(g(n))]
                         for n in range(-5, 8)}
R["151_index"] = prime_index(151)
R["1223_index"] = prime_index(1223)
# Which n gives 151 / 1223 on g?
R["g_eq_151"] = [n for n in range(-10, 11) if g(n) == 151]
R["g_eq_1223"] = [n for n in range(-10, 11) if g(n) == 1223]
# Ten-prime linear run 199+210n
run = [199 + 210*n for n in range(10)]
R["run_199_210n"] = [[x, is_prime(x)] for x in run]
R["run_center"] = (run[4] + run[5]) / 2
R["1000+144"] = 1000 + 12**2
R["1144_factors"] = [d for d in range(2, 1144) if 1144 % d == 0]
R["f(-1)"] = f(-1)
R["T14"] = 14*15//2
R["1144-105"], R["1144+105"] = 1144-105, 1144+105
R["pair_prime"] = [is_prime(1039), is_prime(1249)]
R["pair_sum"] = 1039 + 1249
R["288"] = 2 * 12**2
R["2000-16"] = 2000 - 4**2
R["64x31"] = 64*31
R["777_identity"] = str(Fraction(777)*(Fraction(4,3)+Fraction(3,4)) + Fraction(1461,4))
R["561_T33"] = 33*34//2
R["561_factors"] = [d for d in range(2, 561) if 561 % d == 0]
# Carmichael: a^560 = 1 mod 561 for all a coprime to 561
R["561_carmichael"] = all(pow(a, 560, 561) == 1
                          for a in range(2, 561) if gcd(a, 561) == 1)
R["31-13"] = 31 - 13
R["13_eq"] = 2*6 + 1
# Fold center claim from image OCR: 1144 = 1000 + 122? (OCR) vs 1000+144 (text)
R["1000+122"] = 1000 + 122
# Weighings, bridge bank; inscriptional dress where Latin-form seats arise
for w in ["SHTUKI", "SHTUKA", "DUODECIMAL", "DVODECIMAL", "PRIME",
          "FULL", "FVLL", "KEPLER", "CARMICHAEL"]:
    R[f"ord_{w}"] = ordinal(w)
for w in ["shtuki", "shtuka", "duodecimal"]:
    R[f"den_{w}"] = denunciate(w)
# V-operator: DVODECIMAL - DUODECIMAL, FVLL - FULL
R["v_operator_duodecimal"] = ordinal("DVODECIMAL") - ordinal("DUODECIMAL")
R["v_operator_full"] = ordinal("FVLL") - ordinal("FULL")

print(json.dumps(R, indent=1))
with open("shtuki-results.json", "w") as fh:
    json.dump(R, fh, indent=1)
# 93 — Live, Love, and let Love, Live.
