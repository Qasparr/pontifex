#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — house gematria doctrine, 2026-10-07.
#
# FETCH_CORPUS.PY — Europe Source 6, Roland and Villon.
# MECHANISM: fetches ONLY the public-domain seats, as validated
# proofread Page: wikitext from fr.wikisource.org (action=raw):
#   Roland  — Bedier 1922 (Piazza, Paris), Texte original,
#             djvu pages 26..326 step 2 (text pages; the facing
#             translation pages are NOT fetched as corpus — no
#             translation substitution, charter law);
#   Oxford  — diplomatic transcription of MS Digby 23,
#             djvu pages 1..144 (orthography witness seat);
#   Villon  — La Monnoye / Jannet Oeuvres completes (Lemerre,
#             1876), Testament djvu pages 49..128 and Lais
#             pages 35..47 (witness seat).
# Each file is the page wikitext entire, page-marked, hashed in
# CORPUS-SEAT. DOCTRINE: Gautier / Longnon / Thuasne are
# apparatus named at their seats; modern critical editions are
# exhibit quotation only and no code path seats them. A failed
# page prints at its coordinate and is counted, never skipped
# silently (gate-proof order, 2026-12-14).
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Sol in 22° 40' Sagittarius, Luna in 23° 34' Aquarius,
# dies Lunae, Moon 10 / Day 18, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# =====================================================================
import concurrent.futures
import hashlib
import pathlib
import urllib.parse
import urllib.request

HERE = pathlib.Path(__file__).resolve().parent
BASE = "https://fr.wikisource.org/w/index.php?title={}&action=raw"
UA = {"User-Agent": "PontifexAudit/6 (Europe Traditions Source 6; "
                    "public-domain corpus seat)"}

# MECHANISM: (output file, djvu index title, page range).
# Ranges are the transclusion ranges printed on the Wikisource
# work pages themselves (Texte: from=26 to=326 step=2; Oxford
# transcription: from=1 to=144; Grand Testament: from=49
# to=128; Le Lais: from=35 to=47) — read off the seats, not
# guessed.
SEATS = [
    ("roland_bedier1922_pages.txt",
     "Page:Bedier - La Chanson de Roland.djvu/", range(26, 327, 2)),
    ("roland_oxford_transcription_pages.txt",
     "Page:La Chanson de Roland - MS Oxford.djvu/", range(1, 145)),
    ("villon_testament_jannet1876_pages.txt",
     "Page:Œuvres complètes de François Villon.djvu/", range(49, 129)),
    ("villon_lais_jannet1876_pages.txt",
     "Page:Œuvres complètes de François Villon.djvu/", range(35, 48)),
]


def fetch_page(title):
    # MECHANISM: one raw-wikitext fetch; failure returns the
    # error string so the caller prints it at its coordinate.
    url = BASE.format(urllib.parse.quote(title, safe=":/"))
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=90) as r:
        return r.read().decode("utf-8", "replace")


def main():
    out = HERE / "data" / "corpus"
    out.mkdir(parents=True, exist_ok=True)
    for fname, prefix, pages in SEATS:
        # MECHANISM (repair, marked never vanished): the first
        # sequential run over 388 pages outran the shell yield
        # and was stopped with no file landed; pages now fetch
        # 8-wide and are re-seated in page order entire.
        def one(n):
            title = prefix + str(n)
            try:
                return n, title, fetch_page(title), None
            except Exception as e:  # failure at its coordinate
                return n, title, f"[[FETCH FAILURE page {n}: {e!r}]]", repr(e)
        with concurrent.futures.ThreadPoolExecutor(8) as ex:
            got = sorted(ex.map(one, pages))
        failures = [(n, e) for n, _t, _b, e in got if e]
        chunks = [f"\n===== {t} =====\n{b}" for _n, t, b, _e in got]
        text = "".join(chunks)
        (out / fname).write_text(text, encoding="utf-8")
        digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
        print(f"{fname}: {len(list(pages))} pages, "
              f"{len(text.encode('utf-8'))} bytes, sha256 {digest}, "
              f"failures {failures}")


if __name__ == "__main__":
    main()

# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
