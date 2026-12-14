#!/usr/bin/env python3
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is the bridge."
# PONTIFEX_WEIGHING.PY — North America Source 3, Cherokee syllabary.
# MECHANISM: seat-words weighed in ordinal-85 chart bank, Agrippa-transliteration VALUE bank, English bridge; 93 seat checked, tier DERIVED/CONSTRUCTED printed.
# DOCTRINE: counts before claims; reasoning inline; tiers printed;
# NOT-SEATED over invention; gates carry proof and falsifier.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XIV day of December, Dies Lunae, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause

import json
from pathlib import Path
from cherokee_corpus import CHART, TRANS, AGRIPPA
HERE=Path(__file__).resolve().parent
ORD={c:i+1 for i,c in enumerate(CHART)}
# Seat-words with reasoning: people/language, inventor (two spellings),
# writing, greeting, thanks, Phoenix title word, speech/language word.
WORDS=[("ᏣᎳᎩ","tsalagi","Cherokee people/language"),
("ᏍᏏᏉᏯ","ssiquoya","Sequoyah as he signed"),
("ᏎᏉᏯ","sequoya","Sequoyah common spelling"),
("ᎠᏂᏴᏫᏯ","aniyvwiya","the Real People / Cherokee"),
("ᏗᎪᏪᎶᏙᏗ","digohwelodohdi","writing / syllabary name"),
("ᎦᏬᏂᎯᏍᏗ","gawonihisdi","language/speech"),
("ᏧᎴᎯᏌᏅᎯ","tsulehisanvhi","Phoenix (that which rises) title word"),
("ᎣᏏᏲ","osiyo","hello"),("ᏩᏙ","wado","thank you"),
("ᎠᏰᎵ","ayeli","Ayokeh/Ayeli daughter seat (spelling varies, printed)")]
def weigh(syl,trans):
    ordinal=sum(ORD[c] for c in syl)
    value=sum(AGRIPPA[x] for x in trans)
    english=sum(ord(x)-96 for x in trans if x.isalpha())
    return ordinal,value,english
rows=[]
for syl,trans,gloss in WORDS:
    o,v,e=weigh(syl,trans); rows.append({"syllabary":syl,"translit":trans,"gloss":gloss,
      "ordinal85":o,"agrippa_value":v,"english_bridge":e,"hit93":[b for b,n in
      [("ordinal85",o),("agrippa",v),("english",e)] if n==93]})
    print(trans,o,v,e,rows[-1]["hit93"])
(HERE/"weighing.json").write_text(json.dumps(rows,indent=2,ensure_ascii=False))
print("93 hits:",[r["translit"] for r in rows if r["hit93"]])
