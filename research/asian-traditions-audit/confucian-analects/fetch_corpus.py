#!/usr/bin/env python3
# =====================================================================
# 93
#
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — the house gematria doctrine, seated 2026-10-07.
#
# FETCH_CORPUS.PY — Strand B (Confucian Bench V-05), Source 4 of
# the Asian Traditions Audit Program: the corpus seat fetch.
# Machinery carried entire from Source 3's fetch_corpus.py
# (Daoist Bench V-04), adapted to the Analects' page shape.
#
# FIRST ROAD TRIED AND PRINTED: the Chinese Text Project
# (ctext.org) API returned ERR_REQUIRES_AUTHENTICATION for
# urn=ctp:analects on 2026-12-08, exactly as it did for Source
# 3's two urns; its plaintext pages present the same
# connection-security bot check Source 3 printed. Both ctext
# roads therefore print NOT REACHED at their coordinates in
# CORPUS-SEAT.md — the desk does not bypass any bot check — and
# the road that worked for Source 3 seats the corpus:
# public-domain texts seated on zh.wikisource.org, fetched
# through its public MediaWiki API.
#
#   ANALECTS — the 20 pian subpages of "論語" (the received
#   text as Wikisource seats it; its index page's own notes
#   print: 今本《論語》共計20篇，1.2万字 — "the present text:
#   20 pian in all, 12,000 characters" — the round-number claim
#   the counted seat is printed beside). EXTRACTION LAW,
#   published: a pian page's sections are its numbered section
#   blocks, each opened by a line
#       <div id="〈pian-numeral〉之〈n〉" ...>'''〈…〉'''</div>
#   (a trailing <div id="section_SpokenWikisource_ext"> audio
#   block on some pages is furniture, not a section, and is
#   excluded by the numeral pattern). Within a section:
#   <ref>…</ref> notes are dropped entire; variant templates
#   {{另|X|Y}} and {{另2|X|Y}} resolve to X, the main reading
#   (Source 3's law); all other templates are dropped;
#   wikilinks [[X|Y]] resolve to Y, [[X]] to X; the header
#   template, the 註疏 link line, <onlyinclude> tags and HTML
#   tags carry no text. No character is converted (no
#   simplified/traditional mapping), normalized beyond NFC, or
#   supplied from memory.
#
#   THE DINGZHOU BAMBOO ANALECTS (定州漢墓竹簡《論語》): no
#   clean machine-readable road was seated at this desk — it
#   prints NOT REACHED in CORPUS-SEAT.md at its coordinate and
#   is never reconstructed.
#
# Punctuation is kept in the seated text; the Han-character
# counts exclude it, by the counting law printed in
# CORPUS-SEAT.md (Source 3's law, unchanged).
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# 2026-12-08 e.v. — the program's date face for 2026-12-08.
# Scientific Illuminism — Method of Science, Aim of Religion
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# =====================================================================

import hashlib
import json
import re
import urllib.parse
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE / "data" / "corpus"
API = "https://zh.wikisource.org/w/api.php"

PIAN = ["學而第一", "爲政第二", "八佾第三", "里仁第四", "公冶長第五",
        "雍也第六", "述而第七", "泰伯第八", "子罕第九", "鄉黨第十",
        "先進第十一", "顏淵第十二", "子路第十三", "憲問第十四",
        "衞靈公第十五", "季氏第十六", "陽貨第十七", "微子第十八",
        "子張第十九", "堯曰第二十"]


def fetch_wikitext(title):
    """One page's wikitext through the public MediaWiki API
    (Source 3's fetch, unchanged)."""
    q = urllib.parse.urlencode({
        "action": "query", "prop": "revisions", "rvprop": "content",
        "rvslots": "main", "format": "json", "titles": title})
    req = urllib.request.Request(API + "?" + q,
                                 headers={"User-Agent": "pontifex-research/1.0"})
    d = json.load(urllib.request.urlopen(req))
    for p in d["query"]["pages"].values():
        return p["revisions"][0]["slots"]["main"]["*"]
    raise RuntimeError(title)


def sha(b):
    return hashlib.sha256(b).hexdigest()


def han_count(text):
    """Han characters only (CJK Unified Ideographs + Ext A +
    compatibility ideographs) — punctuation, whitespace and
    Latin carry no count. Source 3's counting law, unchanged."""
    return sum(1 for ch in text
               if "一" <= ch <= "鿿" or "㐀" <= ch <= "䶿"
               or "豈" <= ch <= "﫿")


