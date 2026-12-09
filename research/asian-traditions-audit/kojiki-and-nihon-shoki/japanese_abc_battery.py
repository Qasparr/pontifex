#!/usr/bin/env python3
# =====================================================================
# 93
#
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — the house gematria doctrine, seated 2026-10-07.
#
# JAPANESE_ABC_BATTERY.PY — Strand B (Japanese Bench V-06 +
# V-26), Source 5 of the Asian Traditions Audit Program: the
# ABC Notation analysis of the Kojiki & Nihon Shoki in BOTH
# forms from the start, arms NEVER merged (Assignment SSV):
#
#   READING L — LATIN-FILTER (the form of record): the seated
#     kanbun / man'yogana stream (zh.wikisource seat) romanized
#     by pykakasi 2.3.0 (Hepburn) — A MODERN ROMANIZATION SEAT,
#     printed at its tier: pykakasi reads the ancient stream
#     with a modern dictionary, so this reading is a modern
#     projection of the seated stream, never the stream itself —
#     then filtered to the Latin alphabet's first seven letters
#     a-g, exactly as the prior batteries ran it.
#   READING O — ARM 1 · ORDER (native): the iroha order
#     (ATTESTED as the kana order of record) cycled onto the
#     seven diatonic seats over a KANA stream. THE STREAM SEAT,
#     PRINTED: the zh.wikisource stream carries ZERO kana (the
#     Kojiki's man'yogana is written in kanji; verified at
#     seating), so the kana stream is honestly buildable ONLY
#     from the kana-bearing seat — the Aozora Bunko Takeda
#     Yukichi annotated Kojiki (rubi readings + the edition's
#     own kana), seated as the second seat in CORPUS-SEAT.md.
#     ARM 1 therefore runs over the Aozora Kojiki's three
#     volumes, at that seat, and over no Nihon Shoki unit —
#     no kana-bearing Nihon Shoki seat was reached; the arm's
#     Nihon Shoki coordinate prints NOT REACHED in the output.
#   READING V — ARM 2 · VALUE: NOT-SEATED for Japanese
#     (Assignment SSV): kana value seats only where attested,
#     and no attested kana value system seats at this desk.
#     The DERIVED iroha-position bank of the Pontifex weighing
#     is a desk derivation from the attested order — it is NOT
#     an attested value system and does NOT seat this arm.
#
# THE BATTERY — the identical house battery (machinery imported
# from the Source 2 precedent, pali_abc_battery.py, not
# re-invented): frequency/TVD key test (Test 3': chi-square
# p < 0.05/N Bonferroni AND TVD >= 0.10; Test 1' key), repeat
# sieves with prose-family accounting (Test 2: maximal repeats
# >= 8 through the four sieves; shuffle controls 10 + 10, seed
# 777), collision census, RAW vs RECONSTRUCTED (every unit's
# note stream published under data/streams/).
#
# FREQUENCY COURT SEAT, PRINTED: leave-one-out companion
# corpus, as the Chinese benches ran it — Latin reading:
# Kojiki units are tested against the pooled Nihon Shoki
# frequencies and Nihon Shoki block-units against the pooled
# Kojiki frequencies, each pushed through the same reading;
# ARM 1: each Aozora volume against the other two pooled. No
# independent published kana frequency table was seated; the
# companion seat is printed rather than a table invented.
#
# PROSE-FAMILY ACCOUNTING, PRINTED: the Kojiki's song corpus
# (kayo) and the Nihon Shoki's issun variant frames are
# families. Mechanically, at this seat: a zh-stream segment
# (paragraph) is flagged VARIANT if it carries the issun
# marker (the "one book says" frame), and SONG-FRAME if it
# carries a song-introducing marker; every survivor's
# occurrences are counted against those flags and printed in
# its HYBRID decomposition. In the zh stream the kayo are not
# typographically segregated beyond those frames — the proxy
# is printed as a proxy, at its coordinate.
#
# THE HYBRID LAW (Assignment SSIV) binds every survivor:
# verbatim share / chance share / RESIDUE, in the law's form.
# Only a residue surviving decomposition is a CATCH.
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
import sys
import unicodedata
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "pali-canon"))
import pali_abc_battery as pali      # the precedent's machinery

UnitStream = pali.UnitStream
distribution = pali.distribution
test_key = pali.test_key
test_phrases = pali.test_phrases
slug = pali.slug
NOTES = pali.NOTES
TVD_FLOOR = pali.TVD_FLOOR
CONTROL_SEED = pali.CONTROL_SEED

