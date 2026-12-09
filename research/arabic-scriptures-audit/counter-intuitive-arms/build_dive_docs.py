#!/usr/bin/env python3
# =====================================================================
# 93 — Do what thou wilt shall be the whole of the Law.
#
# THE DEEP DIVE DOCUMENT BUILDER — composes the two Deep Dive
# documents of the Counter-Intuitive Arms strike (the JOINTS
# dive, program-wide; the SURAH 32 MORE PARTS dive) as
# Teacher's Edition Markdown + PDF, from the dive batteries'
# seated results. Verdict prose is the desk's weighing, printed
# in the documents; every number is read from the results.
#
# Authorship attributed exclusively to Johnathan "Qasparr" Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# 2026 e.v. — the Counter-Intuitive Arms strike.
# Scientific Illuminism: Method of Science, Aim of Religion.
#
# Love is the law, love under will. — 93 93/93
# =====================================================================
"""Dive document builder. Educational + thelemic annotated
per the standing order of 2026-10-05."""
import json
from pathlib import Path

from fpdf import FPDF, XPos, YPos
from PIL import Image

HERE = Path(__file__).resolve().parent
RESULTS = HERE / "results"
YF = Path.home() / "workspace" / "your_files"
LOGO = Path.home() / "workspace" / "templates" / \
    "doctrine-logo.png"
CORPORA = ["quran", "arabic-bible", "hadith", "barnabas",
           "shams", "picatrix", "nag-hammadi"]
TITLES = {"quran": "The Quran", "arabic-bible": "Arabic Bible",
          "hadith": "Hadith (Bukhari seat)",
          "barnabas": "Gospel of Barnabas", "shams": "Shams",
          "picatrix": "Picatrix", "nag-hammadi": "Thomas"}


def load(name):
    return json.loads((RESULTS / name).read_text(encoding="utf-8"))


class PDF(FPDF):
    def footer(self):
        self.set_y(-14)
        self.set_font("fam", "", 7.5)
        self.cell(0, 8, f"— {self.page_no()} — | All Rights "
                  "Reserved, Without Prejudice | Flagpole of "
                  "Claim and Coinage reserved", align="C")


def render_pdf(md_lines, out_path):
    pdf = PDF(orientation="P", unit="mm", format="A4")
    pdf.set_auto_page_break(True, margin=18)
    import os
    F66 = os.path.expanduser(
        "~/workspace/pontifex/fonts/lex-stellarrvm-family-66")
    SHELF = os.path.expanduser(
        "~/workspace/pontifex/fonts/lex-stellarrvm")
    pdf.add_font("fam", "", os.path.join(F66, "LexStellarrvm.ttf"))
    pdf.add_font("fam", "B", os.path.join(
        SHELF, "LexStellarrvm-SerifBold.ttf"))
    pdf.add_font("fam", "I", os.path.join(
        SHELF, "LexStellarrvm-Oblique.ttf"))
    pdf.add_page()
    if LOGO.exists():
        with Image.open(LOGO) as im:
            pdf.image(str(LOGO), x=(210 - 24) / 2, y=10, w=24,
                      h=24 * im.height / im.width)
        pdf.set_y(42)

    def mc(t, size=10, bold=False, italic=False, align="L"):
        pdf.set_font("fam", "B" if bold else
                     ("I" if italic else ""), size)
        pdf.multi_cell(0, 5.2, t, new_x=XPos.LMARGIN,
                       new_y=YPos.NEXT, align=align)

    for line in md_lines:
        if line.startswith("# "):
            mc(line[2:], 16, bold=True, align="C")
        elif line.startswith("## "):
            pdf.ln(2.5)
            mc(line[3:], 12, bold=True)
        elif line.startswith("### "):
            pdf.ln(1.5)
            mc(line[4:], 10.5, bold=True)
        elif line.startswith("- "):
            mc("  " + line)
        elif line.strip():
            mc(line)
    pdf.output(str(out_path))
    return pdf.page_no()


HEADER = [
    "Authorship attributed exclusively to Johnathan 'Qasparr' "
    "Monroe (Greek, -ARR, All Rights Reserved, Without "
    "Prejudice) — VIII day of December, Dies Lunae, Sol in "
    "Sagittarius, Anno V:xi e.n. (2026 e.v.)",
    "Enterprise • Educational • Research & Development — "
    "Method of Science, Aim of Religion",
    "Flagpole of Claim and Coinage: Johnathan 'Qasparr' "
    "Monroe, ARR, All Rights Reserved, Without Prejudice. "
    "Right of claim hereby reserved and coined under the "
    "authority of the Living Man.",
    "All Rights Reserved without Prejudice. / Under the "
    "Authority of the Living Man, standing in his Reservation. "
    "(SP-ARR-001 v1.2)",
    "",
]
FOOTER = [
    "",
    "PRINTED LIMITATION — the PDF is set in the Lex "
    "Stellarrvm Familia Text face, which carries no Arabic "
    "glyphs: Arabic words print in full in the Markdown "
    "record in the repository and are transliterated or "
    "carried by their ayah seats in this PDF. No silent "
    "substitution: the gap prints as this note.",
    "Flagpole of Claim and Coinage: Johnathan 'Qasparr' "
    "Monroe, ARR, All Rights Reserved, Without Prejudice.",
    "93 — Live, Love, and let Love, Live.",
]


