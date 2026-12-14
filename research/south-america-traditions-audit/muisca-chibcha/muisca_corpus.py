#!/usr/bin/env python3
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is the bridge."
# MVISCA_CORPVS.PY — South America Source 6. MECHANISM: seats the PD Lugo
# 1619 OCR (archive.org gramaticaenlalen00lugo, Spanish+Muisca mixed, front-
# matter contamination printed, never hidden) beside a small attested witness
# lexicon (numerals/deities/titles/places in published spellings, variants
# noted). DOCTRINE: extinct corpus limits are the finding, not a defect to
# pad; colonial grapheme chairs are DERIVED, phoneme proposals part (MC-27).
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XIV day of December, Dies Lunae, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
import hashlib, re, unicodedata
from collections import Counter
from pathlib import Path
HERE = Path(__file__).resolve().parent
CORPUS = HERE / "data" / "corpus"
# Colonial grapheme chairs used for Muisca in Lugo-era spelling (DERIVED seat;
# reasoning per chair in TABVLA). y = Lugo's inverse-ipsilon seat for /ɨ/.
CHAIRS = list("abceghimnopqstuvxyz")  # 19 chairs
VOWELS = list("aeiouy")  # y vocalic in this seat (the ɨ chair)
# Agrippa Latin bank (ATTESTED for Latin; on Muisca DERIVED).
AGRIPPA = {"a":1,"b":2,"c":3,"e":5,"g":7,"h":8,"i":9,"m":30,"n":40,"o":50,
           "p":60,"q":70,"s":90,"t":100,"u":200,"v":200,"x":300,"y":400,"z":500}
ORDINAL = {c: i+1 for i, c in enumerate(CHAIRS)}
# Attested witness lexicon: published spellings (Lugo/Humboldt/modern variants
# part at boza/bozha, muyhyca/mhuyca etc. — printed in TABVLA, not smoothed).
WITNESS = """ata boza mica muyhyca hyzca taa cuhupqua suhuza aca hubchihica
gueta quihicha asaqui guebosa bachue bochica chiminigagua chibchacum sue
chia nencatacoa zipa zaque iraca psihipqua hoa bacata hunza sugamuxi
guatavita iguaque muysca cubun muysccubun chocan zocam tunjo muisca
chibcha mosca muyquyta tisquesusa eucaneme tundama somondoco chivor
zipaquira nemocon tausa""".split()
def fold(s):
    s = unicodedata.normalize("NFKD", s).lower()
    return "".join(c for c in s if not unicodedata.combining(c))
def letters(text):
    t = fold(text); out = [c for c in t if c in CHAIRS]
    foreign = Counter(c for c in t if c.isalpha() and c not in CHAIRS)
    return out, foreign
def words(text):
    return re.findall(r"[A-Za-zÀ-ÿ]+", text)
def load_lugo():
    return (CORPUS / "lugo1619.txt").read_text(errors="ignore")
def sha(s): return hashlib.sha256(s.encode()).hexdigest()[:16]
if __name__ == "__main__":
    lugo = load_lugo(); wit = " ".join(WITNESS)
    for name, txt in [("lugo1619", lugo), ("witness-lexicon", wit)]:
        ls, foreign = letters(txt); c = Counter(ls)
        print(name, "chars", len(txt), "sha16", sha(txt), "words", len(words(txt)),
              "chair-letters", len(ls))
        print(" counts", {k: c.get(k, 0) for k in CHAIRS})
        print(" vowels(aeiouy)", sum(c[v] for v in VOWELS),
              round(100*sum(c[v] for v in VOWELS)/max(1, len(ls)), 2), "%")
        print(" foreign", foreign.most_common(12), "foreign-total", sum(foreign.values()))
    # numeral arithmetic court: vigesimal composition recomputed
    print("calendar arithmetic: 20mo x30d =", 20*30, "; 37mo x30d =", 37*30,
          "; 12mo x30d =", 12*30, "; 20x37mo =", 20*37, "mo =", round(20*37*29.53/365.25, 1), "solar yr (synodic)")
    print("399 check: 19x20+19 =", 19*20+19)
# 93 — Live, Love, and let Love, Live.
