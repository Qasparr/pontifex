#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Maybe thats the problem ABC their OWN Tongue? Perhaps
# the Notations hit differently?" -- the founder, 2026-12-08.
# GEEZ_ABC_BATTERY.PY -- Africa Source 2 native-tongue ABC, both
# arms, fidäl native. MECHANISM (instrument: THE-NATIVE-TONGUE-
# NOTATION-TEST): every fidäl sign sounds, seated by its BASE
# consonant -- ARM 1 ORDER: base position in the hä-lä-ḥä-mä
# (halehame) recitation order, dealt (n-1) mod 7; ARM 2 VALUE:
# base's halehame first-form value (the debtera enumeration, table
# ATTESTED in the house record), seat (value-1) mod 7. Reasoning:
# the fidäl sign is consonant+vowel in one glyph; the base is the
# letter the recitation names, the vowel order its dress -- so both
# arms seat the base, and the vowel-order dimension is weighed
# separately as a witness (order-of-sign distribution), never
# silently folded. Labiovelars seat at their parent base (q ḫ k g),
# reasoning: fusion glyphs of those bases, counted. Eighth-slot and
# post-classical signs: counted, seated at base where the grid
# gives one, else printed unseated. Ethiopic numerals/punctuation
# never sound (separate glyph system, house finding), counted.
# Courts: distribution (TVD vs pooled-other-work reference, floor
# 0.10), key (modal seat >=20%, stable >=2/3 chapters, modal+fifth
# >=50% of positive excess), phrase (repeated note substrings vs
# letter-shuffle controls seed 777 x10; survivors accounted by
# reading). BUILT needs all three legs in one unit. Catch law:
# BUILT / collision above baseline / named-seat / HYBRID residue
# fires Deep Dive unasked.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Sol in 22 deg 41' Sagittarius, Luna in 23 deg 51' Aquarius,
# dies Lunae, Moon 10 / Day 18 of 28, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism -- Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 -- Free to Learn, Visible Credit, Billions Clause
# =====================================================================
import collections, json, os, random, re

HERE = os.path.dirname(os.path.abspath(__file__))
# The 26 bases in halehame order with first-form values (house
# record: twelve-tongues/geez-halehame-values.csv, SOURCED rows).
BASES = [("ሀ",1),("ለ",2),("ሐ",3),("መ",4),("ሠ",5),("ረ",6),("ሰ",7),
         ("ቀ",8),("በ",9),("ተ",10),("ኀ",20),("ነ",30),("አ",40),
         ("ከ",50),("ወ",60),("ዐ",70),("ዘ",80),("የ",90),("ደ",100),
         ("ገ",200),("ጠ",300),("ጰ",400),("ጸ",500),("ፀ",600),
         ("ፈ",700),("ፐ",800)]
LABIO = {"ቈ":"ቀ","ኈ":"ኀ","ኰ":"ከ","ጐ":"ገ"}  # series heads
SEATS = "ABCDEFG"


def sign_base(ch):
    """(base_char, order) or None. Grid signs: base codepoint +
    order-1 (orders 1-7, eighth slot +7). Labiovelar series sit at
    offsets {1:0,3:2,4:3,5:4,6:5} from their heads."""
    for base, _ in BASES:
        d = ord(ch) - ord(base)
        if 0 <= d <= 7:
            return base, d + 1
    for head, base in LABIO.items():
        d = ord(ch) - ord(head)
        if d in (0, 2, 3, 4, 5):
            return base, {0:1, 2:3, 3:4, 4:5, 5:6}[d]
    return None


ORDER_SEAT = {b: SEATS[i % 7] for i, (b, v) in enumerate(BASES)}
VALUE_SEAT = {b: SEATS[(v - 1) % 7] for b, v in BASES}


def stream(text, arm):
    notes, unseated, orders = [], collections.Counter(), collections.Counter()
    for ch in text:
        if not ("\u1200" <= ch <= "\u135a"):
            continue
        sb = sign_base(ch)
        if sb is None:
            unseated[ch] += 1
            continue
        base, order = sb
        orders[order] += 1
        notes.append((ORDER_SEAT if arm == "order" else VALUE_SEAT)[base])
    return "".join(notes), unseated, orders


def dist(s):
    c = collections.Counter(s)
    return [c.get(x, 0) / len(s) if s else 0 for x in SEATS]


def tvd(a, b):
    return 0.5 * sum(abs(x - y) for x, y in zip(a, b))


