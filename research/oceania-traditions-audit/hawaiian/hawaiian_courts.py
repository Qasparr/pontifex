#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "O ke au i kahuli wela ka honua" -- Kumulipo, line 1
# (traditional Hawaiian text, public domain; translation not used).
# HAWAIIAN_COURTS.PY -- Oceania Source 2 measured courts: letter
# census, CV structure, okina/kahako seats, Kumulipo wa/line counts,
# keyword courts in Kalakaua 1888 / Fornander v4 / Andrews / Baibala.
# MECHANISM: counts recomputed from downloaded PD texts in
# data/corpus/; every number printed, nothing asserted uncounted.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XIV December, Dies Lunae, Sol in Sagittarius, Anno V:xii e.n.
# Scientific Illuminism -- Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 -- Free to Learn, Visible Credit, Billions Clause
# =====================================================================
import collections, json, os, re, unicodedata
HERE=os.path.dirname(os.path.abspath(__file__)); CORP=os.path.join(HERE,"data","corpus")
def read(n): return open(os.path.join(CORP,n),encoding="utf-8",errors="replace").read()
def norm(s):
    s=unicodedata.normalize("NFC",s).lower()
    s=s.replace("‘","ʻ").replace("’","ʻ").replace("'","ʻ").replace("`","ʻ")
    return s
VOW="aeiou"; CONS="hklmnpw"; OK="ʻ"
# DOCTRINE: 13-letter order vowels-first is the tongue's own
# recitation; kahako vowels fold to their short seat for census,
# counted apart first so the fold is measured, never hidden.
FOLD=str.maketrans("āēīōū","aeiou")
def census(text):
    t=norm(text); kah=sum(t.count(c) for c in "āēīōū"); t=t.translate(FOLD)
    c=collections.Counter(ch for ch in t if ch.isalpha() or ch==OK)
    haw={k:c.get(k,0) for k in VOW+CONS+OK}
    foreign={k:v for k,v in c.most_common() if k not in haw}
    tot=sum(haw.values())
    return {"hawaiian_letters":tot,"census":haw,"kahako":kah,
            "okina":haw[OK],"vowel_share":round(sum(haw[v] for v in VOW)/tot,4) if tot else 0,
            "foreign_top":dict(list(foreign.items())[:12])}
def cv(text):
    t=norm(text).translate(FOLD)
    words=re.findall(r"[aeiouhklmnpwʻ]+",t)
    words=[w.strip(OK) for w in words if any(ch in VOW for ch in w)]
    final_v=sum(1 for w in words if w[-1] in VOW)
    clusters=sum(1 for w in words if re.search(r"[hklmnpwʻ]{2}",w))
    return {"words":len(words),"final_vowel":final_v,
            "final_vowel_pct":round(100*final_v/len(words),2) if words else 0,
            "words_with_CC_cluster":clusters,
            "cluster_pct":round(100*clusters/len(words),2) if words else 0}
# Kumulipo: Hawaiian lines only (numbered), English translation
# lines excluded -- Beckwith 1951 translation is NOT seated as PD
# in this audit (see gate in MAGVS-AUDIT); traditional text is.
kum=read("kumulipo.txt")
wa=re.findall(r"\[(\d+)\] KA WA ([A-Z]+)",kum)
lines=re.findall(r"(?m)^(\d{4})\.\s+(.+)$",kum)
haw_lines=" ".join(x[1] for x in lines)
bai=read("baibala-1908.txt"); kal=read("kalakaua-1888.txt")
forn=read("fornander-v4.txt"); andr=read("andrews-dictionary.txt")
def kw(text,words):
    t=norm(text).translate(FOLD)
    return {w:len(re.findall(r"(?<![a-zʻ])"+re.escape(w)+r"(?![a-zʻ])",t)) for w in words}
out={
 "kumulipo":{"wa_headings":wa,"wa_count":len(wa),"numbered_lines":len(lines),
   "first_line_no":lines[0][0] if lines else None,"last_line_no":lines[-1][0] if lines else None,
   "census":census(haw_lines),"cv":cv(haw_lines),
   "kw":kw(haw_lines,["hanau","po","ao","kane","kanaloa","wakea","papa","haloa","maui","pele","lono","ku","kalo","moa","ilio","puaa"])},
 "baibala":{"census":census(bai),"cv":cv(bai),
   "kw":kw(bai,["aloha","mana","kapu","pono","akua","kino hi","kinohi","malama","makahiki","anahulu","mele","hula"])},
 "kalakaua":{"chars":len(kal),"kw":kw(kal,["pele","maui","kapu","tabu","hula","mele","chant","kumulipo","mana","aloha","pono","makahiki","heiau","kahuna","lono","kane","kanaloa","ku"])},
 "fornander":{"chars":len(forn),"kw":kw(forn,["pele","maui","kapu","tabu","hula","mele","chant","kumulipo","mana","aloha","pono","makahiki","heiau","kahuna","lono","kane","kanaloa"])},
 "andrews":{"chars":len(andr),"kw":kw(andr,["aloha","mana","kapu","pono","mele","hula","makahiki","anahulu","malama","kahako","okina"])},
 "numbers_baibala":kw(bai,["okahi","ekahi","elua","ekolu","eha","elima","eono","ehiku","ewalu","eiwa","umi","iwakalua","kanakolu","kanaha","kanalima","kanaono","kanahiku","kanawalu","kanaiwa","hookahi haneri"]),
}
json.dump(out,open(os.path.join(HERE,"courts_results.json"),"w"),indent=1,ensure_ascii=False)
print(json.dumps(out,indent=1,ensure_ascii=False))
# 93 -- Live, Love, and let Love, Live.
