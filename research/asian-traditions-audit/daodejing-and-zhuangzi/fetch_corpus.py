#!/usr/bin/env python3
# =====================================================================
# 93
#
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — the house gematria doctrine, seated 2026-10-07.
#
# FETCH_CORPUS.PY — Strand B (Daoist Bench V-04), Source 3 of the
# Asian Traditions Audit Program: the corpus seat fetch.
#
# FIRST ROAD TRIED AND PRINTED: the Chinese Text Project
# (ctext.org) API returned ERR_REQUIRES_AUTHENTICATION for both
# urns (ctp:dao-de-jing, ctp:zhuangzi), and its plaintext pages
# present a connection-security bot check to this desk's curl.
# Both ctext roads therefore print NOT REACHED at their
# coordinates in CORPUS-SEAT.md, and the assignment's FALLBACK
# road seats the corpus: public-domain texts seated on
# zh.wikisource.org (the Wikisource seat of the Zhengtong /
# received editions), fetched through its public MediaWiki API.
#
#   DAODEJING — the page "道德經 (王弼本)" (老子道德經注,
#   Wang Bi recension): the page interleaves the base text with
#   Wang Bi's commentary. EXTRACTION LAW, published: a line is
#   base text iff it does not begin with ':' (commentary lines
#   are the ':'-indented {{*|...}} blocks), is not a heading,
#   template, or file line. Chapter sections are the ==N章==
#   headings (N a Chinese numeral, 一..八十一). A level-1
#   heading (=跋= and its kin) ENDS the base text: the page
#   appends two colophons (跋) and the 經典釋文 sound-gloss
#   appendix after chapter 81, and none of that is the
#   Daodejing — the first draft of this extraction absorbed
#   1,563 Han characters of it into "chapter 81"; the stop rule
#   is the correction, printed here, not hidden.
#   ZHUANGZI — the 33 pian subpages of "莊子" (Guo Xiang
#   recension as the index page's own notes print: 內篇 7 ·
#   外篇 15 · 雜篇 11 = 33). The subpages carry base text only.
#   Variant templates {{另|X|Y}} resolve to X, the main reading;
#   all other templates and file lines are dropped.
#
# No character is converted (no simplified/traditional mapping),
# normalized beyond NFC, or supplied from memory. Punctuation
# is kept in the seated text; the Han-character counts exclude
# it, by the counting law printed in CORPUS-SEAT.md.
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

CN_NUM = {"一": 1, "二": 2, "三": 3, "四": 4, "五": 5, "六": 6,
          "七": 7, "八": 8, "九": 9, "十": 10}


def cn_to_int(s):
    """Chinese chapter numeral -> int (一..九十九 forms used by
    the Wang Bi page's ==N章== headings)."""
    if s in CN_NUM:
        return CN_NUM[s]
    if "十" in s:
        a, _, b = s.partition("十")
        tens = CN_NUM[a] if a else 1
        ones = CN_NUM[b] if b else 0
        return tens * 10 + ones
    raise ValueError(s)


def fetch_wikitext(title):
    """One page's wikitext through the public MediaWiki API."""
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
    Latin carry no count. This is the counting law."""
    return sum(1 for ch in text
               if "一" <= ch <= "鿿" or "㐀" <= ch <= "䶿"
               or "豈" <= ch <= "﫿")


def extract_daodejing(wikitext):
    """Wang Bi page -> [(chapter_no, base_text)]. Lines starting
    ':' are Wang Bi's commentary and are NOT base text."""
    chapters, cur, buf = [], None, []
    for line in wikitext.splitlines():
        m = re.match(r"^==\s*([一二三四五六七八九十]+)章\s*==$", line.strip())
        if m:
            if cur is not None:
                chapters.append((cur, "".join(buf)))
            cur, buf = cn_to_int(m.group(1)), []
            continue
        if re.match(r"^=[^=]", line.strip()):
            if cur is not None and "篇" not in line:
                break  # colophons / appendix begin (post-ch.81)
            continue  # the 上篇 / 下篇 part headings are furniture
        if cur is None:
            continue
        s = line.strip()
        if not s or s.startswith(":") or s.startswith("=") \
                or s.startswith("{{") or s.startswith("[[File") \
                or s.startswith("|"):
            continue
        buf.append(s)
    if cur is not None:
        chapters.append((cur, "".join(buf)))
    return chapters


