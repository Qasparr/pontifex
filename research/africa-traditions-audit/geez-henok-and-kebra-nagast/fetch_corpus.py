#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." -- house gematria doctrine, 2026-10-07.
# FETCH_CORPUS.PY -- Africa Source 2 corpus seat: Beta masahift TEI
# (CC BY-SA 4.0 file licence; edition-1 text layer Jerabek 1995,
# noncommercial permission printed in the TEI itself) for Henok
# LIT1340EnochE ed1 (Dillmann 1851 basis) and Kebra Nagast
# LIT1709Kebran rhced (Bezold 1905 basis). MECHANISM: sparse-clone
# the Works repo, hash the two TEI files entire, extract ONLY <ab>
# text per chapter div (labels/notes/relations excluded, counted),
# write chapter JSON + census. The full Ge'ez text is NOT committed
# (licence seat printed in CORPUS-SEAT.md); hashes + counts + note
# streams are the seated evidence, RAW == RECONSTRUCTED by re-fetch.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Sol in 22 deg 41' Sagittarius (262 deg 41' ecliptical), Luna in
# 23 deg 51' Aquarius (323 deg 51' ecliptical), dies Lunae,
# Moon 10 / Day 18 of 28, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism -- Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 -- Free to Learn, Visible Credit, Billions Clause
# =====================================================================
import collections, hashlib, json, os, re, subprocess, sys
import xml.etree.ElementTree as ET

HERE = os.path.dirname(os.path.abspath(__file__))
NS = {"t": "http://www.tei-c.org/ns/1.0"}
XID = "{http://www.w3.org/XML/1998/namespace}id"
WORKS = [
    ("henok", "1001-2000/LIT1340EnochE.xml", "ed1"),
    ("kebra-nagast", "1001-2000/LIT1709Kebran.xml", "rhced"),
]
REPO = "https://github.com/BetaMasaheft/Works.git"


def sha(b):
    return hashlib.sha256(b).hexdigest()


def main(src_dir):
    # MECHANISM: src_dir is a checkout of BetaMasaheft/Works; if the
    # files are absent, sparse-clone (blob-filtered) into /tmp.
    if not os.path.exists(os.path.join(src_dir, WORKS[0][1])):
        subprocess.run(["git", "clone", "--depth", "1",
                        "--filter=blob:none", "--sparse", REPO,
                        src_dir], check=True)
        subprocess.run(["git", "-C", src_dir, "sparse-checkout",
                        "set", "1001-2000"], check=True)
    head = subprocess.run(["git", "-C", src_dir, "log", "-1",
                           "--format=%H %ci"], capture_output=True,
                          text=True).stdout.strip()
    census = {"repo": REPO, "head": head, "works": {}}
    for name, rel, ed in WORKS:
        raw = open(os.path.join(src_dir, rel), "rb").read()
        root = ET.fromstring(raw)
        div = [d for d in root.findall('.//t:div[@type="edition"]', NS)
               if d.get(XID) == ed][0]
        chapters = []
        # DOCTRINE: a chapter is a div[subtype=chapter]; Henok's five
        # book divs nest their chapters, Kebra's sit flat with an
        # incipit div first -- both shapes read by the same rule.
        for ch in div.findall('.//t:div[@subtype="chapter"]', NS):
            ab = ch.find("./t:ab", NS)
            txt = "".join(ab.itertext()) if ab is not None else ""
            txt = re.sub(r"\s+", " ", txt).strip()
            lab = ch.find("./t:label", NS)
            chapters.append({
                "n": ch.get("n"), "id": ch.get(XID),
                "label": (re.sub(r"\s+", " ",
                                 "".join(lab.itertext())).strip()
                          if lab is not None else None),
                "text": txt})
        inc = div.find('./t:div[@subtype="incipit"]', NS)
        inc_txt = ""
        if inc is not None and inc.find("./t:ab", NS) is not None:
            inc_txt = re.sub(r"\s+", " ", "".join(
                inc.find("./t:ab", NS).itertext())).strip()
        all_txt = inc_txt + " " + " ".join(c["text"] for c in chapters)
        letters = [c for c in all_txt if "\u1200" <= c <= "\u135a"]
        words = re.findall(r"[\u1200-\u135a]+", all_txt)
        census["works"][name] = {
            "tei_path": rel, "edition_div": ed,
            "tei_bytes": len(raw), "tei_sha256": sha(raw),
            "chapters": len(chapters),
            "chapter_ns": [c["n"] for c in chapters],
            "incipit_letters": len([c for c in inc_txt
                                    if "\u1200" <= c <= "\u135a"]),
            "fidal_letters": len(letters),
            "distinct_signs": len(set(letters)),
            "words": len(words),
            "top_signs": collections.Counter(letters).most_common(12),
            "extract_sha256": sha(all_txt.encode()),
        }
        # The extract itself stays OUT of the repo (licence seat);
        # it is written to /tmp for the battery in the same sitting.
        json.dump({"incipit": inc_txt, "chapters": chapters},
                  open(f"/tmp/{name}-chapters.json", "w"),
                  ensure_ascii=False)
        print(name, census["works"][name]["chapters"], "chapters",
              len(letters), "fidal letters", len(words), "words",
              census["works"][name]["tei_sha256"][:16])
    json.dump(census, open(os.path.join(HERE, "data",
                                        "corpus-census.json"), "w"),
              ensure_ascii=False, indent=1)
    print("head", head)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "/tmp/betmas")

# =====================================================================
# 93 -- Live, Love, and let Love, Live.
# =====================================================================
