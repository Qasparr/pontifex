#!/usr/bin/env python3
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is the bridge."
# PONTIFEX_WEIGHING.PY — North America Source 2. Banks: ordinal-19
# (phonemic order DERIVED), Agrippa-on-Nahuatl DERIVED (ch11 tl120 tz600;
# kw/w unseated), English ordinal-26 bridge (colonial spelling as written).
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XIV day of December, Dies Lunae, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
from nahuatl_corpus import NA19, AGRIPPA, ORDINAL, fold, tokenize_letters
def weigh(w):
    ch,_=tokenize_letters(w)
    ordinal=sum(ORDINAL[c] for c in ch)
    agrippa=None if any(c not in AGRIPPA for c in ch) else sum(AGRIPPA[c] for c in ch)
    eng=sum(ord(c)-96 for c in fold(w) if 'a'<=c<='z')
    return ordinal,agrippa,eng,ch
WORDS=["NAHUATL","NAHUATLAHTOLLI","MEXIHCO","TENOCHTITLAN","ATL","XOCHITL",
"CUICATL","XOCHICUICATL","TONALPOHUALLI","XIUHPOHUALLI","CIPACTLI","EHECATL",
"CALLI","COATL","MIQUIZTLI","MAZATL","TOCHTLI","ITZCUINTLI","OZOMAHTLI",
"MALINALLI","ACATL","OCELOTL","QUAUHTLI","COZCACUAUHTLI","OLLIN","TECPATL",
"QUIAHUITL","XOCHITL","TEOTL","YOLLOTL","IXTLI","TLAHTOLLI","TLAHTOANI",
"NEZAHUALCOYOTL","QUETZALCOATL","HUITZILOPOCHTLI","TEZCATLIPOCA","TLALOC",
"CHALCHIUHTLICUE","MICTLAN","ANAHUAC","ALTEPETL","CALPULLI","TOMATL",
"XITOMATL","AHUACATL","CHILLI","COYOTL","CACAHUATL","CHOCOLATL","XOCOLATL",
"TAMALLI","MOLLI","AXOLOTL","TEOCINTLI","CINTLI","TETL","CALLI","TEPETL",
"METZTLI","TONATIUH","CITLALIN","TLALLI","EHECATL","MOLINA","SAHAGUN"]
if __name__=="__main__":
    for w in WORDS:
        o,a,e,ch=weigh(w); print(f"{w:18s} ordinal19={o} agrippa={a} english26={e} chairs={ch}")
    print("93 check:")
    hits=[w for w in WORDS if 93 in weigh(w)[:3]]
    print(" 93 HITS",hits if hits else "NONE — seat empty")
    print("77 check:",[w for w in WORDS if 77 in weigh(w)[:3]])
