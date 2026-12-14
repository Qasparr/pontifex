#!/usr/bin/env python3
# 93
# PONTIFEX WEIGHING -- Tehuelche & Southern words in three banks.
# XIV day of December, Dies Lunae, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Scientific Illuminism: Method of Science, Aim of Religion.
# MECHANISM: English ordinal (a=1..z=26, native for English/transliteration),
# Agrippa (Latin bank, w/y UNSEATED -- refused, not invented), and
# ordinal-23 on the official Yaghan alphabet for Yaghan words.
# DOCTRINE: each word weighed in its own tongue where a bank exists;
# transliteration bridges are CONSTRUCTED tier, never attested antiquity.
import os
HERE=os.path.dirname(os.path.abspath(__file__))
AGRIPPA=dict(a=1,b=2,c=3,d=4,e=5,f=6,g=7,h=8,i=9,j=9,k=10,l=20,m=30,n=40,o=50,p=60,q=70,r=80,s=90,t=100,u=200,v=200,x=300,z=400)
YAGHAN_ALPHA=["a","æ","ch","e","ö","f","h","i","j","k","l","m","n","o","p","r","rh","s","š","t","u","w","x"]
WORDS=["KLOKETEN","HAIN","SELKNAM","ONA","TEHUELCHE","AONEKKO","YAGHAN","YAMANA","MAMIHLA","HARUWEN","ONASHAGA","CHON"]
def english(w): return sum(ord(c)-96 for c in w.lower())
def agrippa(w):
    if any(c not in AGRIPPA for c in w.lower()): return None
    return sum(AGRIPPA[c] for c in w.lower())
def main():
    lines=[f"Yaghan official alphabet chairs: {len(YAGHAN_ALPHA)} {YAGHAN_ALPHA}"]
    for w in WORDS:
        lines.append(f"{w}: english-ordinal={english(w)} agrippa={agrippa(w)} letters={len(w)}")
    lines.append("93 seat: KLOKETEN english-ordinal recomputed above; CONSTRUCTED bridge tier.")
    out="\n".join(lines)+"\n"
    open(os.path.join(HERE,"pontifex_weighing_output.txt"),"w").write(out); print(out)
if __name__=="__main__": main()
# 93 -- Live, Love, and let Love, Live.
