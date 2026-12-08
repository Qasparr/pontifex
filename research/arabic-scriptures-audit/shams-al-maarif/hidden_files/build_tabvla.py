#!/usr/bin/env python3
# TABVLA builder + arithmetic verification for the Shams al-Ma'arif audit.
# Data: abjad values cross-checked across Wikipedia "Abjad numerals",
# OpenArabic.org, AmalKit (all agreeing, incl. the six Maghrebi variants).
# Squares: Agrippa Bk II ch.22 grids as reproduced at aetherforge.one/sigil/method,
# constants cross-checked at meanings-tarot.com and esorion.com.
# Every grid is re-verified here; a grid that fails is excluded, never patched.
import json, os
BASE = os.path.expanduser("~/workspace/pontifex/research/arabic-scriptures-audit/shams-al-maarif")

ABJAD = [
 ("ا","alif",1,1),("ب","ba",2,2),("ج","jim",3,3),("د","dal",4,4),
 ("ه","ha",5,5),("و","waw",6,6),("ز","zay",7,7),("ح","ha (emph.)",8,8),
 ("ط","ta (emph.)",9,9),("ي","ya",10,10),("ك","kaf",20,20),("ل","lam",30,30),
 ("م","mim",40,40),("ن","nun",50,50),("س","sin",60,300),("ع","ayn",70,70),
 ("ف","fa",80,80),("ص","sad",90,60),("ق","qaf",100,100),("ر","ra",200,200),
 ("ش","shin",300,1000),("ت","ta",400,400),("ث","tha",500,500),("خ","kha",600,600),
 ("ذ","dhal",700,700),("ض","dad",800,90),("ظ","za (emph.)",900,800),("غ","ghayn",1000,900),
]
def band(v):
    if v<=9: return "units band 1-9: the letter's own seat in the first nine of the abjad order"
    if v<=90: return "tens band 10-90: second nine of the abjad order, value = seat x 10"
    if v<=900: return "hundreds band 100-900: third nine of the abjad order, value = seat x 100"
    return "the thousand seat: the 28th letter closes the system at 1000"

