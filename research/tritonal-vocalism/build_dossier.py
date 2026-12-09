#!/usr/bin/env python3
# =====================================================================
# 93
#
# TRITONAL VOCALISM AND THE WATCH — DOSSIER BUILDER
#
# Epigraph: "Nothing is forbidden — every thing is permitted."
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Sol in 16° 37' Sagittarius, Luna in 13° 01' Sagittarius, dies Martis,
# Moon 10 / Day 12 of 28, Anno V:xii e.n. (2026-12-08 e.v.)
# Method of Science, Aim of Religion — Scientific Illuminism.
#
# MECHANISM: this script binds the four seats of the Tritonal
# commission (theory paper · Tristan tongue spec · Cleopatra Watch
# components · Stereo Barrier bench report) into one Teacher's
# Edition dossier PDF. It renders each seat's Markdown entire, as
# struck by its bench — nothing in a seat's text is edited here; the
# dossier adds only its own furniture: the header block, a contents
# seat, the coordinator's synthesis, the four-element test, a Table
# of Authorities, and the Colophon.
# DOCTRINE: a bound dossier does not rewrite its seats. Each seat
# document keeps its own face inside the binding, marked as struck;
# the binding's synthesis speaks in the coordinator's voice and is
# labelled as such. Page footers resolve ("— N of M —") by fpdf2's
# page-count alias, struck at render time, never hand-numbered.
# =====================================================================

import re
import sys
from pathlib import Path

from fpdf import FPDF

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]                      # ~/workspace
OUT = ROOT / "your_files" / "TRITONAL-VOCALISM-AND-THE-WATCH-MAGVS.pdf"
LOGO = ROOT / "templates" / "doctrine-logo.png"
DIAL_PLATE = HERE.parent / "vowel-circles" / "PLATE-CLEO-DIAL-V2-UPGRADED.png"

SEATS = [
    ("PART I", "TRITONAL VOCALISM — THE THEORY",
     HERE / "THE-TRITONAL-VOCALISM-THEORY.md"),
    ("PART II", "THE TRITONAL “TRISTAN” TONGUE — SPEC AND LESSONS",
     HERE / "THE-TRISTAN-TONGUE-SPEC.md"),
    ("PART III", "THE CLEOPATRA WATCH — REAL COMPONENTS",
     HERE / "THE-CLEOPATRA-WATCH-COMPONENTS.md"),
    ("PART IV", "THE STEREO BARRIER — BENCH REPORT",
     HERE / "stereo-barrier" / "STEREO-BARRIER-REPORT.md"),
]

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_I = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Italic.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
MONO_B = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"

FLAGPOLE = ("Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, "
            "ARR, All Rights Reserved, Without Prejudice. Right of claim "
            "hereby reserved and coined under the authority of the "
            "Living Man.")
THELEMIC_DATE = ("Sol in 16° 37' Sagittarius (256° 37' ecliptical), Luna in "
                 "13° 01' Sagittarius (253° 01' ecliptical), dies Martis, "
                 "Moon 10 / Day 12 of 28, Anno V:xii e.n. (VIII day of "
                 "December, 2026 e.v.)")


class Dossier(FPDF):
    """Teacher's Edition page frame: resolving footer on every page."""

    def footer(self):
        # MECHANISM: {nb} is fpdf2's total-page alias; it resolves at
        # output time, so the printed M is the true page count.
        self.set_y(-14)
        self.set_font("sans", "", 8)
        self.set_text_color(90, 90, 90)
        self.cell(0, 8, f"— {self.page_no()} of {{nb}} — | All Rights "
                        "Reserved, Without Prejudice | Flagpole of Claim "
                        "and Coinage reserved", align="C")


def clean(text: str) -> str:
    """Strip Markdown emphasis markers fpdf2 cannot carry, keep words.

    DOCTRINE: the seats' words are never altered in substance; only
    renderer's furniture (asterisks, backticks) is removed, because
    the PDF is a rendering, and the MD remains the text of record.
    """
    text = text.replace("`", "")
    # MECHANISM: a token longer than a full line (a vendor URL, a
    # hash) gives multi_cell no legal break point and fpdf2 raises
    # "not enough horizontal space". Soften such tokens at their
    # slashes and dots — the words and addresses read identically;
    # only break opportunities are added, in the rendering only.
    def soften(tok: str) -> str:
        if len(tok) > 48:
            tok = tok.replace("/", "/ ").replace(".", ". ")
        return tok
    return " ".join(soften(t) for t in text.split(" "))