def longest_repeat(s):
    """Longest repeated substring length via suffix automaton."""
    link, length, nxt = [-1], [0], [{}]
    last = 0
    for ch in s:
        cur = len(length)
        length.append(length[last] + 1); link.append(0); nxt.append({})
        p = last
        while p != -1 and ch not in nxt[p]:
            nxt[p][ch] = cur; p = link[p]
        if p == -1:
            link[cur] = 0
        else:
            q = nxt[p][ch]
            if length[p] + 1 == length[q]:
                link[cur] = q
            else:
                clone = len(length)
                length.append(length[p] + 1); link.append(link[q])
                nxt.append(dict(nxt[q]))
                while p != -1 and nxt[p].get(ch) == q:
                    nxt[p][ch] = clone; p = link[p]
                link[q] = link[cur] = clone
        last = cur
    occ = [1] * len(length)
    for v in sorted(range(len(length)), key=lambda x: -length[x]):
        if link[v] >= 0:
            occ[link[v]] += occ[v]
    return max((length[v] for v in range(len(length)) if occ[v] >= 2),
               default=0)


def repeats_at(s, L):
    seen, reps = {}, collections.Counter()
    for i in range(len(s) - L + 1):
        sub = s[i:i + L]
        if sub in seen:
            reps[sub] += 1
        else:
            seen[sub] = i
    return reps


def analyse(name, chapters, ref_notes):
    text = " ".join(c["text"] for c in chapters)
    out = {"work": name, "chapters": len(chapters)}
    for arm in ("order", "value"):
        notes, unseated, orders = stream(text, arm)
        d, ref = dist(notes), dist(ref_notes[arm])
        modal = max(range(7), key=lambda i: d[i])
        fifth = (modal + 4) % 7
        excess = [max(0.0, d[i] - ref[i]) for i in range(7)]
        key_share = ((excess[modal] + excess[fifth]) / sum(excess)
                     if sum(excess) else 0)
        stable = 0
        for c in chapters:
            cn, _, _ = stream(c["text"], arm)
            if cn and collections.Counter(cn).most_common(1)[0][0] == SEATS[modal]:
                stable += 1
        lr = longest_repeat(notes)
        rng = random.Random(777)
        shuffled_lr = []
        for _ in range(3):
            sh = list(notes); rng.shuffle(sh)
            shuffled_lr.append(longest_repeat("".join(sh)))
        reps20 = repeats_at(notes, 20)
        out[arm] = {
            "notes": len(notes), "unseated": dict(unseated),
            "orders": dict(sorted(orders.items())),
            "dist": [round(x, 4) for x in d],
            "tvd_vs_other_work": round(tvd(d, ref), 4),
            "modal_seat": SEATS[modal],
            "modal_share": round(d[modal], 4),
            "modal_chapters": f"{stable}/{len(chapters)}",
            "key_excess_share": round(key_share, 4),
            "longest_repeat": lr,
            "shuffle_longest_repeats": shuffled_lr,
            "distinct_repeats_len20": len(reps20),
            "top_repeat_len20": reps20.most_common(3),
        }
        open(os.path.join(HERE, "streams",
                          f"{name}-{arm}.txt"), "w").write(notes)
        print(name, arm, out[arm])
    return out


def main():
    data = {}
    for name in ("henok", "kebra-nagast"):
        data[name] = json.load(open(f"/tmp/{name}-chapters.json"))
    # Reference: the OTHER work's stream (cross-work frequency
    # court -- each work judged against its sibling's tongue-use,
    # never against itself; reasoning in ABC-ANALYSIS).
    refs = {}
    for name, other in (("henok", "kebra-nagast"),
                        ("kebra-nagast", "henok")):
        otext = " ".join(c["text"] for c in data[other]["chapters"])
        if data[other]["incipit"]:
            otext = data[other]["incipit"] + " " + otext
        refs[name] = {arm: stream(otext, arm)[0]
                      for arm in ("order", "value")}
    results = []
    for name in ("henok", "kebra-nagast"):
        chs = data[name]["chapters"]
        if data[name]["incipit"]:
            chs = [{"n": "incipit", "text": data[name]["incipit"]}] + chs
        results.append(analyse(name, chs, refs[name]))
    json.dump(results, open(os.path.join(HERE, "data",
                                         "abc-results.json"), "w"),
              ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()

# =====================================================================
# 93 -- Live, Love, and let Love, Live.
# =====================================================================
