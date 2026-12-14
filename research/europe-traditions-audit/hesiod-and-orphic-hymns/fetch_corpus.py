#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — the house gematria doctrine, seated 2026-10-07.
#
# FETCH_CORPUS.PY — Source 2 of the Europe Traditions Audit
# Program: Hesiod's Theogony (with Works and Days as witness seat)
# and the Orphic Hymns.
#
# MECHANISM: two roads, printed honestly.
#   Road A (Hesiod): PerseusDL canonical-greekLit TEI from GitHub
#     raw — Theogony tlg0020.tlg001.perseus-grc2 and Works and
#     Days tlg0020.tlg002.perseus-grc2, both on Evelyn-White's
#     Loeb edition (1914, public domain; TEI CC BY-SA).
#   Road B (Orphic Hymns): PerseusDL canonical-greekLit carries
#     NO Orphica seat (data/tlg0579 returns 404, checked
#     2026-12-14) and First1KGreek seats only tlg0579.tlg010
#     Fragmenta (Diels 1922), not the Hymns. The Hymns therefore
#     seat from Greek Wikisource's proofread transcription of
#     Eugen Abel's Orphica (Leipzig, 1885, public domain),
#     fetched page by page through the MediaWiki parse API:
#     the index page's 88 entries (proem to Musaeus + 87 hymns)
#     in order, each hymn's rendered poem lines extracted, verse
#     numerals and page furniture stripped, title and fumigation
#     rubric kept as metadata lines. Output seated entire at
#     data/corpus/orphic-hymns-abel1885.txt and hashed.
# DOCTRINE: the Greek is seated, never a translation silently
# substituted; a failed road prints its coordinate (Road B's
# Perseus 404 is printed in CORPUS-SEAT.md, not hidden).
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Sol in 22° 38' Sagittarius (262° 38' ecliptical), Luna in
# 23° 14' Aquarius (323° 14' ecliptical), dies Lunae,
# Moon 10 / Day 18 of 28, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# =====================================================================
import hashlib
import html as html_mod
import json
import re
import urllib.parse
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "data" / "corpus"
UA = {"User-Agent": "Mozilla/5.0 (Europe Traditions Audit; "
                    "corpus seating)"}

HESIOD = {
    "tlg0020.tlg001.perseus-grc2.xml":
        "https://raw.githubusercontent.com/PerseusDL/"
        "canonical-greekLit/master/data/tlg0020/tlg001/"
        "tlg0020.tlg001.perseus-grc2.xml",
    "tlg0020.tlg002.perseus-grc2.xml":
        "https://raw.githubusercontent.com/PerseusDL/"
        "canonical-greekLit/master/data/tlg0020/tlg002/"
        "tlg0020.tlg002.perseus-grc2.xml",
}


def get(url):
    """MECHANISM: one fetch road for every seat; bytes returned
    raw so hashes are of what actually arrived."""
    req = urllib.request.Request(url, headers=UA)
    return urllib.request.urlopen(req).read()


def fetch_hesiod():
    for name, url in HESIOD.items():
        data = get(url)
        (OUT / name).write_bytes(data)
        print(name, len(data), hashlib.sha256(data).hexdigest())


def clean_line(fragment):
    """MECHANISM: strip verse-numeral spans (the blue float-right
    5/10/15... furniture) and all remaining tags from one poem
    line; unescape entities; collapse whitespace."""
    fragment = re.sub(
        r'<span style="float:right[^"]*"[^>]*>.*?</span>', "",
        fragment, flags=re.S)
    fragment = re.sub(r"<[^>]+>", "", fragment)
    return re.sub(r"\s+", " ",
                  html_mod.unescape(fragment)).strip()


def fetch_orphic():
    # MECHANISM: the index page names the 88 seats in order
    # (proem + 87 hymns); the order is the edition's, taken as
    # seated, never re-sorted by this desk.
    index_raw = get(
        "https://el.wikisource.org/w/index.php?title="
        + urllib.parse.quote("Ορφικοί_ύμνοι")
        + "&action=raw").decode("utf-8")
    links = re.findall(
        r"\[\[(Ορφικοί ύμνοι/[^|\]]+)\|([^\]]+)\]\]", index_raw)
    print(f"orphic index entries: {len(links)}")
    out_lines = [
        "# ORPHIC HYMNS — Greek text as seated",
        "# Edition of record: Eugen Abel (ed.), Orphica "
        "(Leipzig, 1885), public domain.",
        "# Transcription of record: Greek Wikisource proofread "
        "pages (Orphica djvu), CC BY-SA,",
        "# fetched via MediaWiki parse API 2026-12-14 by "
        "fetch_corpus.py.",
        "# Format: '@@ <n> <title>' heads each seat (0 = proem "
        "to Musaeus; 1-87 = the hymns);",
        "# '@fumigation <rubric>' where the edition seats one; "
        "then the verse lines entire.",
    ]
    manifest = []
    for i, (page, title) in enumerate(links):
        api = ("https://el.wikisource.org/w/api.php?action=parse"
               "&prop=text&format=json&disabletoc=1&page="
               + urllib.parse.quote(page))
        doc = json.loads(get(api).decode("utf-8"))
        rendered = doc["parse"]["text"]["*"]
        # Title + fumigation rubric ride in the header chapter
        # span; keep them as metadata, never as verse.
        chapter = re.search(
            r'id="ws-chapter">(.*?)</span>', rendered, flags=re.S)
        if not chapter:
            # One seat (Sabazios) heads without the ws-chapter
            # span; its rubric rides in the header_title cell.
            # (the class name arrives entity-encoded:
            # header&#95;title — the .{0,6} spans the encoding)
            chapter = re.search(
                r'header.{0,6}title">.*?<br\s*/>(.*?)</td>',
                rendered, flags=re.S)
        chapter = (clean_line(chapter.group(1))
                   if chapter else title)
        fumigation = ""
        if ", θυμίαμα" in chapter:
            title_part, fumigation = chapter.split(
                ", θυμίαμα", 1)
            chapter = title_part.strip()
            fumigation = "θυμίαμα" + fumigation
        poem = re.search(
            r'<div class="prp-pages-output"[^>]*>(.*?)'
            r'(?:<div class="printfooter"|$)',
            rendered, flags=re.S)
        body = poem.group(1) if poem else ""
        # MECHANISM: poem lines are <br>-separated inside
        # div.poem; page-number spans and empty furniture drop.
        body = re.sub(r'<span class="pagenum"[^>]*>.*?</span>',
                      "", body, flags=re.S)
        raw_lines = re.split(r"<br\s*/?>", body)
        lines = []
        for frag in raw_lines:
            line = clean_line(frag)
            if line:
                lines.append(line)
        out_lines.append(f"@@ {i} {chapter}")
        if fumigation:
            out_lines.append(f"@fumigation {fumigation.strip()}")
        out_lines.extend(lines)
        manifest.append({"n": i, "page": page, "title": chapter,
                         "fumigation": fumigation.strip(),
                         "lines": len(lines)})
        print(i, chapter, len(lines), "lines")
    text = "\n".join(out_lines) + "\n"
    target = OUT / "orphic-hymns-abel1885.txt"
    target.write_text(text, encoding="utf-8")
    data = target.read_bytes()
    print(target.name, len(data),
          hashlib.sha256(data).hexdigest())
    (OUT / "orphic-hymns-manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=1),
        encoding="utf-8")


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    fetch_hesiod()
    fetch_orphic()


if __name__ == "__main__":
    main()

# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
