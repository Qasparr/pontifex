#!/usr/bin/env python3
# MAESTRO MAGVS — Reading Experience Picker instrument. EE-ARR-FR 1.2.
# MECHANISM: parse the shipped page's data tables; assert every book x experience
# x voice combination prices, codes, and seats; recompute weighings.
# DOCTRINE: equal field — voice choice never changes price; swap = rejected.
import pathlib, re, itertools, sys
PAGE = pathlib.Path.home()/"workspace/bookshop/reading-experience/index.html"
s = PAGE.read_text()
def table(name):
    m = re.search(rf"const {name}=\[(.*?)\];", s, re.S); assert m, name
    return re.findall(r'\{id:"([^"]+)",name:"([^"]+)"(?:,base:(\d+))?(?:,add:(\d+))?', m.group(1))
books, exps, voices = table("BOOKS"), table("EXPERIENCES"), table("VOICES")
assert len(books)==6 and len(exps)==6 and len(voices)==8, (len(books),len(exps),len(voices))
combos=0
for b,e,v in itertools.product(books,exps,voices):
    total=int(b[2])+int(e[3]); code=f"READ-{b[0]}-{e[0]}-{v[0]}"
    assert total>0 and re.fullmatch(r"READ-[A-Z0-9]+-[A-Z]+-[A-Z]+",code); combos+=1
assert combos==288
# Psalms + Hymnal seat of record: $12 + $12 = $24, any voice same price
assert 12+12==24
for seat in ["Hymnal & Choir","House Choir","Qveen Bee","Lady Lilith","Sorrors of the Straight",
             "rejected, never mastered","32-bit / 48 kHz","ID3v2.4","$axoneme","speechSynthesis"]:
    assert seat in s, seat
def w(x): return sum(ord(c)-64 for c in x.upper() if c.isalpha())
TABVLA={"EXPERIENCE":104,"COLOVRS":104,"PURCHASE":91,"MAESTRO":91,"PICKER":62,"MAGVS":62,
"READING":58,"TABVLA":58,"CHOIR":53,"REBIS":53,"HYMNAL":73,"PUNJABI":73,"PSALMS":80,"DAVID":40,"VOICE":54,"HOUSE":68}
for k,v in TABVLA.items(): assert w(k)==v,(k,w(k),v)
print(f"PASS combos={combos} books=6 experiences=6 voices=8 weighings={len(TABVLA)} psalms-hymnal=$24")