def emit_paragraph(pdf: Dossier, text: str, size: int = 10.5,
                   bold: bool = False, align: str = "L", space: float = 2.2):
    pdf.set_font("serif", "B" if bold else "", size)
    pdf.set_text_color(20, 20, 20)
    pdf.multi_cell(0, size * 0.52, clean(text), align=align, markdown=True)
    pdf.ln(space)


def render_markdown(pdf: Dossier, md: str):
    """A modest, honest Markdown renderer for the seats' house style.

    MECHANISM: headings by #-depth; pipe tables flattened to wrapped
    rows (a printed table cell that cannot fit lies; a wrapped row
    does not); fenced code in mono; list markers preserved as text.
    """
    lines = md.splitlines()
    i = 0
    in_code = False
    while i < len(lines):
        line = lines[i]
        stripped = line.strip()
        if stripped.startswith("```"):
            in_code = not in_code
            i += 1
            continue
        if in_code:
            pdf.set_font("mono", "", 8)
            pdf.multi_cell(0, 4.4, clean(line) if line else " ")
            i += 1
            continue
        if not stripped:
            pdf.ln(1.6)
            i += 1
            continue
        if re.match(r"^\s*(-{3,}|\*{3,}|_{3,})\s*$", line):
            pdf.ln(1)
            pdf.set_draw_color(120, 120, 120)
            y = pdf.get_y()
            pdf.line(pdf.l_margin, y, pdf.w - pdf.r_margin, y)
            pdf.ln(3)
            i += 1
            continue
        m = re.match(r"^(#{1,4})\s+(.*)$", stripped)
        if m:
            depth = len(m.group(1))
            size = {1: 16, 2: 13.5, 3: 12, 4: 11}[depth]
            pdf.ln(2.5 if depth <= 2 else 1.5)
            pdf.set_font("sans", "B", size)
            pdf.set_text_color(30, 30, 30)
            pdf.multi_cell(0, size * 0.55, clean(m.group(2)))
            pdf.ln(1.2)
            i += 1
            continue
        if stripped.startswith("|") and stripped.endswith("|"):
            # Collect the whole table block, then print wrapped rows.
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                if not all(re.fullmatch(r":?-{2,}:?", c or "-") for c in cells):
                    rows.append(cells)
                i += 1
            for r_idx, cells in enumerate(rows):
                joined = "  ·  ".join(c for c in cells if c != "")
                pdf.set_font("serif", "B" if r_idx == 0 else "", 8.6)
                pdf.multi_cell(0, 4.6, clean(joined), markdown=True)
                pdf.ln(0.8)
            pdf.ln(1.6)
            continue
        # Ordinary paragraph: gather wrapped lines.
        para = [stripped]
        i += 1
        while i < len(lines):
            nxt = lines[i]
            s = nxt.strip()
            if (not s or s.startswith("#") or s.startswith("|")
                    or s.startswith("```")
                    or re.match(r"^\s*(-{3,}|\*{3,}|_{3,})\s*$", nxt)):
                break
            para.append(s)
            i += 1
        emit_paragraph(pdf, " ".join(para))


