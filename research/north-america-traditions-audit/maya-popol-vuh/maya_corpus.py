# 93 — Do what thou wilt shall be the whole of the Law.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XIV day of December, Dies Lunae, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism: Method of Science, Aim of Religion.
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 binds this work.

# MECHANISM: counts the seated PD corpus (Spence 1908, Gutenberg 56550),
# calendar arithmetic courts, and name/vowel tallies. No invented numbers:
# every figure printed is recomputed here from the file or from integers.
# DOCTRINE: a count without its coordinate is a claim; this script prints
# coordinates. Restricted material is never fetched (published record only).
import re, json, hashlib, collections, pathlib
P=pathlib.Path(__file__).parent
txt=(P/"data/corpus/spence-popol-vuh-1908.txt").read_text(errors="replace")
body=txt.split("*** START OF THE PROJECT GUTENBERG EBOOK")[1].split("*** END OF")[0] if "*** START" in txt else txt
words=re.findall(r"[A-Za-zÀ-ÿ'\-]+",body)
names=["Hunahpu","Xbalanque","Gucumatz","Huracan","Vucub","Xibalba","Quiché","Kiché","maize","corn","Popol Vuh","Hero"]
counts={n:len(re.findall(re.escape(n),body,re.I)) for n in names}
letters=collections.Counter(c.lower() for c in body if c.isalpha())
vowels={v:letters[v] for v in "aeiou"}
# Calendar courts (integers of record, recomputed)
cal={"venus_parts":236+90+250+8,"venus_x5":5*584,"haab_x8":8*365,
 "baktun13":13*144000,"tzolkin":13*20,"haab":18*20+5,
 "calendar_round":260*365//__import__("math").gcd(260,365),
 "venus_grand_65":65*584,"eclipse_lunations_days":405*29.53059,
 "uaxactun_days":8*144000+16*7200,"era_jdn_plus":1872000+584283}
out={"chars":len(body),"words":len(words),"sha256_12":hashlib.sha256(body.encode()).hexdigest()[:12],
 "name_counts":counts,"vowels_english_dress":vowels,"letters_total":sum(letters.values()),"calendar":cal}
print(json.dumps(out,indent=1,ensure_ascii=False))
(P/"corpus_counts.json").write_text(json.dumps(out,indent=1,ensure_ascii=False))
# 93 — Live, Love, and let Love, Live.
