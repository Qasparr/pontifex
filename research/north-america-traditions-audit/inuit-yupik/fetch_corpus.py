#!/usr/bin/env python3
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is the bridge."
# FETCH_CORPUS.PY — North America Source 7 (Inuit-Yupik & Unangan).
# MECHANISM: UDHR ike (syllabics) + kal (Roman) plain text from UDHR-in-XML mirror; hashed manifest.
# DOCTRINE: counts recomputed from seated open text; NOT-SEATED over
# invention; every assignment carries its reasoning inline.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XIV day of December, Dies Lunae, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause

import urllib.request, hashlib, json
from pathlib import Path
HERE=Path(__file__).resolve().parent; OUT=HERE/"data/corpus"; OUT.mkdir(parents=True,exist_ok=True)
manifest=[]
for code in ["ike","kal"]:
    url=f"https://www.azcunadynamics.com/udhr/txt/udhr_{code}.txt"
    req=urllib.request.Request(url,headers={"User-Agent":"MuseAudit/1.0 (educational research)"})
    data=urllib.request.urlopen(req,timeout=30).read()
    (OUT/f"udhr_{code}.txt").write_bytes(data)
    manifest.append({"code":code,"url":url,"bytes":len(data),"sha256_12":hashlib.sha256(data).hexdigest()[:12]})
    print(code,len(data),manifest[-1]["sha256_12"])
(OUT/"manifest.json").write_text(json.dumps(manifest,indent=2))