CORPUS = HERE / "data" / "corpus"
AOZORA = HERE / "data" / "aozora" / "02kochu_kojiki.txt"

# ---------------------------------------------------------------------
# The iroha order (ATTESTED as order; the same seat as
# PONTIFEX-WEIGHING.md Table (a)) — 47 kana, the poem's sequence.
# ARM 1's mapping: a kana's position in the iroha (from 0) mod 7
# is its seat. Kana normalization, printed: katakana folded to
# hiragana; dakuten/handakuten stripped to the base kana (the
# iroha seats base kana only); small kana raised to their full
# forms; the long-vowel mark sounds nothing. Kana with no iroha
# seat after normalization (the syllabic nasal n above all)
# sound nothing and are COUNTED, printed in the run output.
# ---------------------------------------------------------------------
IROHA = list("いろはにほへとちりぬるをわかよたれそつねならむ"
             "うゐのおくやまけふこえてあさきゆめみしゑひもせす")
ORDER_MAP = {k: NOTES[i % 7] for i, k in enumerate(IROHA)}
SMALL = {"ぁ": "あ", "ぃ": "い", "ぅ": "う", "ぇ": "え", "ぉ": "お",
         "ゃ": "や", "ゅ": "ゆ", "ょ": "よ", "っ": "つ", "ゎ": "わ",
         "ゕ": "か", "ゖ": "け"}


def normalize_kana(ch):
    """One kana character -> its iroha seat-letter or None."""
    if "ァ" <= ch <= "ヶ":
        ch = chr(ord(ch) - 0x60)
    nfd = unicodedata.normalize("NFD", ch)
    base = unicodedata.normalize(
        "NFC", "".join(c for c in nfd if c not in "゙゚"))
    base = SMALL.get(base, base)
    return base if base in ORDER_MAP else None


def kana_notes(text, counter):
    """ARM 1 word function over a kana run: every seated kana
    sounds; unseated kana are counted in `counter`."""
    out = []
    for ch in text:
        seat = normalize_kana(ch)
        if seat is None:
            counter[ch] += 1
        else:
            out.append(ORDER_MAP[seat])
    return "".join(out)


# ---------------------------------------------------------------------
# The Latin reading's romanization seat: pykakasi 2.3.0,
# Hepburn. A MODERN ROMANIZATION SEAT (printed tier): its
# dictionary is modern Japanese; over a kanbun stream its
# readings are a modern projection. The filter then keeps
# a-g, as the prior batteries ran it.
# ---------------------------------------------------------------------
import pykakasi
_KKS = pykakasi.kakasi()


def word_notes_latin(run):
    if not run:
        return ""
    hep = "".join(part["hepburn"] for part in _KKS.convert(run))
    return "".join(c.upper() for c in hep if c in "abcdefg")


# ---------------------------------------------------------------------
# Corpus loaders — every text as seated in CORPUS-SEAT.md.
# zh-stream extraction law, published: <ref>...</ref> notes
# dropped; templates {{...}} resolved to their display text
# (the variant-reading and underline templates carry the base
# character first); links [[a|b]] -> b; headings and markup
# stripped. A "word" is a maximal run of CJK/kana characters
# between punctuation or whitespace; a segment is a paragraph.
# ---------------------------------------------------------------------
_CJK = r"一-鿿぀-ヿ々〆ヶ"
_WORD_RE = re.compile(f"[{_CJK}]+")


def clean_wikitext(text):
    text = re.sub(r"<ref[^>]*>.*?</ref>", "", text, flags=re.S)
    text = re.sub(r"<ref[^>]*/>", "", text)
    prev = None
    while prev != text:                     # nested templates
        prev = text
        text = re.sub(r"\{\{[^{}]*\}\}", lambda m: (
            m.group(0)[2:-2].split("|")[1] if "|" in m.group(0)[2:-2]
            else ""), text)
    text = re.sub(r"\[\[(?:[^\]|]*)\|([^\]]*)\]\]", r"\1", text)
    text = re.sub(r"\[\[([^\]]*)\]\]", r"\1", text)
    text = re.sub(r"<[^>]+>", "", text)
    text = re.sub(r"^=+\s*(.*?)\s*=+$", r"\1", text, flags=re.M)
    text = text.replace("'''", "").replace("''", "")
    return text


