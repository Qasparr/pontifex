#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — house gematria doctrine, 2026-10-07.
#
# FETCH_CORPUS.PY — Europe Source 5, the Latin Relay. MECHANISM:
# fetches ONLY the public-domain seat: Ragg 1907 (Clarendon)
# djvu text from archive.org, which prints the Vienna Italian
# text with facing English. DOCTRINE: Pingree 1986 is NOT
# fetched as corpus — modern critical text, (c) Warburg 1986,
# exhibit quotation only (charter copyright seat, LR-18).
# The archive.org copy of Pingree that search surfaces is that
# same copyrighted edition; availability is not licence, and
# this script refuses it by design, printed not silent.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Sol in 22° 39' Sagittarius, Luna in 23° 31' Aquarius,
# dies Lunae, Moon 10 / Day 18, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# =====================================================================
import html, pathlib, re, urllib.request
HERE = pathlib.Path(__file__).resolve().parent
URL = ("https://archive.org/stream/gospelbarnabas00ragggoog/"
       "gospelbarnabas00ragggoog_djvu.txt")
def main():
    # MECHANISM: one PD fetch; unwrap the HTML <pre> OCR body.
    raw = urllib.request.urlopen(URL, timeout=120).read().decode(
        "utf-8", "ignore")
    out = HERE / "data/corpus"; out.mkdir(parents=True, exist_ok=True)
    (out / "ragg1907_djvu.txt").write_text(raw, encoding="utf-8")
    m = re.findall(r"<pre[^>]*>(.*?)</pre>", raw, re.S)
    txt = html.unescape(max(m, key=len)) if m else raw
    (out / "ragg1907.txt").write_text(txt, encoding="utf-8")
    print(f"ragg1907.txt {len(txt)} chars from {URL}")
if __name__ == "__main__":
    main()
# 93 — Live, Love, and let Love, Live.