def clean_fragment(text):
    """One section's raw wikitext -> base text, under the
    extraction law printed in the header."""
    text = re.sub(r"<ref[^>]*>.*?</ref>", "", text, flags=re.S)
    text = re.sub(r"<ref[^>]*/>", "", text)
    # Variant templates {{另|X|Y}} / {{另2|X|Y}} -> X (main reading);
    # all other balanced {{...}} templates dropped entire.
    res, i = [], 0
    while i < len(text):
        if text.startswith("{{另2|", i) or text.startswith("{{另|", i):
            j = text.index("}}", i)
            inner = text[i:text.index("|", i) + 1:j]
            inner = text[i + (5 if text.startswith("{{另2|", i) else 4):j]
            res.append(inner.split("|")[0])
            i = j + 2
        elif text.startswith("{{", i):
            d, j = 1, i + 2
            while j < len(text) and d:
                if text.startswith("{{", j):
                    d += 1; j += 2
                elif text.startswith("}}", j):
                    d -= 1; j += 2
                else:
                    j += 1
            i = j
        else:
            res.append(text[i]); i += 1
    text = "".join(res)
    text = re.sub(r"\[\[(?:[^\]|]*)\|([^\]]*)\]\]", r"\1", text)
    text = re.sub(r"\[\[([^\]]*)\]\]", r"\1", text)
    text = re.sub(r"<[^>]+>", "", text)
    text = text.replace("'''", "").replace("''", "")
    return "".join(s.strip() for s in text.splitlines() if s.strip())


SECTION_RE = re.compile(
    r'<div id="([一二三四五六七八九十]+之[一二三四五六七八九十]+)"')


def extract_pian(wikitext):
    """One pian page -> [(section_label, base_text)] in page
    order. Sections open at the numbered <div> lines printed in
    the header; text before the first section (header template,
    註疏 link) carries no section and is dropped."""
    parts = SECTION_RE.split(wikitext)
    # parts: [pre, label1, body1, label2, body2, ...]; a body
    # runs to the next section div (the split consumed it).
    sections = []
    for k in range(1, len(parts) - 1, 2):
        label, body = parts[k], parts[k + 1]
        # The split consumed the div's '<div id="…"' head; the
        # body still opens with the tag's tail
        # (style="…">'''label'''</div>) — cut through the first
        # </div>. (First-draft correction, printed: without this
        # cut the label characters and tag tail leaked into every
        # section's text, inflating the count by the labels'
        # Han characters — a false total of 18,005; marked here,
        # never vanished, exactly as Source 3 marked its own
        # colophon absorption.)
        if "</div>" in body[:120]:
            body = body.split("</div>", 1)[1]
        # A body may still contain the SpokenWikisource audio
        # div or trailing furniture after a <div ...> remnant:
        # cut at the first remaining '<div' that is not text.
        body = body.split('<div id="section_')[0]
        txt = clean_fragment(body)
        if txt:
            sections.append((label, txt))
    return sections


def main():
    DATA.mkdir(parents=True, exist_ok=True)
    manifest = {}
    index_wt = fetch_wikitext("論語")
    (DATA / "analects_index_wikitext.txt").write_text(
        index_wt, encoding="utf-8")
    manifest["index_page"] = {
        "source_page": "zh.wikisource.org 論語 (index)",
        "wikitext_bytes": len(index_wt.encode("utf-8")),
        "wikitext_sha256": sha(index_wt.encode("utf-8")),
        "index_note": "今本《論語》共計20篇，1.2万字 (the index "
                      "page's own notes, as seated)"}
    pian = []
    for name in PIAN:
        wt = fetch_wikitext(f"論語/{name}")
        secs = extract_pian(wt)
        pian.append({
            "pian": name,
            "sections": [{"label": lab, "text": t,
                          "han": han_count(t)} for lab, t in secs],
            "section_count": len(secs),
            "han": sum(han_count(t) for _, t in secs),
            "wikitext_bytes": len(wt.encode("utf-8")),
            "wikitext_sha256": sha(wt.encode("utf-8"))})
        print("ANALECTS", name, "sections:", len(secs),
              "han:", pian[-1]["han"])
    (DATA / "analects_pian.json").write_text(
        json.dumps(pian, ensure_ascii=False, indent=1),
        encoding="utf-8")
    manifest["analects"] = {
        "source_pages": "zh.wikisource.org 論語/<pian> (the "
                        "received text, 20 pian)",
        "pian": len(pian),
        "sections_total": sum(p["section_count"] for p in pian),
        "han_total": sum(p["han"] for p in pian),
        "han_by_pian": {p["pian"]: p["han"] for p in pian},
        "sections_by_pian": {p["pian"]: p["section_count"]
                             for p in pian}}
    (DATA / "manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=1),
        encoding="utf-8")
    print(json.dumps(manifest, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()

# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
