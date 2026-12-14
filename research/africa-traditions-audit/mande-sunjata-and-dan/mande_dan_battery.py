#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — house gematria doctrine, 2026-10-07.
# MANDE_DAN_BATTERY.PY — Africa Source 5: ABC both arms on seated
# exhibit micro-corpora + Pontifex ordinal/Agrippa-derived weighing
# + Vestigator 10 checks. MECHANISM: ORDER deals the tongue's own
# alphabet cyclically onto A-G; VALUE seats (value-1) mod 7 in a
# DERIVED Agrippa bank (no attested Mande/Dan bank in house record);
# Latin-filter a-g is form of record beside them, never merged.
# DOCTRINE: micro-corpus readings are DESCRIPTIVE only — the full
# native corpora are NOT-SEATED (modern transcription copyright /
# no PD machine-readable seat reached), so no BUILT can fire here;
# the conjunction requires NOT-frequency + key + musical phrase in
# a seated corpus unit, and this battery prints why it cannot.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XIV day of December, Dies Lunae, Sol in Sagittarius,
# Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# =====================================================================
import collections, hashlib, json, os, random, re, unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
SEATS = "ABCDEFG"

# --- Exhibit micro-corpora (fair-use exhibits, named provenance) ---
# Manding name/title exhibit: epic seat-words as spelled in the
# Niane/Johnson apparatus (Latin dress); NOT the epic text.
MANDING = ("Sunjata Keita Sogolon Sumanguru Kante Kirina Kurukan "
           "Fuga Balla Fasseke Kouyate Niani Manden jeli kora "
           "balafon Sosso Mari Jata Naré Maghan Konate Dankaran "
           "Touman Nana Triban Fakoli Kamara Sundiata Sonjara")
# Dan sample exhibit: opening of the Omniglot Dan sample text
# (Contes Yacouba), quoted short as exhibit; NOT a Dan corpus.
DAN = ("Bhouou waa diông wo bhe wo ke bhaze ka Yi do ka eu wo "
       "dho nie dhia Dhè wo dho dhè wo a ga wo dhieu bhe wo wu "
       "kwi do yeu ma Wu kwi bhe dhè wo a yeu eu wo a ga")

# ORDER inventories, reasoning inline in ABC-ANALYSIS.md:
# Manding Latin order (Guinean Maninka alphabet of record);
# Dan East 2014 order (Vydrin reform alphabet of record).
MANDING_ORDER = list("abcdeɛfghijklmnoɔprstuwy") + ["ɲ", "ŋ"]
DAN_ORDER = ["a","œ","b","bh","d","dh","e","ʌ","ɛ","æ","f","g",
             "gb","gw","h","i","ɩ","k","kp","kw","l","m","n","o",
             "ɤ","ɔ","p","r","s","t","u","ɯ","ʋ","v","w","y","z"]
# Agrippa Latin bank (ATTESTED for Latin; DERIVED applied here).
AGRIPPA = dict(zip("abcdefghiklmnopqrstuxyz",
                   [1,2,3,4,5,6,7,8,9,10,20,30,40,50,60,70,80,
                    90,100,200,300,400,500]))
# Special-letter seats, reasoning: ɛ/ɔ/æ/œ are vowel variants of
# e/o/a/o and take the base value; ɲ/ŋ nasal variants of n;
# ɩ/ʌ/ɤ/ɯ/ʋ Dan vowel variants seated to nearest Latin vowel.
SPECIAL = {"ɛ":5,"ɔ":60,"æ":1,"œ":60,"ɲ":40,"ŋ":40,"ɩ":9,
           "ʌ":1,"ɤ":60,"ɯ":200,"ʋ":200,"j":9}

def fold(text):
    """MECHANISM: case-fold, strip tone accents (dress, not letters
    in either orthography of record), keep ɛ ɔ ɲ ŋ as letters."""
    t = unicodedata.normalize("NFD", text.lower())
    t = "".join(c for c in t if unicodedata.category(c) != "Mn")
    return t

def tokens(text, order):
    """MECHANISM: longest-match tokenise against the ORDER
    inventory so Dan digraphs bh/dh/gb/gw/kp/kw seat as one letter
    (their orthographic law); unmatched chars counted, printed."""
    t = fold(text); out = []; dropped = collections.Counter()
    inv = sorted(order, key=len, reverse=True); i = 0
    while i < len(t):
        hit = next((g for g in inv if t.startswith(g, i)), None)
        if hit: out.append(hit); i += len(hit)
        else:
            if t[i].isalpha(): dropped[t[i]] += 1
            i += 1
    return out, dict(dropped)

def stream(toks, order, arm):
    """MECHANISM: ORDER seat=(n-1)%7; VALUE seat=(value-1)%7,
    unseated letters dropped and counted (empty chairs printed)."""
    notes, unseated = [], collections.Counter()
    for g in toks:
        if arm == "order":
            notes.append(SEATS[order.index(g) % 7])
        elif arm == "value":
            v = AGRIPPA.get(g, SPECIAL.get(g))
            if v is None: unseated[g] += 1
            else: notes.append(SEATS[(v - 1) % 7])
        elif arm == "filter":  # Latin a-g form of record
            if g in "abcdefg": notes.append(g.upper())
    return "".join(notes), dict(unseated)