def clean_zhuangzi(wikitext):
    """One pian page -> base text. {{另|X|Y}} -> X (main reading);
    header/template blocks, categories and file lines dropped."""
    out = []
    depth = 0
    text = wikitext
    # Drop balanced {{...}} template blocks except {{另|...}}.
    res, i = [], 0
    while i < len(text):
        if text.startswith("{{另|", i):
            j = text.index("}}", i)
            inner = text[i + 4:j]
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
    for line in text.splitlines():
        s = line.strip()
        if not s or s.startswith("[[Category") or s.startswith("[[en:") \
                or s.startswith("[[fr:") or s.startswith("#"):
            continue
        out.append(s)
    return "".join(out)


PIAN = [
    ("內篇", ["逍遙遊", "齊物論", "養生主", "人間世", "德充符", "大宗師", "應帝王"]),
    ("外篇", ["駢拇", "馬蹄", "胠篋", "在宥", "天地", "天道", "天運", "刻意",
              "繕性", "秋水", "至樂", "達生", "山木", "田子方", "知北遊"]),
    ("雜篇", ["庚桑楚", "徐無鬼", "則陽", "外物", "寓言", "讓王", "盜跖",
              "說劍", "漁父", "列禦寇", "天下"]),
]


def main():
    DATA.mkdir(parents=True, exist_ok=True)
    manifest = {}

    wt = fetch_wikitext("道德經 (王弼本)")
    (DATA / "daodejing_wangbi_wikitext.txt").write_text(wt, encoding="utf-8")
    chs = extract_daodejing(wt)
    ddj = [{"chapter": n, "text": t, "han": han_count(t)} for n, t in chs]
    (DATA / "daodejing_chapters.json").write_text(
        json.dumps(ddj, ensure_ascii=False, indent=1), encoding="utf-8")
    manifest["daodejing"] = {
        "source_page": "zh.wikisource.org 道德經 (王弼本) (老子道德經注)",
        "wikitext_bytes": len(wt.encode("utf-8")),
        "wikitext_sha256": sha(wt.encode("utf-8")),
        "chapters": len(ddj),
        "chapter_numbers": [d["chapter"] for d in ddj],
        "han_total": sum(d["han"] for d in ddj),
        "han_daojing_1_37": sum(d["han"] for d in ddj if d["chapter"] <= 37),
        "han_dejing_38_81": sum(d["han"] for d in ddj if d["chapter"] >= 38),
    }
    print("DAODEJING chapters:", len(ddj),
          "han total:", manifest["daodejing"]["han_total"])

    zz = []
    for block, names in PIAN:
        for k, name in enumerate(names):
            wt = fetch_wikitext(f"莊子/{name}")
            txt = clean_zhuangzi(wt)
            zz.append({"block": block, "pian": name, "text": txt,
                       "han": han_count(txt),
                       "wikitext_bytes": len(wt.encode("utf-8")),
                       "wikitext_sha256": sha(wt.encode("utf-8"))})
            print("ZHUANGZI", block, name, han_count(txt))
    (DATA / "zhuangzi_pian.json").write_text(
        json.dumps(zz, ensure_ascii=False, indent=1), encoding="utf-8")
    manifest["zhuangzi"] = {
        "source_pages": "zh.wikisource.org 莊子/<pian> (Guo Xiang recension, 33 pian)",
        "pian": len(zz), "han_total": sum(z["han"] for z in zz),
        "han_by_block": {b: sum(z["han"] for z in zz if z["block"] == b)
                         for b, _ in PIAN},
    }
    (DATA / "manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(manifest, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()

# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