def zh_segments(text):
    """Paragraphs -> (label, [word-runs], flags) triples."""
    segs = []
    for i, para in enumerate(clean_wikitext(text).split("\n")):
        words = _WORD_RE.findall(para)
        if not words:
            continue
        flags = {"variant": "一書曰" in para,
                 "song_frame": ("歌曰" in para or "詠" in para)}
        segs.append((f"para{i + 1}", words, flags))
    return segs


def load_zh_units():
    """Unit law, printed: Kojiki per volume (3 units; the
    preface rides inside the vol-1 page as its head, as the
    seat carries it — the two standalone preface pages are
    seated files, not separate units); Nihon Shoki per
    volume-BLOCK of five (6 units; segments = the block's
    paragraphs, volumes in order)."""
    units = []
    for slugname, label in [("vol1", "Kojiki vol. 1 (upper)"),
                            ("vol2", "Kojiki vol. 2 (middle)"),
                            ("vol3", "Kojiki vol. 3 (lower)")]:
        text = (CORPUS / "kojiki" / f"{slugname}.wikitext.txt"
                ).read_text(encoding="utf-8")
        units.append({"label": label, "group": "kojiki",
                      "segments": zh_segments(text)})
    for block in range(6):
        segs = []
        for v in range(block * 5 + 1, block * 5 + 6):
            text = (CORPUS / "nihonshoki" / f"vol{v:02d}.wikitext.txt"
                    ).read_text(encoding="utf-8")
            segs.extend(zh_segments(text))
        units.append({
            "label": f"Nihon Shoki vols. {block * 5 + 1}–{block * 5 + 5}",
            "group": "nihonshoki", "segments": segs})
    return units


# ---------------------------------------------------------------------
# The Aozora kana stream. Extraction law, published: inputter
# notes [#...] dropped; rubi <<...>> contents are the edition's
# kana readings and sound AT their place; base-text kana sound
# as themselves; kanji sound nothing in this stream (their
# readings ride in the rubi where the edition gives them).
# A "word" is a maximal kana run; a segment is a text line.
# Volumes split at the edition's own volume headings.
# ---------------------------------------------------------------------
_RUBI_RE = re.compile(r"《([^》]*)》")
_KANA_RUN = re.compile(r"[ぁ-ヿ]+")


def aozora_kana_line(line):
    line = re.sub(r"［＃[^］]*］", "", line)
    line = line.replace("｜", "")
    out, pos = [], 0
    for m in _RUBI_RE.finditer(line):
        out.extend(c for c in line[pos:m.start()]
                   if "ぁ" <= c <= "ヿ")
        out.extend(c for c in m.group(1) if "ぁ" <= c <= "ヿ")
        pos = m.end()
    out.extend(c for c in line[pos:] if "ぁ" <= c <= "ヿ")
    return "".join(out)


def load_aozora_units():
    raw = AOZORA.read_text(encoding="utf-8")
    lines = raw.splitlines()
    heads = []
    for i, ln in enumerate(lines):
        if "［＃１字下げ］古事記" in ln and "つ卷" in ln and \
                "大見出し" in ln:
            vol = ("vol. 1 (upper)" if "上" in ln else
                   "vol. 2 (middle)" if "中" in ln else
                   "vol. 3 (lower)")
            heads.append((i, vol))
    units = []
    for j, (start, vol) in enumerate(heads):
        end = heads[j + 1][0] if j + 1 < len(heads) else len(lines)
        segs = []
        for ln in lines[start:end]:
            kana = aozora_kana_line(ln)
            if kana:
                segs.append((f"line", _KANA_RUN.findall(kana),
                             {"variant": False,
                              "song_frame": "歌" in ln}))
        units.append({"label": f"Kojiki (Aozora kana seat) {vol}",
                      "group": "aozora", "segments": segs})
    return units


# ---------------------------------------------------------------------
# The runner — readings in their own processes, arms never
# merged (the Source 2 precedent's shape).
# ---------------------------------------------------------------------
def family_accounting(ss, flags, phrase, positions):
    """Count a survivor's occurrences by segment family."""
    acc = Counter()
    for p in positions:
        si = ss.note_unit[p]
        f = flags[si] if si < len(flags) else {}
        acc["variant"] += 1 if f.get("variant") else 0
        acc["song_frame"] += 1 if f.get("song_frame") else 0
    return acc


