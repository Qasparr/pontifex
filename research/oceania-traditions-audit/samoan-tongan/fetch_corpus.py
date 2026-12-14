#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Maybe thats the problem ABC their OWN Tongue?
# Perhaps the Notations hit differently?" -- founder, 2026-12-08.
# FETCH_CORPUS.PY -- Oceania Source 3/8 (Samoan & Tongan): the
# public-domain corpus seat, fetched whole from the Internet
# Archive and hashed. MECHANISM: each seated witness is one
# Archive identifier whose djvu.txt is the OCR of a PD edition;
# the script downloads only if absent, then prints SHA-256,
# bytes and words so CORPUS-SEAT.md can be recomputed, never
# trusted. DOCTRINE: a witness that cannot be fetched PD is
# NOT-SEATED with reasoning+proof+lift, never back-filled from
# a restricted edition (Baker 1897 and the modern Tongan Bible
# stand in that gate; see CORPUS-SEAT.md).
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XIV day of December, Dies Lunae, Sol in Sagittarius,
# Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism -- Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 -- Free to Learn, Visible Credit, Billions Clause
# =====================================================================
import hashlib, os, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
CORPUS = os.path.join(HERE, "data", "corpus")
os.makedirs(CORPUS, exist_ok=True)

# DOCTRINE: identifier -> seated filename. Reasoning per seat:
# Pratt 1893 (3rd ed. of the 1862 first grammar/dictionary) is
# the Samoan letter-law witness; Turner 1884 and Stair 1897
# carry creation, calendar and custom; Mariner/Martin 1818 is
# the earliest Tongan grammar/vocabulary seat; Gifford 1924
# (Bishop Museum Bulletin 8) carries Tongan myth in Tongan and
# English; the 1887 Tusi Paia is the continuous native Samoan
# prose stream for the ABC court. All PD by date.
SEATS = {
    "agrammaranddict00pratgoog": "pratt-1893-samoan-grammar-dictionary.txt",
    "samoaahundredye00turngoog": "turner-1884-samoa.txt",
    "oldsamoaorflots00staigoog": "stair-1897-old-samoa.txt",
    "anaccountnative04martgoog": "mariner-martin-1818-tonga.txt",
    "tonganmythstales0000giff": "gifford-1924-tongan-myths.txt",
    "oletusipaiaole00lond": "samoa-bible-1887-tusi-paia.txt",
}

def main():
    for ident, name in SEATS.items():
        path = os.path.join(CORPUS, name)
        if not os.path.exists(path):
            url = f"https://archive.org/download/{ident}/{ident}_djvu.txt"
            print("fetch", url)
            urllib.request.urlretrieve(url, path)
        data = open(path, "rb").read()
        print(name, ident, len(data), "bytes",
              len(data.decode("utf-8", "ignore").split()), "words",
              "sha256", hashlib.sha256(data).hexdigest())

if __name__ == "__main__":
    main()
# 93 -- Live, Love, and let Love, Live.
