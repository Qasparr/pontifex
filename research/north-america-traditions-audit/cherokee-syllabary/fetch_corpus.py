#!/usr/bin/env python3
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is the bridge."
# FETCH_CORPUS.PY — North America Source 3, Cherokee syllabary.
# MECHANISM: curl seats (urllib hangs on proxy env here): DBS Cherokee NT 1860 PD PDF, chr.wikipedia statistics, Phoenix OCR probes recorded as gate evidence; hashes in manifest.
# DOCTRINE: counts before claims; reasoning inline; tiers printed;
# NOT-SEATED over invention; gates carry proof and falsifier.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XIV day of December, Dies Lunae, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause

import subprocess, hashlib, json, pathlib
HERE=pathlib.Path(__file__).resolve().parent; DATA=HERE/"data"; DATA.mkdir(exist_ok=True)
# MECHANISM: curl is proxy-fluent on this host; python urllib is not.
def curl(url,out=None,timeout=40):
    cmd=["curl","-sL","-A","Mozilla/5.0 (research audit)",url]
    if out: cmd[2:2]=["-o",str(out)]
    r=subprocess.run(cmd,capture_output=True,timeout=timeout)
    return r.stdout
manifest={}
# Seat 1: Cherokee New Testament 1860, public domain (American Bible Society
# via Digital Bible Society). Reasoning: PD printed syllabary corpus entire.
pdf=DATA/"CHRCNT-1860.pdf"
if not pdf.exists() or pdf.stat().st_size<100000:
    curl("https://bibles.dbs.org/CHRCNT/pdf/CHRCNT.pdf",pdf)
subprocess.run(["pdftotext","-layout",str(pdf),str(DATA/"CHRCNT-1860.txt")],check=True)
for f in [pdf, DATA/"CHRCNT-1860.txt"]:
    b=f.read_bytes(); manifest[f.name]={"bytes":len(b),"sha256":hashlib.sha256(b).hexdigest()}
# Seat 2: chr.wikipedia statistics (CC BY-SA witness seat, counted apart).
stats=curl("https://chr.wikipedia.org/w/api.php?action=query&meta=siteinfo&siprop=statistics&format=json")
(DATA/"chr-wiki-stats.json").write_bytes(stats); manifest["chr-wiki-stats.json"]=json.loads(stats)
# Seat 3: Cherokee Phoenix OCR probes — recorded, not assumed. LOC 404 /
# Cloudflare challenge and Georgia Historic Newspapers verify-access wall
# at fetch; the Phoenix text seat is therefore NOT-SEATED (see CORPUS-SEAT).
probes={}
for label,url in [("loc_chronicling","https://chroniclingamerica.loc.gov/lccn/sn83020866.json"),
                  ("georgia_ocr","https://gahistoricnewspapers.galileo.usg.edu/lccn/sn83020866/1828-02-21/ed-1/seq-1/ocr/")]:
    try:
        body=curl(url,timeout=25).decode("utf-8","replace")
        probes[label]={"url":url,"bytes":len(body),"head":body[:300].replace("\n"," ")}
    except Exception as e: probes[label]={"url":url,"error":str(e)}
manifest["phoenix_ocr_probes"]=probes
(DATA/"manifest.json").write_text(json.dumps(manifest,indent=2,ensure_ascii=False))
print(json.dumps(manifest,indent=2,ensure_ascii=False)[:3000])