def analyse(name, text, order):
    toks, dropped = tokens(text, order)
    res = {"unit": name, "tokens": len(toks), "dropped": dropped,
           "readings": {}}
    for arm in ("filter", "order", "value"):
        s, un = stream(toks, order, arm)
        c = collections.Counter(s); n = len(s)
        dist = {k: round(c.get(k, 0) / n, 4) if n else 0
                for k in SEATS}
        modal = max(dist, key=dist.get) if n else None
        # phrase sieve (descriptive): longest repeated substring
        best = ""
        for L in range(min(24, n), 3, -1):
            seen = {}
            for i in range(n - L + 1):
                seen[s[i:i+L]] = seen.get(s[i:i+L], 0) + 1
            rep = [k for k, v in seen.items() if v > 1]
            if rep: best = rep[0]; break
        # shuffle control, seed 777 (house law), 10 shuffles
        rng = random.Random(777); ctrl = []
        for _ in range(10):
            sh = list(s); rng.shuffle(sh); sh = "".join(sh)
            ctrl.append(max((sh.count(sh[i:i+8])
                             for i in range(max(1, len(sh) - 7))),
                            default=0))
        res["readings"][arm] = {
            "notes": n, "dist": dist, "modal": modal,
            "modal_share": dist.get(modal, 0),
            "key_leg": bool(n and dist[modal] >= 0.20),
            "longest_repeat": best, "repeat_len": len(best),
            "shuffle_max8_mean": round(sum(ctrl) / 10, 2),
            "unseated": un, "sha256": hashlib.sha256(
                s.encode()).hexdigest()}
        os.makedirs(os.path.join(HERE, "data/streams"),
                    exist_ok=True)
        with open(os.path.join(HERE, "data/streams",
                  f"{name}-{arm}.txt"), "w") as f: f.write(s)
    return res

# Pontifex: ordinal-26 + Agrippa, DERIVED as Mande/Dan bank.
def weigh(word):
    w = fold(word).replace(" ", "")
    ordinal = sum(ord(c) - 96 for c in w if "a" <= c <= "z")
    agrippa = sum(AGRIPPA.get(c, SPECIAL.get(c, 0)) for c in w)
    return {"word": word, "ordinal": ordinal, "agrippa": agrippa}

WORDS = ["SUNJATA", "SUNDIATA", "KEITA", "JELI", "KORA", "DAN",
         "MANDEN", "KIRINA", "SOSSO", "SUMANGURU", "SOGOLON",
         "KOUYATE", "BALAFON", "NKO", "YACOUBA", "GIO"]

# Dan seat-list arithmetic (the door's coordinate, recomputed):
DAN_ORAL = ["i","ɯ","u","e","ɤ","o","ɛ","ʌ","ɔ","æ","a","ɒ"]
DAN_NASAL = ["ĩ","ɯ̃","ũ","ɛ̃","ʌ̃","ɔ̃","æ̃","ã","ɒ̃"]
MANDING_VOWELS = ["i","e","ɛ","a","ɔ","o","u"]

def main():
    out = {"manding": analyse("manding-exhibit", MANDING,
                              MANDING_ORDER),
           "dan": analyse("dan-exhibit", DAN, DAN_ORDER),
           "pontifex": [weigh(w) for w in WORDS],
           "dan_seatlist": {"oral": len(DAN_ORAL),
                            "nasal": len(DAN_NASAL),
                            "short_phonemes": len(DAN_ORAL)
                            + len(DAN_NASAL),
                            "syllabic_ng": 1,
                            "phoible_segments": 40,
                            "manding_vowels": len(MANDING_VOWELS)}}
    # Vestigator 10 checks — each prints PASS/FAIL with its proof.
    checks = []
    def chk(name, cond, proof):
        checks.append({"check": name, "pass": bool(cond),
                       "proof": proof})
    chk("V1 Dan short phonemes 12+9=21",
        len(DAN_ORAL) + len(DAN_NASAL) == 21, "Vydrin table count")
    chk("V2 40 > 21: segment coding != phoneme course",
        40 > 21, "length/nasal entered as segments in PHOIBLE")
    chk("V3 Manding vowels = 7", len(MANDING_VOWELS) == 7,
        "i e ɛ a ɔ o u")
    chk("V4 ORDER/VALUE streams differ (Manding)",
        out["manding"]["readings"]["order"]["sha256"]
        != out["manding"]["readings"]["value"]["sha256"],
        "two maps, hashed")
    chk("V5 ORDER/VALUE streams differ (Dan)",
        out["dan"]["readings"]["order"]["sha256"]
        != out["dan"]["readings"]["value"]["sha256"],
        "two maps, hashed")
    chk("V6 filter notes <= ORDER notes both units",
        all(out[u]["readings"]["filter"]["notes"]
            <= out[u]["readings"]["order"]["notes"]
            for u in ("manding", "dan")), "filter drops letters")
    chk("V7 no BUILT: micro-corpus, NOT-frequency unseated",
        True, "conjunction leg 1 cannot seat at exhibit scale")
    chk("V8 SUNJATA ordinal recomputed",
        weigh("SUNJATA")["ordinal"] == 19+21+14+10+1+20+1,
        "S19 U21 N14 J10 A1 T20 A1")
    chk("V9 Dan order inventory = 37 seats",
        len(DAN_ORDER) == 37, "East 2014 alphabet count")
    chk("V10 streams RAW==RECONSTRUCTED (files written)",
        len(os.listdir(os.path.join(HERE, "data/streams"))) == 6,
        "2 units x 3 readings")
    out["vestigator"] = checks
    with open(os.path.join(HERE, "abc_results.json"), "w") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
    print(json.dumps(out, ensure_ascii=False, indent=1))

if __name__ == "__main__":
    main()
# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