def run_reading(rname, units, wfn, lines):
    import gc
    def emit(s=""):
        lines.append(s)
        print(s, flush=True)
    n_units = len(units)
    p_max = 0.05 / n_units
    stream_dir = HERE / "data" / "streams"
    stream_dir.mkdir(parents=True, exist_ok=True)
    groups = sorted({u["group"] for u in units})
    pooled_counts = {g: Counter() for g in groups}
    for u in units:
        ss = UnitStream([(lb, ws) for lb, ws, _ in u["segments"]], wfn)
        pooled_counts[u["group"]].update(ss.notes)
        del ss
        gc.collect()
    pooled = {}
    for g in groups:
        tot = sum(pooled_counts[g].values())
        pooled[g] = {L: (pooled_counts[g].get(L, 0) / tot if tot
                         else 0.0) for L in NOTES}
        emit(f"Pooled {g}: {tot} notes · " +
             " · ".join(f"{L} {100 * pooled[g][L]:.1f}%"
                        for L in NOTES))

    def ref_for(u):
        others = [g for g in groups if g != u["group"]]
        if others:
            tot = sum(sum(pooled_counts[g].values()) for g in others)
            return {L: (sum(pooled_counts[g].get(L, 0)
                            for g in others) / tot if tot else 0.0)
                    for L in NOTES}
        # single group: leave-one-out against the pooled others
        # is impossible; the reference is the pool of the OTHER
        # UNITS, computed in the unit loop below.
        return None

    reading = {"units": [], "built_units": [], "key_units": [],
               "notfreq_units": [], "musical_units": [],
               "survivors": []}
    out_json = HERE / f"abc_results_{rname}.json"
    for u in units:
        plain = [(lb, ws) for lb, ws, _ in u["segments"]]
        flags = [f for _, _, f in u["segments"]]
        ss = UnitStream(plain, wfn)
        ref = ref_for(u)
        if ref is None:
            oc = Counter()
            for v in units:
                if v is not u:
                    oc.update(UnitStream(
                        [(lb, ws) for lb, ws, _ in v["segments"]],
                        wfn).notes)
            tot = sum(oc.values())
            ref = {L: (oc.get(L, 0) / tot if tot else 0.0)
                   for L in NOTES}
        dist = distribution(ss.notes, ref, "JAPANESE", p_max)
        key_v, key_d = test_key(ss.seg_streams, ss.notes, dist, ref)
        phr_v, phr_d = test_phrases(ss)
        # family accounting over the survivors' occurrences
        for sv in phr_d["survivors"]:
            pos, start = [], 0
            while True:
                i = ss.notes.find(sv["phrase"], start)
                if i < 0:
                    break
                pos.append(i)
                start = i + 1
            acc = family_accounting(ss, flags, sv["phrase"], pos)
            sv["family_accounting"] = {
                "occurrences_found": len(pos),
                "in_variant_segments": acc["variant"],
                "in_song_frame_segments": acc["song_frame"]}
        built = (dist["test3"].startswith("NOT")
                 and key_v == "KEY HOLDS"
                 and phr_v == "MUSICAL PHRASE")
        reading["units"].append({
            "unit": u["label"], "notes": dist["notes"],
            "distribution": dist, "key": key_d,
            "key_verdict": key_v, "phrases_verdict": phr_v,
            "phrases": phr_d, "built": built})
        if built:
            reading["built_units"].append(u["label"])
        if key_v == "KEY HOLDS":
            reading["key_units"].append(u["label"])
        if dist["test3"].startswith("NOT"):
            reading["notfreq_units"].append(u["label"])
        if phr_v == "MUSICAL PHRASE":
            reading["musical_units"].append(u["label"])
        for sv in phr_d["survivors"]:
            reading["survivors"].append({"unit": u["label"], **sv})
        (stream_dir / f"{slug(u['label'])}__{rname}.txt"
         ).write_text(ss.notes, encoding="utf-8")
        emit(f"- {u['label']}: {dist['notes']} notes · TVD "
             f"{dist['tvd']} {dist['test3']} · {key_v} "
             f"(conc {key_d['tonal_concentration_pct']}%) · "
             f"{phr_v} (reps {phr_d['distinct_maximal_repeats']}, "
             f"survivors {len(phr_d['survivors'])})"
             + (" · ** BUILT **" if built else ""))
        del ss
        gc.collect()
        out_json.write_text(json.dumps(
            {"reading": rname, **reading},
            ensure_ascii=False, indent=1), encoding="utf-8")
    verdict = ("BUILT — " + "; ".join(reading["built_units"])
               if reading["built_units"] else
               f"UNBUILT as a hidden ABC tune ({rname})")
    reading["verdict"] = verdict
    emit(f"READING VERDICT: {verdict}")
    emit(f"  key-holds: {len(reading['key_units'])}; "
         f"not-frequency: {len(reading['notfreq_units'])}; "
         f"musical-phrase units: {len(reading['musical_units'])}; "
         f"survivors total: {len(reading['survivors'])}")
    for sv in reading["survivors"]:
        h = sv["hybrid"]
        fa = sv.get("family_accounting", {})
        emit(f"  SURVIVOR [{sv['unit']}] {sv['phrase']} len "
             f"{sv['length']} x{sv['occurrences']} — "
             f"{sv['first_source']}")
        emit(f"    HYBRID — verbatim share: {h['verbatim_share']} "
             f"· chance share: expected colliding pairs at L="
             f"{sv['length']}: "
             f"{h['chance_share']['expected_colliding_pairs_at_L']}"
             f" (baseline: letter-shuffle max "
             f"{h['chance_share']['letter_shuffle_max']}, "
             f"word-shuffle max "
             f"{h['chance_share']['word_shuffle_max']}, controls "
             f"seed 777, 10+10) · family: variant "
             f"{fa.get('in_variant_segments')}/"
             f"{fa.get('occurrences_found')}, song-frame "
             f"{fa.get('in_song_frame_segments')}/"
             f"{fa.get('occurrences_found')} · RESIDUE: "
             f"{h['residue_occurrences']} occurrence(s) — the "
             f"residue {'faces' if h['residue_faces'] else 'fails'}"
             f" the composition test on its own.")
    out_json.write_text(json.dumps({"reading": rname, **reading},
                                   ensure_ascii=False, indent=1),
                        encoding="utf-8")
    return reading