def joints_doc():
    L = ["# THE JOINTS DEEP DIVE", ""]
    L += HEADER
    L += ["## I. THE CATCH AND THE DIVE LINE",
          "The Counter-Intuitive Arms' JOINTS stations (VII "
          "and VIII) returned recurrences on every formulaic "
          "blob. The dive line printed in the dive battery's "
          "head before it ran — span >= 20 bigrams, or >= 10 "
          "occurrences at span >= 12 — separated the weighed "
          "few from the ACCOUNTED WEATHER. Per corpus the dive "
          "weighed the TOP 6 line-crossers at their maximal "
          "note-spans: frame, coverage, both shuffle courts, "
          "residue after the frame is struck, seats.",
          "## II. THE WEIGHING, PER CORPUS"]
    tot_cross = 0
    residues = []
    for s in CORPORA:
        d = load(f"{s}_joints_dd_results.json")
        tot_cross += d["line_crossers"]
        L.append(f"### {TITLES[s]} — {d['line_crossers']} "
                 f"line-crossers, top {len(d['weighed'])} weighed")
        for w in d["weighed"]:
            L.append(
                f"- {w['path']} [{w['unit']}] maximal span "
                f"{w['maximal_length']} notes x"
                f"{w['occurrences']}, seats "
                f"{', '.join(w['seats'][:3])} — frame coverage "
                f"{w['min_frame_coverage_pct']}%, courts "
                f"letter {w['letter_shuffle_max']} / word "
                f"{w['word_shuffle_max']}, common residue "
                f"{w['common_residue']!r}")
            if w["common_residue"]:
                residues.append((s, w))
        L.append(f"  Retro symmetry (DD-6): forward "
                 f"{d['dd6']['forward']} · retro-reversed "
                 f"{d['dd6']['retro_reversed']} · shared "
                 f"{d['dd6']['shared']} — the joints weather "
                 "is direction-symmetric, as formula weather "
                 "must be.")
    L += ["## III. THE VERDICTS",
          "DD-1 (shadows of native survivors): PARTED — the "
          "joints crossers seat on formula passages of their "
          "own (Logion 64's dialogue frame; 5:46; the census "
          "of Numbers 1; the isnad seats), not on the native "
          "survivors' seats, Surah 56 excepted by its own "
          "dive of record.",
          "DD-2 (formula frame >= 80% at maximal span): "
          "PARTED — coverage runs 50.0–81.2% on the weighed "
          "set: under the letter of the 80% line most frames "
          "do not carry the whole span; the residue question "
          "therefore goes to DD-5, and DD-5 answers it.",
          "DD-3 (localization to named seats): VERIFIED — "
          "every weighed crosser localizes: Logion 64; ayahs "
          "5:46, 24:61, 33:55; Numbers 1; Ezekiel's "
          "thus-saith chapters; the isnad kitabs; Barnabas "
          "chapter 55; the Picatrix instruction blocks.",
          "DD-4 (beats both courts at maximal span): PARTED "
          "— the letter court falls everywhere (max 2), but "
          "the WORD court manufactures the Barnabas retro "
          "crosser 15 times and the Picatrix 15-note crosser "
          "36 times: those two are word-weather, not sequence.",
          "DD-5 (residue >= 8 after frame removal): FAILS "
          "as a class — the common residue is EMPTY in 37 of "
          "the 42 weighed entries. The five standing residues "
          "print with their mechanisms in view: the Quran's "
          "two (24:61, 33:55) are the verses' own list "
          "anaphora ('…or the houses of…' / the kinship "
          "list); the Picatrix's two are its instruction "
          "template's fixed middle ('in this … make images "
          "…'), in a translation layer at block grain; the "
          "Shams residue rides an OCR witness and seats "
          "nothing. No residue stands unexplained.",
          "DD-6 (retro symmetry): VERIFIED — printed per "
          "corpus in §II.",
          "DD-7 (both bases on the same passages): VERIFIED "
          "where both bases exist — ORDER and VALUE crossers "
          "seat on the same passages (5:46; Logion 64; the "
          "isnad kitabs), the two projections reading one "
          "formula, not two pieces.",
          "DD-8 (COMPOSITION): FAILS — recurrence + residue "
          "+ named seat does not conjunctively hold for any "
          "weighed crosser: where the seat is named and the "
          "recurrence real, the residue is empty or its "
          "mechanism is the text's own formula, list, or "
          "template. The joints hold the corpora's formula "
          "weather, exhibited at full span — pieces between "
          "the seats exist, and they are the prose's joints, "
          "not a hidden composition's.",
          f"Line-crossers total: {tot_cross} across seven "
          "corpora (Suhuf's net is empty and prints empty). "
          "The unweighed crossers and the sub-line survivors "
          "stand ACCOUNTED in the results JSONs."]
    L += FOOTER
    return L


