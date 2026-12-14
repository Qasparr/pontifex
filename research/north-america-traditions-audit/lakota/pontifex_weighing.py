#!/usr/bin/env python3
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is the bridge."
# PONTIFEX_WEIGHING.PY — North America Source 5. Banks: ordinal-41
# (DERIVED dictionary order), Agrippa-on-Lakota DERIVED (caron=base,
# aspirate ligature-sum; ejective/nasal/w/' unseated), English ordinal-26
# bridge (carons folded to base, ŋ dropped — bridge law printed).
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XIV day of December, Dies Lunae, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
from lakota_corpus import CHAIRS, AGRIPPA, ORDINAL, fold, tokenize_letters
def chairs(w):
    letters, foreign = tokenize_letters(w)
    return letters, foreign
def weigh(w):
    ch, foreign = chairs(w)
    ordinal = sum(ORDINAL[c] for c in ch) if ch and not foreign else None
    agrippa = None if (foreign or any(c not in AGRIPPA for c in ch)) else sum(AGRIPPA[c] for c in ch)
    # English bridge: fold carons to base letters, drop ŋ and '
    bridge = fold(w).translate(str.maketrans("čǧȟšž", "cghsz"))
    eng = sum(ord(c)-96 for c in bridge if 'a' <= c <= 'z')
    return ordinal, agrippa, eng, ch
WORDS = ["LAKȞÓTA","LAKȞÓTIYAPI","DAKȞÓTA","NAKȞÓTA","OČHÉTHI","ŠAKÓWIŊ",
"THÍTȞUŊWAŊ","OGLÁLA","SIČHÁŊǦU","HÚŊKPAPȞA","MNIKȞÓWOŽU","SIHÁSAPA",
"ITÁZIPČHO","OÓHENUŊPA","WAKȞÁŊ","WAKȞÁŊYEŽA","THATȟÁŊKA","PTHÉ","ŠUŊKÁWAKȞÁŊ",
"WÍČHAŠA","WÍŊYAŊ","ČHAŊNÚŊPA","WANÍYETU","WÓWAPI","IYÁWAPI","IKTÓMI","MAKȟÁ",
"MNIŠÓŠE","PAHÁ","SAPÁ","WÍ","AŊPÉTU","HAŊHÉPI","YELÓ","KŠTÓ","HÁU","HÁŊ",
"WAŠTÉ","LÍLA","THÍPI","OYÁTE","MITȟÁWA","ČHÉPAŊŠI","MAŠTÍŊČALA","IGMÚTȞAŊKA",
"KHUKHÚŠE","WAČHÍPI","ČHAŊPȞÁ","PȞAHÍŊ","ZITKÁLA"]
if __name__ == "__main__":
    for w in WORDS:
        o, a, e, ch = weigh(w)
        print(f"{w:16s} ordinal41={o} agrippa={a} english26={e} chairs={ch}")
    print("93 check:")
    hits = [(w,)+weigh(w)[:3] for w in WORDS if 93 in weigh(w)[:3]]
    print(hits if hits else " EMPTY — no 93 in any bank")
