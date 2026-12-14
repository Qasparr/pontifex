#!/usr/bin/env python3
# =====================================================================
# 93
#
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — the house gematria doctrine, seated 2026-10-07.
#
# FETCH_CORPUS.PY — Source 3 of the Europe Traditions Audit
# Program: the Septuagint. The reproducible road of record for
# the corpus seat (CORPUS-SEAT.md):
#
#   SEATED: H. B. Swete, The Old Testament in Greek according to
#   the Septuagint (Cambridge, 1887-1894; Vol. I Genesis-IV Kings
#   4th ed. 1909 repr. 1925; Vol. II I Chronicles-Tobit 3rd ed.
#   1907; Vol. III Hosea-IV Maccabees 4th ed. 1912 repr. 1930) —
#   public domain entire — in the machine-readable word-list
#   form of eliranwong/LXX-Swete-1930 (GitHub, master), whose
#   README names its source (Pasquale Amicarelli's compilation,
#   from the public-domain archive.org scans of Swete's three
#   volumes) and whose repository licence is GPL-3.0 for the
#   digitisation layer. Two files seat: the versification index
#   (word-number -> book.chapter:verse) and the word list with
#   punctuation. The transliteration file and the
#   without-punctuation twin do NOT seat — named here, reasoning:
#   the audit runs on the Greek letters with their punctuation
#   seats visible; a transliteration is a second filter and
#   never enters this source's streams.
#
#   APPARATUS, NOT SEATED: Rahlfs 1935 (and Rahlfs-Hanhart 2006,
#   the Goettingen editions) — modern critical-edition layer,
#   exhibit quotation only (charter copyright seat). The
#   CenterBLC LXX Text-Fabric dataset (Rahlfs-based,
#   morphologically tagged) is the named apparatus cross-check
#   road; First1KGreek/Perseus carry only partial LXX books and
#   were not needed once a complete public-domain witness
#   seated. Reasoning for preferring Swete: a complete
#   public-domain witness entire beats a tagged modern edition
#   for a corpus seat; Swete's diplomatic method (Vaticanus in
#   the main) prints on the seat so every count is scoped.
#
# MECHANISM: download the two CSVs from raw.githubusercontent
# (master), write them byte-identical under data/corpus/, and
# print bytes + SHA-256 for each, so the seat in CORPUS-SEAT.md
# is recomputable by any hand that runs this file.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Sol in 22° 39' Sagittarius (262° 39' ecliptical), Luna in
# 23° 21' Aquarius (323° 21' ecliptical), dies Lunae,
# Moon 10 / Day 18 of 28, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# =====================================================================

import hashlib
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
CORPUS = HERE / "data" / "corpus"
BASE = ("https://raw.githubusercontent.com/eliranwong/"
        "LXX-Swete-1930/master/")
FILES = ["00-Swete_versification.csv",
         "01-Swete_word_with_punctuations.csv"]


def main():
    CORPUS.mkdir(parents=True, exist_ok=True)
    for name in FILES:
        url = BASE + name
        print(f"fetch {url}")
        with urllib.request.urlopen(url, timeout=120) as r:
            data = r.read()
        out = CORPUS / name
        out.write_bytes(data)
        print(f"  {name}: {len(data)} bytes  "
              f"sha256 {hashlib.sha256(data).hexdigest()}")


if __name__ == "__main__":
    main()

# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