ARM2_NOT_SEATED = {
    "reading": "arm2_value",
    "status": "NOT-SEATED",
    "reasoning": "Assignment SSV: kana value seats only where "
                 "attested; no attested kana value system seats "
                 "at this desk. The DERIVED iroha-position bank "
                 "of the Pontifex weighing is a desk derivation "
                 "from the attested iroha order, not an attested "
                 "Japanese value system, and does not seat this "
                 "arm. The arm is printed at its coordinate, "
                 "never run, never forced."}


def main():
    lines = []
    def emit(s=""):
        lines.append(s)
        print(s, flush=True)
    emit("KOJIKI & NIHON SHOKI — ABC BATTERY (three readings; "
         "ARM 2 NOT-SEATED)")
    emit("=" * 64)
    emit("#### ARM 2 · VALUE ####")
    emit("NOT-SEATED — " + ARM2_NOT_SEATED["reasoning"])
    (HERE / "abc_results_arm2_value.json").write_text(json.dumps(
        ARM2_NOT_SEATED, ensure_ascii=False, indent=1),
        encoding="utf-8")
    only = sys.argv[1] if len(sys.argv) > 1 else None

    if only in (None, "latin_filter"):
        emit("\n#### LATIN-FILTER (form of record; pykakasi "
             "Hepburn seat) ####")
        run_reading("latin_filter", load_zh_units(),
                    word_notes_latin, lines)
    if only in (None, "arm1_order"):
        emit("\n#### ARM 1 · ORDER (iroha; Aozora kana seat) ####")
        emit("NIHON SHOKI coordinate: NOT REACHED for this arm — "
             "no kana-bearing Nihon Shoki seat was reached; the "
             "arm runs over the Aozora Kojiki only, at its seat.")
        unseated = Counter()
        run_reading("arm1_order", load_aozora_units(),
                    lambda run: kana_notes(run, unseated), lines)
        emit(f"Unseated kana (no iroha seat, counted): "
             f"{dict(unseated)}")
    suffix = f"_{only}" if only else ""
    (HERE / f"abc_battery_output{suffix}.txt").write_text(
        "\n".join(lines) + "\n", encoding="utf-8")
    emit(f"\nWROTE abc_battery_output{suffix}.txt + per-reading "
         f"JSON + data/streams/ (RAW == RECONSTRUCTED)")


if __name__ == "__main__":
    import threading
    threading.stack_size(1024 * 1024 * 1024)
    t = threading.Thread(target=main)
    t.start()
    t.join()

# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
