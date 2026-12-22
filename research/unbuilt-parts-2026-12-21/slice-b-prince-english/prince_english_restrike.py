#!/usr/bin/env python3
# 93
# Epigraph: "Method of Science, Aim of Religion."
# PRINCE_ENGLISH_RESTRIKE.PY — build the unbuilt part: Marriott (1908),
# Detmold (1882) and Thomson (1910) English Prince re-strikes under the
# frozen ABC battery, with Ricci (1909) and Italian re-verified through
# the generalized bilingual differential instrument.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XXI day of December, Dies Lunae, Sol in Sagittario, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
#
# MECHANISM: corpus definition identical to the seated Prince MAGVS
# strike — 26 chapters, "CHAPTER <roman>" heading excluded, chapter
# title included, dedication/introduction/appended works excluded.
# Marriott Gutenberg #1232 carries translator footnotes as indented
# "[n]" paragraphs inside chapters; Ricci's seated corpus carries none.
# Primary Marriott strike therefore excludes footnote paragraphs (they
# are apparatus, not translated text); a raw sensitivity strike with
# footnotes seated is reported beside it, never hidden. Detmold and
# Thomson Wikisource chapter pages carry no footnote apparatus.
# The generalized instrument must first REPRODUCE the seated Ricci and
# Italian numbers exactly (notes/modal/TVD/verdict) or the runner stops:
# a differential instrument that cannot re-strike its own reference
# seats nothing.
# DOCTRINE: floor unmoved (TVD >= 0.05); honest verdict per translation;
# falsifier of the Prince MAGVS ("re-strike on Marriott") discharged
# whichever way it lands.
# Inputs: data/prince-{marriott,detmold,thomson}-en.txt (public domain);
# seated Ricci/Italian corpora in ../../machiavelli-prince-magvs/data/.
# Processes: parse 26 chapters each, frozen battery, differentials vs
# Italian (mother tongue) and vs Ricci (seated English), weighings.
# Outputs: audit.json + printed table. Tolerances: exact counts;
# reproduction check exact on notes, TVD to 4dp, verdict identical.
import hashlib
import html
import json
import pathlib
import re

from bilingual_differential import audit_chapters, differential, weigh

BASE = pathlib.Path(__file__).parent
SEATED = BASE.parents[1] / "machiavelli-prince-magvs"
ROMAN = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X",
         "XI", "XII", "XIII", "XIV", "XV", "XVI", "XVII", "XVIII", "XIX",
         "XX", "XXI", "XXII", "XXIII", "XXIV", "XXV", "XXVI"]


def split_marked(text):
    """Split on 'CHAPTER <roman>.' marker lines in seated order I..XXVI.

    MECHANISM: markers must appear exactly once each, in order; the
    marker line is excluded, everything after it (title first) seated.
    Thomson's 'Chapter <roman>: <title>' line has its prefix stripped so
    only the title seats, matching the Ricci corpus definition.
    """
    lines = text.splitlines()
    chapters, current, expect = [], None, 0
    for ln in lines:
        # Marriott XVIII heading carries a footnote marker: CHAPTER XVIII.[1]
        m = re.match(r"^CHAPTER ([IVX]+)\.(?:\[\d+\])?$", ln.strip())
        if m and expect < 26 and m.group(1) == ROMAN[expect]:
            if current is not None:
                chapters.append("\n".join(current))
            current, expect = [], expect + 1
            continue
        if current is not None:
            ln = re.sub(r"^Chapter [IVX]+:\s*", "", ln)
            current.append(ln)
    if current is not None:
        chapters.append("\n".join(current))
    if len(chapters) != 26:
        raise ValueError(f"expected 26 chapters, parsed {len(chapters)}")
    return chapters


def marriott_chapters(strip_footnotes=True):
    """Marriott Gutenberg #1232: chapters I-XXVI only.

    MECHANISM: body runs from the first 'CHAPTER I.' line (contents and
    introduction above it excluded) to the appended 'DESCRIPTION OF THE
    METHODS...' work after chapter XXVI. Footnote paragraphs (indented
    '[n]' blocks) stripped for the primary strike, kept for sensitivity.
    """
    text = (BASE / "data/prince-marriott-en.txt").read_text(encoding="utf-8-sig")
    body = text.split("\nCHAPTER I.\n", 1)[1]
    body = body.split("\nDESCRIPTION OF THE METHODS", 1)[0]
    chapters = split_marked("CHAPTER I.\n" + body)
    if strip_footnotes:
        chapters = [
            re.sub(r"\n \[(\d+)\] .*?(?=\n\n|\Z)", "", ch, flags=re.S)
            for ch in chapters
        ]
    return chapters


