#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — house gematria doctrine, 2026-10-07.
#
# FETCH_CORPUS.PY — Europe Source 7, Luther Bible and Faust.
# MECHANISM: seats the lawful native corpora hashed entire.
# Faust: Deutsches Textarchiv TEI of the first editions entire
# (Part I Tuebingen 1808, Part II Stuttgart 1832) — diplomatic
# dress, public domain by age. Luther: the reachable witness
# seated honestly (CLAIMS-FROZEN edition law) — the sermon-
# online ASCII tradition's 1545 text "in heutiger Schreibweise"
# (modernized orthography, 66-book shelf, Hebrews/James order
# parted in its own Vorbemerkung), extracted from its PDF by
# pdftotext with the road printed; witnesses beside it: DTA
# Septembertestament 1522 TEI (diplomatic origin seat) and the
# archive.org 1545 Wittenberg scan OCR entire (diplomatic
# witness, OCR corruption scoped in CORPUS-SEAT). Roads that
# failed print at their coordinates in CORPUS-SEAT: Wikisource
# carries the edition list, no 1545 text; DTA carries no 1545
# Bible seat; Projekt Gutenberg-DE "Die Bibel" is a revised
# text, edition unstated — never seated as 1545.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Sol in 22° 40' Sagittarius, Luna in 23° 41' Aquarius,
# dies Lunae, Moon 10 / Day 18, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# =====================================================================

import hashlib
import subprocess
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
CORPUS = HERE / "data" / "corpus"
CORPUS.mkdir(parents=True, exist_ok=True)

# DOCTRINE: every seat names its road. DTA requires the verified
# cookie its own gate sets; the cookie is the site's mechanism,
# printed, not a bypass of any paywall — DTA texts are open.
SEATS = [
    ("faust1_dta_1808.xml",
     "https://www.deutschestextarchiv.de/book/download_xml/"
     "goethe_faust01_1808", {"Cookie": "verified=1"}),
    ("faust2_dta_1832.xml",
     "https://www.deutschestextarchiv.de/book/download_xml/"
     "goethe_faust02_1832", {"Cookie": "verified=1"}),
    ("septembertestament_dta_1522.xml",
     "https://www.deutschestextarchiv.de/book/download_xml/"
     "luther_septembertestament_1522", {"Cookie": "verified=1"}),
    ("luther1545_sermon_online.pdf",
     "https://www.sermon-online.com/download/german/Bible/"
     "Martin_Luther_Uebersetzung_Hochdeutsch_1545.pdf", {}),
    ("luther1545_archive_ocr.txt",
     "https://archive.org/download/1545-biblia-wittenberg/"
     "1545%20Biblia%2C%20Wittenberg_djvu.txt", {}),
]


def fetch(name, url, extra):
    """MECHANISM: one road, hashed on landing. A failure prints
    at its coordinate and stops the seat — no silent substitute."""
    req = urllib.request.Request(
        url, headers={"User-Agent": "Mozilla/5.0 research", **extra})
    data = urllib.request.urlopen(req, timeout=120).read()
    path = CORPUS / name
    path.write_bytes(data)
    print(name, len(data), hashlib.sha256(data).hexdigest())
    return path


def main():
    for name, url, extra in SEATS:
        fetch(name, url, extra)
    # MECHANISM: the Luther witness text is extracted from its
    # seated PDF by pdftotext (reading order, no -layout: the
    # two-column page interleaves under -layout, measured at
    # probe). The extraction is a derived file, hashed beside
    # its parent; the PDF remains the seat of record.
    pdf = CORPUS / "luther1545_sermon_online.pdf"
    txt = CORPUS / "luther1545_sermon_online.txt"
    subprocess.run(["pdftotext", str(pdf), str(txt)], check=True)
    data = txt.read_bytes()
    print(txt.name, len(data), hashlib.sha256(data).hexdigest())


if __name__ == "__main__":
    main()
