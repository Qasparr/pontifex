#!/usr/bin/env python3
# 93
# Epigraph: "Method of Science, Aim of Religion."
# FETCH_WIKISOVRCE_PRINCE.PY — land Detmold (1882) and Thomson (1910)
# Prince chapter texts from Wikisource (public domain) as plain chapter
# files for the frozen ABC battery.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XXI day of December, Dies Lunae, Sol in Sagittario, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
#
# MECHANISM: MediaWiki parse API (prop=text) per chapter page; strip
# style blocks and tags; keep lines from the chapter heading onward, so
# Wikisource navigation/header apparatus never enters the corpus. Each
# chapter is written under a normalized "CHAPTER <roman>." marker with
# the edition's own heading/title lines preserved beneath it — the same
# corpus definition as the seated Ricci/Marriott Gutenberg strikes
# (chapter title included, dedication/introduction excluded).
# DOCTRINE: public-domain texts only; hashes seated in audit.json by the
# runner; a chapter that fails to parse stops the fetch loud, never
# silently shortens the corpus.
# Inputs: Wikisource chapter pages (Detmold vol. II; Hill Thomson).
# Processes: fetch 26+26 pages, strip apparatus, normalize markers.
# Outputs: data/prince-detmold-en.txt, data/prince-thomson-en.txt.
# Tolerances: exactly 26 chapters each or the script raises.
import html
import json
import pathlib
import re
import urllib.parse
import urllib.request

BASE = pathlib.Path(__file__).parent
ROMAN = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X",
         "XI", "XII", "XIII", "XIV", "XV", "XVI", "XVII", "XVIII", "XIX",
         "XX", "XXI", "XXII", "XXIII", "XXIV", "XXV", "XXVI"]
SOURCES = {
    # Detmold chapters are transcluded from scanned pages; rendered HTML
    # is the proofread text. Heading line: "CHAPTER III." + title line.
    "prince-detmold-en.txt": (
        "The Historical, Political, and Diplomatic Writings of Niccolo "
        "Machiavelli/Volume 2/The Prince/Chapter {n}",
        r"^CHAPTER [IVX]+\.$",
    ),
    # Thomson heading line: "Chapter XVIII: How Princes Should Keep Faith"
    # (chapter XXVI wraps over two lines; both kept).
    "prince-thomson-en.txt": (
        "The Prince (Hill Thomson)/Chapter {roman}",
        r"^Chapter [IVX]+:",
    ),
}


def fetch_lines(title):
    """Rendered chapter page -> stripped text lines (apparatus included)."""
    params = {"action": "parse", "page": title, "prop": "text",
              "format": "json", "formatversion": 2, "disabletoc": 1}
    url = "https://en.wikisource.org/w/api.php?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 research"})
    page_html = json.load(urllib.request.urlopen(req, timeout=30))["parse"]["text"]
    page_html = re.sub(r"<style.*?</style>", "", page_html, flags=re.S)
    text = html.unescape(re.sub(r"<[^>]+>", "\n", page_html))
    return [ln.strip() for ln in text.splitlines() if ln.strip()]


def chapter_body(lines, heading_re, label):
    """Lines from the LAST heading match onward.

    MECHANISM: the heading also appears in Wikisource header apparatus
    near the top; the body heading is the last occurrence before prose.
    For Thomson the apparatus repeats the heading twice, body third.
    Taking the last match that is followed by prose-length lines seats
    the body; verified per chapter by minimum length below.
    """
    hits = [i for i, ln in enumerate(lines) if re.match(heading_re, ln)]
    if not hits:
        raise ValueError(f"{label}: no chapter heading found")
    # Body heading = LAST hit: Wikisource apparatus repeats the heading
    # above the body (Thomson twice), Detmold prints it once in the body.
    # Verified on chapters I/II/III/XVIII/XXVI of both editions; the
    # '[ edit ]' marker lines after Thomson headings are stripped.
    i = hits[-1]
    return [ln for ln in lines[i:] if ln not in ("[", "edit", "]")]


def detmold_ch16_repair():
    """Repair Detmold ch. XVI opening dropped by Wikisource transclusion.

    MECHANISM: Page 64 of the scan index lacks the <section begin="Ch16">
    tag, so the chapter page renders only from page 65 (mid-sentence).
    The opening (heading through "...becomes conscious of") is taken from
    the same proofread Page:64 wikitext, templates stripped, and seated
    before the rendered remainder. Same edition, same proofread layer —
    a transclusion repair, not a second translation. Proofread noise in
    the source (e.g. "Snare" for "injure", "heridtary" ch. II) is kept
    as seated and named in the Revision, never silently corrected.
    """
    title = ("Page:The historical, political, and diplomatic writings of "
             "Niccolo Machiavelli (IA cu31924014665909).pdf/64")
    params = {"action": "parse", "page": title, "prop": "wikitext",
              "format": "json", "formatversion": 2}
    url = "https://en.wikisource.org/w/api.php?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 research"})
    wikitext = json.load(urllib.request.urlopen(req, timeout=30))["parse"]["wikitext"]
    opening = wikitext.split("CHAPTER XVI.", 1)[1]
    opening = re.sub(r"\{\{c\|\{\{larger\|", "", opening)
    opening = re.sub(r"\{\{[a-z]+\|", "", opening)   # {{c| {{sc| wrappers
    opening = opening.replace("}}", "").replace("<noinclude></noinclude>", "")
    lines = [ln.strip() for ln in opening.splitlines() if ln.strip()]
    return ["CHAPTER XVI."] + lines


def main():
    for filename, (title_tmpl, heading_re) in SOURCES.items():
        chapters = []
        for idx, roman in enumerate(ROMAN, start=1):
            title = title_tmpl.format(n=idx, roman=roman)
            if filename == "prince-detmold-en.txt" and idx == 16:
                # Transclusion drops the opening; repair from Page:64,
                # remainder from the rendered chapter page (see repair fn).
                rest = fetch_lines(title)
                # Rendered remainder starts at the first prose line after
                # the header apparatus (line 17 in the seated fetch).
                start = next(i for i, ln in enumerate(rest)
                             if ln.startswith("this and attempts"))
                body = detmold_ch16_repair() + rest[start:]
            else:
                body = chapter_body(fetch_lines(title), heading_re, title)
            if sum(len(ln) for ln in body) < 400:
                raise ValueError(f"{title}: body suspiciously short")
            # Normalized marker only where the body heading is not already
            # "CHAPTER <roman>." (Detmold); the runner excludes the marker/
            # heading line and seats the title, matching the Ricci corpus.
            prefix = "" if re.match(r"^CHAPTER [IVX]+\.$", body[0]) else f"CHAPTER {roman}.\n"
            chapters.append(prefix + "\n".join(body))
            print(filename, roman, sum(len(ln) for ln in body), "chars")
        out = BASE / "data" / filename
        out.write_text("\n\n".join(chapters) + "\n", encoding="utf-8")
        print("wrote", out, len(chapters), "chapters")


if __name__ == "__main__":
    main()
# 93 — Live, Love, and let Love, Live.