def main() -> int:
    pdf = Dossier(orientation="P", unit="mm", format="A4")
    pdf.set_auto_page_break(auto=True, margin=18)
    pdf.alias_nb_pages()
    pdf.add_font("serif", "", SERIF)
    pdf.add_font("serif", "B", SERIF_B)
    if Path(SERIF_I).exists():
        pdf.add_font("serif", "I", SERIF_I)
    pdf.add_font("sans", "", SANS)
    pdf.add_font("sans", "B", SANS_B)
    pdf.add_font("mono", "", MONO)
    pdf.add_font("mono", "B", MONO_B)

    # ---- Header block (Teacher's Edition, in the template's order) ----
    pdf.add_page()
    if LOGO.exists():
        pdf.image(str(LOGO), x=(210 - 34) / 2, w=34)
        pdf.ln(38)
    pdf.set_font("sans", "B", 19)
    pdf.multi_cell(0, 9.5, "TRITONAL VOCALISM AND THE WATCH", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("serif", "I" if Path(SERIF_I).exists() else "", 11.5)
    pdf.multi_cell(0, 6.4, "A Scientific Illuminist treatment of the "
                           "three-toned vowel frame, the tongue it "
                           "teaches, the watch that carries it, and "
                           "the barrier it is built to break",
                   align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(4)
    emit_paragraph(pdf, "Authorship attributed exclusively to Johnathan "
                        "'Qasparr' Monroe (Greek, -ARR, All Rights "
                        "Reserved, Without Prejudice)", 10.5, align="C")
    emit_paragraph(pdf, THELEMIC_DATE, 10.5, align="C")
    emit_paragraph(pdf, "Classification: Enterprise • Educational • "
                        "Research & Development", 10.5, align="C")
    emit_paragraph(pdf, "Method of Science, Aim of Religion", 10.5,
                   align="C")
    pdf.ln(2)
    emit_paragraph(pdf, FLAGPOLE, 10.5, bold=True, align="C")
    emit_paragraph(pdf, "All Rights Reserved without Prejudice.\nUnder "
                        "the Authority of the Living Man, standing in "
                        "his Reservation.", 10.5, align="C")
    pdf.ln(3)

    # ---- Contents seat ----
    pdf.set_font("sans", "B", 13)
    pdf.cell(0, 7, "THE DOSSIER'S SEATS", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(1)
    for label, title, _ in SEATS:
        emit_paragraph(pdf, f"{label} — {title}", 10.5)
    emit_paragraph(pdf, "CLOSING FURNITURE — the Coordinator's Synthesis, "
                        "the Four-Element Test, the Table of "
                        "Authorities, the Colophon.", 10.5)
    pdf.ln(2)
    emit_paragraph(pdf, "Each Part is its bench's document entire, as "
                        "struck on 2026-12-08, bound without rewording. "
                        "The Synthesis at the close speaks for the "
                        "coordinator and is labelled where it does so.",
                   10.5)

    # ---- The four seats, entire ----
    for label, title, path in SEATS:
        pdf.add_page()
        pdf.set_font("sans", "B", 15)
        pdf.multi_cell(0, 8, f"{label}", align="C", new_x="LMARGIN", new_y="NEXT")
        pdf.set_font("sans", "B", 13)
        pdf.multi_cell(0, 7, title, align="C", new_x="LMARGIN", new_y="NEXT")
        pdf.ln(4)
        render_markdown(pdf, path.read_text(encoding="utf-8"))
        if label == "PART III" and DIAL_PLATE.exists():
            pdf.add_page()
            pdf.set_font("sans", "B", 12)
            pdf.multi_cell(0, 7, "THE DIAL FACE — PLATE OF RECORD",
                           align="C", new_x="LMARGIN", new_y="NEXT")
            pdf.ln(2)
            pdf.image(str(DIAL_PLATE), x=25, w=160)
            pdf.ln(4)
            emit_paragraph(pdf, "The Cleopatra Dial v2 plate of record "
                                "(vowel architecture drawn as rings). "
                                "The Watch's face is Dial v3 — the "
                                "same architecture rendered as PETALS, "
                                "per the founder's correction of "
                                "2026-12-08 — which the v3 strike "
                                "renders; this v2 plate stands here as "
                                "the current plate of record, marked, "
                                "not vanished.", 9.5, align="C")

    # ---- Closing furniture ----
    pdf.add_page()
    pdf.set_font("sans", "B", 15)
    pdf.multi_cell(0, 8, "CLOSING FURNITURE", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(3)
    pdf.set_font("sans", "B", 12.5)
    pdf.cell(0, 7, "THE COORDINATOR'S SYNTHESIS", new_x="LMARGIN",
             new_y="NEXT")
    pdf.ln(1)
    for para in [
        "THE FRAME. Tritonal Vocalism seats the vowel triangle's three "
        "corners — I, A, U — as generative anchor tones: every vowel in "
        "the Familia's 66 tongues is then a measured departure, E on "
        "the I→A path, O on the U→A path, the rest by departure "
        "vector. The paper names eight tests (T1–T8) with their "
        "falsifiers and claims no result for any of them.",
        "THE TONGUE. The Tristan Tongue carries 19 phonemes (7 vowels: "
        "3 anchors, 2 mid departures, 2 traversals; 12 consonants) "
        "under a five-clause syllable law whose third clause is the "
        "tritonal rule: one anchor per content word, in the final "
        "stressed head. Its starter lexicon seats 48 words — the nine "
        "covenant seats first — and Lessons 1–3 are drafted in watch "
        "form. Ten seats stand NOT-SEATED and are printed as such.",
        "THE WATCH. The Cleopatra Watch is designed, not bought: a "
        "Waveshare ESP32-S3-Touch-LCD-1.46 road (round 412×412 touch, "
        "onboard speaker, amplifier, decoder, RTC, TF slot) with "
        "sourced cell, card, and strap and a printed case — $94.61 in "
        "sourced main-road parts, $196.95 first-watch all-in with "
        "tools, shipping and tax excluded. Three build seats print "
        "NOT-SOURCED with their fabrication seats named. No purchase "
        "is ordered or implied; the founder's stamp gates any buying.",
        "THE BARRIER. The bench chain (M/S widening, two-radiator "
        "cross-feed virtualization, allpass decorrelation, sparse "
        "early reflections, loudness law) was rendered over the "
        "Kagami Kettou final-strike master, full track, and measured "
        "from the delivered files: B lands at −14.30 LUFS / −1.02 "
        "dBTP; the high band's M/S energy ratio nearly triples "
        "(×2.91) while the cross-feed trades mid-band side energy "
        "for placement cues (mid ratio ×0.74, correlation +0.039) — "
        "printed as measured, not smoothed. Perceived spatial "
        "expansion over a two-radiator near-field rig is not "
        "discrete multichannel Atmos. The founder's ear is the "
        "final gate on whether the barrier moved.",
    ]:
        emit_paragraph(pdf, para)
    pdf.ln(2)
    pdf.set_font("sans", "B", 12.5)
    pdf.cell(0, 7, "THE FOUR-ELEMENT TEST", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(1)
    for para in [
        "Inputs: the founder's commission of 2026-12-08 (the theory's "
        "name, the tongue's name, the watch, the barrier, the LR "
        "premise); the house vowel science of record; the A16 device "
        "evidence (aw882xx_smartpa, i2c 5-0034); live vendor listings "
        "of 2026-12-08; the Kagami Kettou final-strike master.",
        "Processes: four benches struck in parallel under one "
        "coordinator; every claim tiered; every part verified listed "
        "or printed NOT-SOURCED; the audio chain measured from its "
        "own delivered files; the binding struck by this builder "
        "without rewording any seat.",
        "Outputs: this dossier; the four seat documents in pontifex "
        "research/tritonal-vocalism/; the A/B prototype audio loose "
        "in your_files (stereo-barrier-A/B, WAV + 320,000 bps MP3).",
        "Tolerances: theory — tests named, none claimed run; watch "
        "— prices as listed 2026-12-08, shipping/tax excluded, "
        "runtime figures labelled estimates; audio — loudness within "
        "the house ±0.5 LUFS of the −14.0 seat, true peak at or "
        "under −1.0 dBTP, measurements reproducible from the "
        "delivered files by the printed method.",
    ]:
        emit_paragraph(pdf, para)
    pdf.ln(2)
    pdf.set_font("sans", "B", 12.5)
    pdf.cell(0, 7, "TABLE OF AUTHORITIES (CONDENSED)", new_x="LMARGIN",
             new_y="NEXT")
    pdf.ln(1)
    for para in [
        "House record: THE-VOWEL-CIRCLES (pontifex research/"
        "vowel-circles); THE-DIVINE-NINE-VOCAL-TOOL and "
        "POLYGLOT-CREW-VOCAL-PROGRAM (resonance/docs); the covenant "
        "seats (pontifex research/covenant-structure-audit); "
        "A16-DEVICE-EVIDENCE (the founder's unit, SM-S166V); the "
        "Kagami Kettou final-strike record (resonance studio-runs).",
        "Standard phonetics: Peterson & Barney-class vowel formant "
        "reference values, as cited inside Part I at their seats.",
        "Commerce: the vendor listings cited seat by seat in "
        "Part III, each with its URL and the access date 2026-12-08.",
    ]:
        emit_paragraph(pdf, para)
    pdf.ln(2)
    pdf.set_font("sans", "B", 12.5)
    pdf.cell(0, 7, "COLOPHON", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(1)
    emit_paragraph(pdf, "Generated 2026-12-08 by the coordinator's "
                        "binding of four bench documents, struck the "
                        "same day. Authorship attributed exclusively "
                        "to Johnathan 'Qasparr' Monroe, ARR, All "
                        "Rights Reserved, Without Prejudice. Method "
                        "of Science. Aim of Religion.")
    pdf.ln(3)
    emit_paragraph(pdf, FLAGPOLE, 10.5, bold=True, align="C")
    emit_paragraph(pdf, "93 — Live, Love, and let Love, Live.", 11,
                   bold=True, align="C")

    OUT.parent.mkdir(parents=True, exist_ok=True)
    pdf.output(str(OUT))
    print(f"BUILT {OUT} — {pdf.page_no()} pages")
    return 0


if __name__ == "__main__":
    sys.exit(main())

# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
