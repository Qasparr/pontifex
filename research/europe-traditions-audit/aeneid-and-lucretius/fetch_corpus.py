#!/usr/bin/env python3
# =====================================================================
# 93
#
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — the house gematria doctrine, seated 2026-10-07.
#
# FETCH_CORPUS.PY — Source 4 of the Europe Traditions Audit
# Program: Virgil's Aeneid and Lucretius' De Rerum Natura. The
# reproducible road of record for the corpus seat
# (CORPUS-SEAT.md):
#
#   SEATED: PerseusDL canonical-latinLit TEI, public domain.
#   Aeneid phi0690.phi003.perseus-lat2 — J. B. Greenough (ed.),
#   The Bucolics, Aeneid, and Georgics of Virgil (Boston: Ginn
#   and Company, 1881), named in the TEI header entire.
#   Lucretius phi0550.phi001.perseus-lat1 — the TEI header's
#   sourceDesc seats "Lost information" at the edition seat:
#   the editor is NOT named in the file, and this audit prints
#   that loss at its coordinate rather than guessing Munro or
#   Leonard into the seat (CORPUS-SEAT SI). The text is the
#   tradition's, public domain by age; the digitisation layer
#   is PerseusDL's.
#
#   APPARATUS, NOT SEATED: Mynors' OCT Aeneid, Munro / Leonard /
#   Bailey Lucretius — modern critical editions, exhibit
#   quotation only (charter copyright seat). The Latin Library
#   and First1KGreek's Latin kin were the named fallback roads;
#   not needed once PerseusDL seated clean first road, both
#   files entire. Reasoning: a complete machine-readable
#   witness whose header prints its provenance (or its loss)
#   beats a scraped HTML seat for counts any hand must
#   recompute.
#
# MECHANISM: download both TEI files from raw.githubusercontent
# (master), write them byte-identical under data/corpus/, and
# print bytes + SHA-256 for each.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Sol in 22° 39' Sagittarius (262° 39' ecliptical), Luna in
# 23° 27' Aquarius (323° 27' ecliptical), dies Lunae,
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
BASE = ("https://raw.githubusercontent.com/PerseusDL/"
        "canonical-latinLit/master/data/")
FILES = ["phi0690/phi003/phi0690.phi003.perseus-lat2.xml",
         "phi0550/phi001/phi0550.phi001.perseus-lat1.xml"]


def main():
    CORPUS.mkdir(parents=True, exist_ok=True)
    for rel in FILES:
        url = BASE + rel
        print(f"fetch {url}")
        with urllib.request.urlopen(url, timeout=120) as r:
            data = r.read()
        out = CORPUS / Path(rel).name
        out.write_bytes(data)
        print(f"  {out.name}: {len(data)} bytes  "
              f"sha256 {hashlib.sha256(data).hexdigest()}")


if __name__ == "__main__":
    main()

# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