def seated_chapters():
    """Ricci English + Italian, parsed exactly as the seated instrument."""
    en = (SEATED / "data/prince-ricci-en.txt").read_text(encoding="utf-8-sig")
    en_body = en.split("CHAPTER I", 1)[1].split("\nTHE END", 1)[0]
    en_chapters = re.split(r"\nCHAPTER (?:[IVX]+)\b", en_body)[:26]
    it_html = (SEATED / "data/principe-it.html").read_text(
        encoding="utf-8", errors="ignore")
    it = re.sub(r"<script.*?</script>|<style.*?</style>", "", it_html, flags=re.S)
    it = html.unescape(re.sub(r"<[^>]+>", " ", it))
    it_body = re.split(r"Capitolo I\b", it, 1)[1]
    it_chapters = re.split(r"Capitolo (?:[IVX]+)\b", it_body)[:26]
    return en_chapters, it_chapters


def main():
    corpora = {}
    en_ch, it_ch = seated_chapters()
    corpora["italian_reference"] = audit_chapters(it_ch, "it")
    corpora["ricci_1909"] = audit_chapters(en_ch, "en")
    corpora["marriott_1908"] = audit_chapters(marriott_chapters(True), "en")
    corpora["marriott_1908_raw_footnotes"] = audit_chapters(
        marriott_chapters(False), "en")
    for name, fname in (("detmold_1882", "prince-detmold-en.txt"),
                        ("thomson_1910", "prince-thomson-en.txt")):
        text = (BASE / "data" / fname).read_text(encoding="utf-8")
        corpora[name] = audit_chapters(split_marked(text), "en")

    # Reproduction gate: generalized instrument vs seated audit.json.
    seated = json.loads((SEATED / "audit.json").read_text())
    repro = {}
    for key, seated_key in (("ricci_1909", "english"),
                            ("italian_reference", "italian")):
        a, s = corpora[key], seated[seated_key]
        repro[key] = dict(
            notes_match=a["notes"] == s["notes"],
            tvd_match=a["tvd"] == s["tvd"],
            modal_match=a["modal"] == s["modal"]
            and a["modal_share"] == s["modal_share"],
            verdict_match=a["composition_built"] == s["composition_built"],
            finalis_match=a["finalis"] == s["finalis"],
        )
        if not all(repro[key].values()):
            raise SystemExit(f"REPRODUCTION FAILS for {key}: {repro[key]}")

    out = dict(
        battery=dict(key_chapter_fraction=">=2/3", key_modal_share_floor=0.20,
                     chi2_p_ceiling=0.001, tvd_floor=0.05, phrase_len=8),
        sources={f.name: hashlib.sha256(f.read_bytes()).hexdigest()
                 for f in sorted((BASE / "data").iterdir())},
        seated_sources=seated["sources"],
        reproduction=repro,
        corpora=corpora,
        differential_vs_italian={
            k: differential(v, corpora["italian_reference"])
            for k, v in corpora.items() if k != "italian_reference"},
        differential_vs_ricci={
            k: differential(v, corpora["ricci_1909"])
            for k, v in corpora.items()
            if k not in ("ricci_1909", "italian_reference")},
        weighings={t: weigh(t) for t in
                   ["VIRTV", "FORTVNA", "PRINCE", "MARRIOTT", "DETMOLD",
                    "THOMSON", "RICCI", "TRANSLATION", "LIBERTY"]},
    )
    (BASE / "audit.json").write_text(json.dumps(out, indent=1))
    for name, a in corpora.items():
        print(f"{name:28s} notes={a['notes']:6d} modal={a['modal']} "
              f"{a['modal_share']:.4f} agree={a['chapters_modal_agree']} "
              f"chi2={a['chi2']} p={a['p']:.3g} TVD={a['tvd']:.4f} "
              f"margin={a['tvd_margin_to_floor']:+.4f} "
              f"musical={a['musical_candidates']} "
              f"{'BUILT' if a['composition_built'] else 'UNBUILT'} "
              f"failing={a['failing_coordinates']}")
        print(f"{'':28s} pct={a['pct']} finalis={a['finalis']}")
    print("reproduction:", repro)


if __name__ == "__main__":
    main()
# 93 — Live, Love, and let Love, Live.
