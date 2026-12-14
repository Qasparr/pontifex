#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." -- house gematria doctrine, 2026-10-07.
# FETCH_CORPUS.PY -- Africa Source 7 corpus seat: Stigand/Taylor
# 1915 (public domain by age) from Internet Archive, both
# Inkishafi recensions extracted by their own printed marks;
# Tambuka roads searched and their emptiness recorded, never
# papered over. MECHANISM: archive.org djvu text hashed whole;
# southern recension lines carry the || caesura mark, northern
# lines the stanza semicolon; footnote apparatus excluded by
# rule and the rule printed in CORPUS-SEAT.md.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Sol in 22 deg 41' Sagittarius, Luna in 23 deg 51' Aquarius,
# dies Lunae, Moon 10 / Day 18, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism -- Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 -- Free to Learn, Visible Credit, Billions Clause
# =====================================================================
import hashlib, json, os, re, urllib.parse, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
CORPUS = os.path.join(HERE, "data", "corpus")
os.makedirs(CORPUS, exist_ok=True)
UA = {"User-Agent": "Mozilla/5.0 (pontifex audit; PD text)"}

# MECHANISM: the Archive identifier was copied character for
# character from the search record's embed URL; the djvu text
# road is the Archive's standard full-text seat.
IDENT = "grammarofdialect00stiguoft"
URL = f"https://archive.org/download/{IDENT}/{IDENT}_djvu.txt"

def fetch(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read()

raw = fetch(URL)
open(os.path.join(CORPUS, "stigand-1915-djvu.txt"), "wb").write(raw)
text = raw.decode("utf-8", errors="replace")
lines = text.splitlines()
print("stigand bytes", len(raw), "sha256",
      hashlib.sha256(raw).hexdigest())

# DOCTRINE: a corpus seat prints its extraction rule beside its
# count. Southern lines: between the Mombasa text's first
# stanza and the Observations, keep lines bearing || or a
# stanza number, drop footnote lines (section-sign notes) and
# page furniture. OCR noise stands as witness dress, counted.
def clean(s):
    s = re.sub(r"\s+", " ", s).strip()
    return s

south, north = [], []
in_south = False
prev_stanza = False
for ln in lines:
    if ln.strip().startswith("1.  Bisumil"):
        in_south = True
    if in_south and "OBSERVATIONS" in ln and "TEXTS" in ln:
        break
    if in_south:
        s = ln.strip()
        if not s or s.startswith("§") or "RECENSION" in s:
            prev_stanza = False
            continue
        if "||" in s or re.match(r"^\[?\d+\]\.?\s", s) or \
           re.match(r"^\d+\.\s", s):
            south.append(clean(s)); prev_stanza = True
        elif prev_stanza and s[0].islower() and len(s) > 8 and \
                "§" not in s and '"' not in s and \
                not re.search(r"\b(the|of|and|is|was|has|with)\b", s):
            # continuation line of a stanza (second printed line);
            # English footnote prose is excluded by its own words
            south.append(clean(s)); prev_stanza = False
        else:
            prev_stanza = False

# Northern: stanza lines between its heading and the Mombasa
# recension heading; keep numbered stanza starts and their
# semicolon continuations, drop footnote blocks (lines whose
# first token is a bare footnote number followed by = or a
# gloss) -- approximation printed honestly in CORPUS-SEAT.
in_north = False
for ln in lines:
    if "THE  INKISHAFI,   A  Northern  Version" in ln:
        in_north = True
        continue
    if in_north and "MOMBASA  RECENSION  OF  THE  INKISHAFI" in ln:
        break
    if in_north:
        s = ln.strip()
        if not s or "VERSION" in s and len(s) < 30:
            continue
        if re.match(r"^\d+\.\s+[A-Z]", s) or \
           (north and ";" in s and "=" not in s[:40]
            and not re.match(r"^\d+\s", s)):
            north.append(clean(s))

for name, rows in (("inkishafi-south-mombasa.txt", south),
                   ("inkishafi-north-lamu.txt", north)):
    body = "\n".join(rows) + "\n"
    open(os.path.join(CORPUS, name), "w", encoding="utf-8").write(body)
    print(name, "lines", len(rows), "words", len(body.split()),
          "sha256", hashlib.sha256(body.encode()).hexdigest())

# Tambuka roads: Archive advanced search, three queries; the
# emptiness is the evidence for the NOT-SEATED seat (SW-11).
roads = []
for q in ("Utendi wa Tambuka", "Knappert Heraklios",
          "Swahili manuscripts Tambuka"):
    u = "https://archive.org/advancedsearch.php?" + \
        urllib.parse.urlencode(
            {"q": q, "fl[]": "identifier,title", "rows": 10,
             "output": "json"})
    try:
        d = json.loads(fetch(u))
        docs = d["response"]["docs"]
    except Exception as e:  # road failure prints, never hides
        docs = [{"error": f"{type(e).__name__}: {e}"}]
    roads.append({"query": q, "docs": docs})
    print("tambuka road", q, "->", docs)
json.dump(roads, open(os.path.join(HERE, "tambuka_roads.json"),
                      "w"), indent=1)
print("done")
# 93 -- Live, Love, and let Love, Live.
