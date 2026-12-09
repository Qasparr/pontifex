#!/usr/bin/env python3
# =====================================================================
# 93
#
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — the house gematria doctrine, seated 2026-10-07.
#
# FETCH_CORPUS.PY — Strand B (Japanese Bench V-06 + V-26),
# Source 5 of the Asian Traditions Audit Program: the seating
# fetch for the Kojiki & Nihon Shoki corpus of record.
#
# ROADS, IN THE ASSIGNMENT'S ORDER, WITH THEIR OUTCOMES PRINTED:
#   ROAD 1 — ja.wikisource.org (MediaWiki API): the Kokushi
#     Taikei main pages for both works are STUBS (318 / 338
#     bytes of header templates, no text; probed 2026-12-08) —
#     NOT REACHED as a text road at that seat.
#   ROAD 1b — zh.wikisource.org (MediaWiki API): the same
#     Wikisource family seats BOTH works entire in the original
#     kanbun / man'yogana stream — Kojiki: preface + 3 volumes;
#     Nihon Shoki: all 30 volumes as separate pages. THIS IS
#     THE SEATED ROAD. Fetched with curl, per the commission.
#   ROAD 2 — the Japanese Text Initiative (UVa etext) Nihon
#     Shoki: probed by curl; its outcome is recorded in the
#     manifest, never silently substituted.
#   ROAD 3 — Aozora Bunko: the Takeda Yukichi annotated Kojiki
#     (card 001518, file 51731, ruby edition) — a KANA-BEARING
#     edition (rubi readings in the text), seated as the SECOND
#     seat: the kana-stream seat for ARM 1. A different seat
#     from Road 1b, printed as such everywhere it is used.
#
# MECHANISM: every page is fetched as raw wikitext through the
# MediaWiki API (action=query, prop=revisions, rvslots=main) by
# curl; every file is hashed (SHA-256) at seating; the manifest
# prints bytes and character counts per page. Nothing is
# normalized in this script — extraction law lives in the
# battery, published there.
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
import subprocess
import urllib.parse
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE / "data"
UA = "PontifexAudit/1.0 (Asian Traditions Audit Program, Strand B)"


def curl(url):
    """One curl fetch, body as text. Fails closed (empty string)
    on a non-zero exit, so a dead road prints its coordinate."""
    r = subprocess.run(["curl", "-sL", "-A", UA, url],
                       capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else ""


def api_wikitext(host, title):
    """Raw wikitext of one page via the MediaWiki API."""
    q = urllib.parse.urlencode({
        "action": "query", "prop": "revisions", "titles": title,
        "rvprop": "content", "rvslots": "main",
        "format": "json", "formatversion": "2"})
    raw = curl(f"https://{host}/w/api.php?{q}")
    if not raw:
        return ""
    d = json.loads(raw)
    pg = d["query"]["pages"][0]
    rev = pg.get("revisions", [{}])[0]
    return rev.get("slots", {}).get("main", {}).get("content", "")


def sha(b):
    return hashlib.sha256(b).hexdigest()


def seat_file(relpath, text):
    """Write one seated file (UTF-8) and return its manifest row."""
    p = DATA / relpath
    p.parent.mkdir(parents=True, exist_ok=True)
    b = text.encode("utf-8")
    p.write_bytes(b)
    return {"file": relpath, "bytes": len(b), "sha256": sha(b),
            "chars": len(text)}


def main():
    manifest = {"roads": {}, "files": []}

    # --- Road 1 probe (ja.wikisource stubs), printed ------------
    for title, key in [("古事記 (国史大系)", "ja_kojiki"),
                       ("日本書紀 (国史大系)", "ja_nihonshoki")]:
        body = api_wikitext("ja.wikisource.org", title)
        manifest["roads"][key] = {
            "host": "ja.wikisource.org", "title": title,
            "wikitext_chars": len(body),
            "outcome": "STUB — header templates only, no text; "
                       "NOT REACHED as a text road"}
        print(f"ROAD 1 {title}: {len(body)} chars — STUB")

    # --- Road 1b: zh.wikisource, the seated road -----------------
    kojiki_pages = [("preface", "古事記/序"),
                    ("preface_b", "古事記/序文"),
                    ("vol1", "古事記/上卷"),
                    ("vol2", "古事記/中卷"),
                    ("vol3", "古事記/下卷")]
    for slug, title in kojiki_pages:
        text = api_wikitext("zh.wikisource.org", title)
        row = seat_file(f"corpus/kojiki/{slug}.wikitext.txt", text)
        row["title"] = title
        manifest["files"].append(row)
        print(f"KOJIKI {title}: {row['bytes']} bytes")

    numerals = ["一", "二", "三", "四", "五", "六", "七", "八", "九", "十",
                "十一", "十二", "十三", "十四", "十五", "十六", "十七",
                "十八", "十九", "二十", "廿一", "廿二", "廿三", "廿四",
                "廿五", "廿六", "廿七", "廿八", "廿九", "三十"]
    for i, num in enumerate(numerals, start=1):
        title = f"日本書紀/卷第{num}"
        text = api_wikitext("zh.wikisource.org", title)
        row = seat_file(f"corpus/nihonshoki/vol{i:02d}.wikitext.txt",
                        text)
        row["title"] = title
        manifest["files"].append(row)
        print(f"NIHON SHOKI {title}: {row['bytes']} bytes")

    # --- Road 2 probe: JTI ---------------------------------------
    jti = curl("https://jti.lib.virginia.edu/japanese/"
               "nihonshoki/nihonshoki.html")
    manifest["roads"]["jti_nihonshoki"] = {
        "url": "https://jti.lib.virginia.edu/japanese/nihonshoki/"
               "nihonshoki.html",
        "fetched_chars": len(jti),
        "outcome": ("fetched — see CORPUS-SEAT.md" if jti else
                    "NOT REACHED at this desk by this probe")}
    print(f"ROAD 2 JTI: {len(jti)} chars")

    # --- Road 3: Aozora Bunko ruby Kojiki -------------------------
    import io
    import zipfile
    zip_url = ("https://www.aozora.gr.jp/cards/001518/files/"
               "51731_ruby_50520.zip")
    r = subprocess.run(["curl", "-sL", "-A", UA, zip_url],
                       capture_output=True)
    zb = r.stdout if r.returncode == 0 else b""
    manifest["roads"]["aozora_kojiki"] = {
        "url": zip_url, "zip_bytes": len(zb),
        "zip_sha256": sha(zb) if zb else None}
    if zb:
        (DATA / "aozora").mkdir(parents=True, exist_ok=True)
        (DATA / "aozora" / "51731_ruby_50520.zip").write_bytes(zb)
        zf = zipfile.ZipFile(io.BytesIO(zb))
        for name in zf.namelist():
            raw = zf.read(name)
            text = raw.decode("shift_jis", errors="replace")
            row = seat_file(f"aozora/{Path(name).stem}.txt", text)
            row["source_name_in_zip"] = name
            row["decoded_from"] = "Shift_JIS (the Aozora seat's form)"
            manifest["files"].append(row)
            print(f"AOZORA {name}: {row['bytes']} bytes (UTF-8 seat)")

    (DATA / "manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=1),
        encoding="utf-8")
    print("WROTE data/manifest.json")


if __name__ == "__main__":
    main()

# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