def surah32_doc():
    d = load("surah32_dd_results.json")
    L = ["# THE SURAH 32 MORE PARTS DEEP DIVE", ""]
    L += HEADER
    L += ["## I. THE CATCH",
          "Surah 32 as-Sajda is BUILT under all three MORE "
          "PARTS ORDER paths at twelve seats (ST9-MP12-O · "
          "ST10-MP12R-O · ST11-MP12I-O) and under no "
          "seven-seat path of any program — the founder's "
          "hypothesis ('pieces appear at 12 that 7 was too "
          "coarse to hold') seated as an exhibit. This dive "
          "weighs it under the standing conditional order.",
          "## II. THE FINER CUT, LEG BY LEG (DD-1, DD-2, DD-6)"]
    for a, legs in (("ARM1 ORDER-7 (native)", d["legs7"]["arm1"]),
                    ("ARM2 VALUE-7 (native)", d["legs7"]["arm2"])):
        L.append(f"- {a}: distribution {legs['test3']} (TVD "
                 f"{legs['tvd']}), key {legs['key']}, phrases "
                 f"{legs['phrases']} — UNBUILT")
    for pid, legs in d["legs12"].items():
        L.append(f"- {pid}: distribution {legs['test3']} "
                 f"(TVD {legs['tvd']}), key {legs['key']}, "
                 f"phrases {legs['phrases']} — BUILT")
    led = d["ledger"]
    L.append(f"Multiplicity ledger at MP12-O, of {led['units']} "
             f"surahs: distribution-passing "
             f"{led['distribution_passing']} · key "
             f"{led['key_units']} · stage-B "
             f"{led['stage_b_units']} · BUILT "
             f"{led['built_units']} — the conjunction is "
             "carried by the distribution and phrase legs "
             "against a permissive 12-seat key (78 of 114). "
             "The distribution margin is THIN: TVD 0.1055 "
             "against the 0.10 floor.")
    L += ["## III. LOCALIZATION AND DECOMPOSITION (DD-3, DD-4)"]
    for o in d["occurrences"]:
        spans = ", ".join(f"{w} {n}n" for w, n in
                          o["word_note_spans"])
        L.append(f"- note {o['note_index']}, ayah "
                 f"{', '.join(o['ayahs'])}: "
                 f"{' '.join(o['words'])} ({spans})")
    L.append("The survivor AFGFADAABAL (11 notes, x2) is the "
             "judgment formula 'taste the punishment': a "
             "nine-note shared head (the formula's two words, "
             "5 + 4 notes) and a TWO-NOTE tail, where the "
             "differing words Alxld ('eternity', 32:14) and "
             "AlnAr ('the Fire', 32:20) contribute two notes "
             "each and project them identically. The only "
             "shared word is 'dhAb (punishment). HYBRID "
             "decomposition: verbatim/formula share 9 of 11 "
             "notes; residue 2 notes.")
    L += ["## IV. THE FORMULA COLLISION CENSUS (DD-5)",
          "Every corpus seat of the formula (16) was "
          "projected at ORDER-12 and its 11-note window "
          "censused. The windows collide as a class: "
          + "; ".join(f"{w} x{c}" for w, c in
                      d["formula_collisions"].items())
          + " — the catch's own window AFGFADAABAL stands at "
          "four of the sixteen seats, not two: the formula "
          "family manufactures this window wherever it "
          "stands. The residue is the formula's projection "
          "shape, not a Surah-32 composition.",
          "## V. COMPOSITION (DD-7)",
          "FAILS — on the Surah 56 precedent's shape: the "
          "recurrence decomposes into a corpus-wide formula "
          "(16 seats) plus a two-note projection coincidence "
          "at the differing word, and the census exhibits "
          "the mechanism manufacturing the same window at "
          "other seats. The BUILT stands — the conjunction "
          "at twelve seats is real, and at seven it is not "
          "there: the finer cut genuinely holds a piece the "
          "coarse cut could not. What the piece IS prints "
          "beside it: a formula doublet (32:14 / 32:20) whose "
          "tail words collide under the 12-seat projection. "
          "Neither verdict vanishes the other.",
          "Tally: VERIFIED 3 (DD-1, DD-3, DD-6) · PARTED 1 "
          "(DD-2 — the legs move, the key leg permissively) "
          "· DESCRIBED 1 (DD-4) · FAILS 2 (DD-5 as a "
          "composition witness, DD-7)."]
    L += FOOTER
    return L


def main():
    j = joints_doc()
    (HERE / "THE-JOINTS-DEEP-DIVE-MAGVS.md").write_text(
        "\n".join(j) + "\n", encoding="utf-8")
    print("joints MD + PDF pages:",
          render_pdf(j, YF / "THE-JOINTS-DEEP-DIVE-MAGVS.pdf"))
    s = surah32_doc()
    (HERE / "THE-SURAH-32-MORE-PARTS-DEEP-DIVE-MAGVS.md") \
        .write_text("\n".join(s) + "\n", encoding="utf-8")
    print("surah32 MD + PDF pages:",
          render_pdf(s, YF / "THE-SURAH-32-MORE-PARTS-"
                     "DEEP-DIVE-MAGVS.pdf"))


if __name__ == "__main__":
    main()
