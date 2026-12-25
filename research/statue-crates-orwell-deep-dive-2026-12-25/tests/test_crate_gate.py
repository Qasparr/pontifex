#!/usr/bin/env python3
# CRATE-GATE tests — 93 — Authorship Johnathan 'Qasparr' Monroe -ARR
import os,sys
sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from crate_gate import admit,verify_chain,make_entry
P=lambda **k:{**{"id":"a","label":"VERBATIM","type":"RECORD","source":"NPS"},**k}
cases=[
 ("verbatim sourced admits",admit({"pieces":[P()]} )["verdict"],"ADMIT"),
 ("orwell paraphrase marked",admit({"pieces":[P(label="PARAPHRASE-OF",source="1984")]})["verdict"],"ADMIT-MARKED"),
 ("unlabeled refuses",admit({"pieces":[P(label=None)]})["verdict"],"REFUSE"),
 ("untyped refuses",admit({"pieces":[P(type=None)]})["verdict"],"REFUSE"),
 ("verbatim no source refuses",admit({"pieces":[P(source=None)]})["verdict"],"REFUSE"),
 ("upgrade refuses",admit({"pieces":[P(label="PARAPHRASE-OF",claimed_label="VERBATIM")]})["verdict"],"REFUSE"),
 ("record-as-perception refuses",admit({"pieces":[P(claimed_type="PERCEPTION")]})["verdict"],"REFUSE"),
 ("count mismatch refuses",admit({"declared_count":214,"pieces":[P()]})["verdict"],"REFUSE"),
 ("duplicate id refuses",admit({"pieces":[P(),P()]})["verdict"],"REFUSE"),
 ("coinage marked",admit({"pieces":[P(label="COINAGE",source=None)]})["verdict"],"ADMIT-MARKED"),
]
e1=make_entry({"n":1}); e2=make_entry({"n":2},e1["hash"])
cases.append(("chain admits",verify_chain([e1,e2])["verdict"],"ADMIT"))
bad=dict(e2); bad["data"]={"n":99}
cases.append(("tamper refuses",verify_chain([e1,bad])["verdict"],"REFUSE"))
fails=[c for c in cases if c[1]!=c[2]]
for n,g,w in cases: print(("PASS" if g==w else "FAIL"),n,g)
print(f"{len(cases)-len(fails)}/{len(cases)}")
assert not fails