SQ = {
 "Saturn 3x3": [[4,9,2],[3,5,7],[8,1,6]],
 "Jupiter 4x4": [[4,14,15,1],[9,7,6,12],[5,11,10,8],[16,2,3,13]],
 "Mars 5x5": [[11,24,7,20,3],[4,12,25,8,16],[17,5,13,21,9],[10,18,1,14,22],[23,6,19,2,15]],
 "Sun 6x6": [[6,32,3,34,35,1],[7,11,27,28,8,30],[19,14,16,15,23,24],[18,20,22,21,17,13],[25,29,10,9,26,12],[36,5,33,4,2,31]],
 "Venus 7x7": [[22,47,16,41,10,35,4],[5,23,48,17,42,11,29],[30,6,24,49,18,36,12],[13,31,7,25,43,19,37],[38,14,32,1,26,44,20],[21,39,8,33,2,27,45],[46,15,40,9,34,3,28]],
 "Mercury 8x8": [[8,58,59,5,4,62,63,1],[49,15,14,52,53,11,10,56],[41,23,22,44,45,19,18,48],[32,34,35,29,28,38,39,25],[40,26,27,37,36,30,31,33],[17,47,46,20,21,43,42,24],[9,55,54,12,13,51,50,16],[64,2,3,61,60,6,7,57]],
 "Moon 9x9": [[37,78,29,70,21,62,13,54,5],[6,38,79,30,71,22,63,14,46],[47,7,39,80,31,72,23,55,15],[16,48,8,40,81,32,64,24,56],[57,17,49,9,41,73,33,65,25],[26,58,18,50,1,42,74,34,66],[67,27,59,10,51,2,43,75,35],[36,68,19,60,11,52,3,44,76],[77,28,69,20,61,12,53,4,45]],
}
def check(g):
    n=len(g); rows=[sum(r) for r in g]; cols=[sum(g[i][j] for i in range(n)) for j in range(n)]
    d1=sum(g[i][i] for i in range(n)); d2=sum(g[i][n-1-i] for i in range(n))
    flat=sorted(x for r in g for x in r)
    return dict(n=n, rows=rows, cols=cols, d1=d1, d2=d2, total=sum(rows),
                is_perm=(flat==list(range(1,n*n+1))),
                magic=(len(set(rows+cols+[d1,d2]))==1), const=rows[0],
                formula=n*(n*n+1)//2)

results={k:check(v) for k,v in SQ.items()}
# checksums from sources
checks = {
 "Allah (Mashriqi)": (1+30+30+5, 66),
 "Muhammad (Mashriqi)": (40+8+40+4, 92),
 "Basmala full (Mashriqi)": (102+66+329+289, 786),
 "Buduh B+D+W+H (Mashriqi)": (2+4+6+8, 20),
 "Abjad total, all 28 (Mashriqi)": (sum(a[2] for a in ABJAD), 5995),
 "Abjad total, all 28 (Maghrebi)": (sum(a[3] for a in ABJAD), 5995),
}
for k,(got,exp) in checks.items():
    print(f"CHECK {k}: computed={got} source={exp} {'PASS' if got==exp else 'FAIL'}")
for k,r in results.items():
    print(f"SQUARE {k}: magic={r['magic']} perm={r['is_perm']} const={r['const']} formula={r['formula']} total={r['total']}")
json.dump({"squares":results,"checks":{k:list(v) for k,v in checks.items()}},
          open(os.path.join(BASE,"hidden_files","tabvla_verify.json"),"w"), indent=1)

L=[]
L.append("# TABVLA — SHAMS AL-MA'ARIF AUDIT (Agent C)\n")
L.append("Sources reached 2026-12-08: Wikipedia, 'Abjad numerals' (en.wikipedia.org/wiki/Abjad_numerals); OpenArabic.org abjad calculator; AmalKit abjad calculator — three independent renderings, in full agreement. Wafq grids: Agrippa, Three Books of Occult Philosophy Bk II ch. 22, as reproduced at aetherforge.one/sigil/method; constants cross-checked at meanings-tarot.com and esorion.com. Buduh naming: johnfriendpublishing.com and djinnguide.com. Tier: ATTESTED (standard tables) unless marked.\n")
L.append("## I. THE ABJAD SEAT TABLE (28 letters)\n")
L.append("| # | Letter | Name | Mashriqi | Maghrebi | Reasoning (why this value, in this cell) |")
L.append("|---|---|---|---|---|---|")
for i,(g,nm,m,mg) in enumerate(ABJAD,1):
    diff = " IDENTICAL in both orders — the letter never moves seats." if m==mg else f" DIFFERS: one of the six letters whose seat moves between the orders (see note below the table)."
    L.append(f"| {i} | {g} | {nm} | {m} | {mg} | Seat {i} of the abjad order (abjad hawwaz mnemonic order, not the modern hijai order); {band(m)}.{diff} |")
L.append("")
L.append("Reasoning for the six differing seats (ATTESTED, Wikipedia 'Abjad numerals'): in the Mashriqi order the loss of Hebrew samekh was compensated by splitting shin into sin and shin, sin taking samekh's 60-seat; in the Maghrebi order the split fell on tsade instead, giving sad 60 and dad 90, with sin pushed to 300, shin to 1000, za to 800 and ghayn to 900. Any abjad total printed without naming its order is under-specified for words containing these six letters.")
L.append("")
L.append("Worked checksums (re-struck by this desk, Mashriqi): Allah = 1+30+30+5 = 66 (source: 66, PASS). Muhammad = 40+8+40+4 = 92 (source: 92, PASS). Full basmala = 102+66+329+289 = 786 (source: 786, PASS). BUDUH letters B+D+W+H = 2+4+6+8 = 20. Sum of all 28 Mashriqi values = 5995; sum of all 28 Maghrebi values = 5995 — the two orders permute the same value-set, they do not change it (DERIVED, computed here).")
L.append("")
L.append("## II. THE WAFQ TABLES (planetary squares of the text's system)\n")
L.append("The system's squares run by order 3 to 9 against the seven classical planets, outermost sphere first: Saturn 3, Jupiter 4, Mars 5, Sun 6, Venus 7, Mercury 8, Moon 9 (ATTESTED: Agrippa Bk II ch. 22; djinnguide.com; esorion.com). Magic constant formula n(n^2+1)/2 (DERIVED, arithmetic). Every grid below was re-verified cell by cell by this desk: all rows, all columns and both diagonals struck independently.\n")
for name,g in SQ.items():
    r=results[name]
    L.append(f"### {name} — constant {r['const']}, total {r['total']}, verification {'PASS (magic, permutation 1..%d)'%(r['n']*r['n']) if r['magic'] and r['is_perm'] else 'FAIL — see Vestigator'}\n")
    for row in g: L.append("| " + " | ".join(str(x) for x in row) + " | = " + str(sum(row)))
    L.append("Column sums: " + ", ".join(str(c) for c in r['cols']) + f" | Diagonals: {r['d1']}, {r['d2']}\n")
L.append("### The Buduh seat (DESCRIBED — the tradition's own reading)\n")
L.append("The 3x3 square is called the Buduh square because its four corner cells hold the even numbers 4, 2, 8, 6 (in the printed orientation: corners 4, 2, 8, 6), whose abjad letters are dal (4), ba (2), ha (8), waw (6) — read in numerical order 2, 4, 6, 8 they spell B-D-W-H, Buduh (ATTESTED as the tradition's naming: johnfriendpublishing.com; djinnguide.com). The same grid is the Chinese Lo Shu and Agrippa's Saturn square — one object, three names (ATTESTED).")
L.append("")
L.append("## III. CORRESPONDENCE TABLE (DESCRIBED — the text's system, not house doctrine)\n")
L.append("Element cycle (DESCRIBED): the letter-science tradition as summarised in the reached secondary literature assigns the 28 letters in abjad order to a repeating four-element cycle — alif fire, ba air, jim water, dal earth, and so on — giving seven letters to each element (source reached: Scribd, 'The Esoteric Science of Arabic Letters' / al-Simiya survey; corroborated in structure by johnfriendpublishing.com lettrism survey: 'The 28 Arabic letters are divided among the four classical elements: seven letters belong to each element'). The full letter-by-letter elemental roster in al-Buni's own tabular form: NOT REACHED in a primary rendering this sitting — the cycle above is printed as the reached summary, no letter beyond the first four is individually assigned here.\n")
L.append("| Abjad seat | Letter | Element (cycle, DESCRIBED) | Reasoning |")
L.append("|---|---|---|---|")
els=["Fire","Air","Water","Earth"]
for i,(g,nm,m,mg) in enumerate(ABJAD):
    L.append(f"| {i+1} | {g} ({nm}) | {els[i%4]} | Cycle position {(i%4)+1} of 4 in abjad order; seats 1-4 are named in the reached source (alif fire, ba air, jim water, dal earth), the rest follow the stated 'and so on' — marked DERIVED-from-DESCRIBED, not individually attested. |")
L.append("")
L.append("Lunar mansions (DESCRIBED): the tradition pairs the 28 letters, in abjad order, one-to-one with the 28 lunar mansions (manazil al-qamar) — reached source: raceforopportunity.org.uk survey and the al-Simiya survey ('28 lunar mansions... Every element — earth, air, water, fire — has its own group of letters'). Mansion names per letter: NOT REACHED in full this sitting; the pairing principle only is printed.")
L.append("")
L.append("Zodiac: the twelve signs carry the standard elemental triplicities (Fire: Aries, Leo, Sagittarius; Earth: Taurus, Virgo, Capricorn; Air: Gemini, Libra, Aquarius; Water: Cancer, Scorpio, Pisces — ATTESTED as the standard scheme). A letter-by-letter zodiac roster in al-Buni's own form: NOT REACHED this sitting — printed as a gap, never filled from memory.")
open(os.path.join(BASE,"TABVLA.md"),"w").write("\n".join(L))
print("TABVLA.md written:", len("\n".join(L)), "chars")
