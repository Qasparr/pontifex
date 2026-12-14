#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — the house gematria doctrine, seated 2026-10-07.
#
# FETCH_CORPUS.PY — Homer Source 1, Europe Traditions.
# MECHANISM: curl-equivalent fetch (urllib) of the PerseusDL
# canonical-greekLit TEI for Iliad (tlg0012.tlg001.perseus-grc2,
# Monro-Allen Editio Tertia) and Odyssey (tlg0012.tlg002.
# perseus-grc2, Allen 1919) from GitHub raw; SHA-256 printed at
# seating. DOCTRINE: the Greek is seated, never a translation
# silently substituted; a failed road prints its coordinate.
# The strike's actual fetch ran by curl 2026-12-14 (CORPUS-SEAT);
# this script is the reproducible road of record.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Sol in 22° 38' Sagittarius, Luna in 23° 10' Aquarius, dies
# Lunae, Moon 10 / Day 18 of 28, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# =====================================================================
import hashlib
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
FILES = {
    "tlg0012.tlg001.perseus-grc2.xml":
        "https://raw.githubusercontent.com/PerseusDL/"
        "canonical-greekLit/master/data/tlg0012/tlg001/"
        "tlg0012.tlg001.perseus-grc2.xml",
    "tlg0012.tlg002.perseus-grc2.xml":
        "https://raw.githubusercontent.com/PerseusDL/"
        "canonical-greekLit/master/data/tlg0012/tlg002/"
        "tlg0012.tlg002.perseus-grc2.xml",
}


def main():
    out = HERE / "data" / "corpus"
    out.mkdir(parents=True, exist_ok=True)
    for name, url in FILES.items():
        data = urllib.request.urlopen(url).read()
        (out / name).write_bytes(data)
        print(name, len(data), hashlib.sha256(data).hexdigest())


if __name__ == "__main__":
    main()

# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
