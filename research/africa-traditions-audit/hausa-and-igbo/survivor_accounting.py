#!/usr/bin/env python3
# 93 — survivor accounting by reading: modal word-core share in built units
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR)
# All Rights Reserved without Prejudice. EE-ARR-FR 1.2.
import collections, os, re
from hausa_igbo_abc_battery import tokens, HAUSA, IGBO, CORPUS
for fn,chairs in [("hawiki-Najeriya.txt",HAUSA),("hawiki-Zazzau.txt",HAUSA),
                  ("igwiki-Ȯra_Abia.txt",IGBO),("igwiki-Uche.txt",IGBO)]:
    w=tokens(open(os.path.join(CORPUS,fn),encoding="utf-8").read(),chairs)
    words=["".join(x) for x in w]
    grams=collections.Counter(tuple(words[i:i+3]) for i in range(len(words)-2))
    rep={k:v for k,v in grams.items() if v>=2}
    print(fn,"words",len(words),"repeated 3-grams",len(rep),
          "top",grams.most_common(5))
# 93 — Live, Love, and let Love, Live.
