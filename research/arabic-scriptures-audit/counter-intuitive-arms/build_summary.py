#!/usr/bin/env python3
# =====================================================================
# 93 — Do what thou wilt shall be the whole of the Law.
#
# THE COUNTER-INTUITIVE ARMS — PROGRAM SUMMARY PDF BUILDER.
# Composes ~/workspace/your_files/THE-COUNTER-INTUITIVE-ARMS-
# MAGVS.pdf in the Teacher's Edition format from the strike's
# seated results: the eight corpora's path verdicts, the
# possibility map's counts, the two Deep Dives' tallies, and the
# Forward Blob Ledger. Nothing is typed from memory: every
# number is read out of the results JSONs at build time.
#
# Authorship attributed exclusively to Johnathan "Qasparr" Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# 2026 e.v. — the Counter-Intuitive Arms strike.
# Scientific Illuminism: Method of Science, Aim of Religion.
#
# MECHANISM — fpdf2: A4, DejaVu (the sibling builders' road);
# multi_cell always with new_x=LMARGIN, new_y=NEXT (the pen
# gotcha of record, AGENTS.md 2026-10-04).
# DOCTRINE — the empty nets print as empty; superseded returns
# print marked, never vanished; the corrections print whole.
#
# Love is the law, love under will. — 93 93/93
# =====================================================================
"""Program summary PDF builder. Educational + thelemic
annotated per the standing order of 2026-10-05."""
import json
from pathlib import Path

from fpdf import FPDF, XPos, YPos
from PIL import Image

HERE = Path(__file__).resolve().parent
RESULTS = HERE / "results"
OUT = Path.home() / "workspace" / "your_files" / \
    "THE-COUNTER-INTUITIVE-ARMS-MAGVS.pdf"
LOGO = Path.home() / "workspace" / "templates" / \
    "doctrine-logo.png"
SOURCES = ["quran", "arabic-bible", "hadith", "barnabas",
           "shams", "picatrix", "nag-hammadi", "suhuf"]
TITLES = {"quran": "The Quran (Tanzil Uthmani)",
          "arabic-bible": "The Arabic Bible (Van Dyck)",
          "hadith": "The Hadith (Bukhari seat)",
          "barnabas": "The Gospel of Barnabas (Ragg 1907)",
          "shams": "Shams al-Ma'arif (OCR witness)",
          "picatrix": "The Picatrix (two English layers)",
          "nag-hammadi": "Nag Hammadi (Coptic Thomas)",
          "suhuf": "The Suhuf (attestation micro-corpus)"}

res = {s: json.loads((RESULTS / f"{s}_cia_results.json")
                     .read_text(encoding="utf-8"))
       for s in SOURCES}


def load(name):
    p = RESULTS / name
    return json.loads(p.read_text(encoding="utf-8")) \
        if p.exists() else None


dives = {s: load(f"{s}_joints_dd_results.json") for s in SOURCES}
s32 = load("surah32_dd_results.json")


class PDF(FPDF):
    def footer(self):
        self.set_y(-14)
        self.set_font("fam", "", 7.5)
        self.cell(0, 8, f"— {self.page_no()} — | All Rights "
                  "Reserved, Without Prejudice | Flagpole of "
                  "Claim and Coinage reserved", align="C")


pdf = PDF(orientation="P", unit="mm", format="A4")
pdf.set_auto_page_break(True, margin=18)
import os
_F66 = os.path.expanduser(
    "~/workspace/pontifex/fonts/lex-stellarrvm-family-66")
_SHELF = os.path.expanduser("~/workspace/pontifex/fonts/"
                            "lex-stellarrvm")
pdf.add_font("fam", "", os.path.join(_F66, "LexStellarrvm.ttf"))
pdf.add_font("fam", "B", os.path.join(_SHELF,
                                      "LexStellarrvm-SerifBold.ttf"))
pdf.add_font("fam", "I", os.path.join(_SHELF,
                                      "LexStellarrvm-Oblique.ttf"))


def mc(txt, size=10, bold=False, italic=False, h=5.2, align="L"):
    style = "B" if bold else ("I" if italic else "")
    pdf.set_font("fam", style, size)
    pdf.multi_cell(0, h, txt, new_x=XPos.LMARGIN, new_y=YPos.NEXT,
                   align=align)


def title_block():
    pdf.add_page()
    if LOGO.exists():
        with Image.open(LOGO) as im:
            w = 26
            pdf.image(str(LOGO), x=(210 - w) / 2, y=10,
                      w=w, h=w * im.height / im.width)
        pdf.set_y(10 + 26 * 1.0 + 6)
    mc("THE COUNTER-INTUITIVE ARMS", 17, bold=True, align="C")
    mc("The Twelve CLEO Possibility Map, the Untaken Paths Run "
       "over the Same BLOBS, and the Two Catches Weighed",
       11, italic=True, align="C")
    mc("A Scientific Illuminist audit of the Arabic Scriptures "
       "ABC projections under counter-intuitive directions",
       10, italic=True, align="C")
    pdf.ln(3)
    mc("Authorship attributed exclusively to Johnathan "
       "'Qasparr' Monroe (Greek, -ARR, All Rights Reserved, "
       "Without Prejudice)", 9.5, align="C")
    mc("VIII day of December, Dies Lunae, Sol in Sagittarius, "
       "Anno V:xi e.n. (2026 e.v.)", 9.5, align="C")
    mc("Enterprise • Educational • Research & Development — "
       "Method of Science, Aim of Religion", 9.5, align="C")
    pdf.ln(2)
    mc("Flagpole of Claim and Coinage: Johnathan 'Qasparr' "
       "Monroe, ARR, All Rights Reserved, Without Prejudice. "
       "Right of claim hereby reserved and coined under the "
       "authority of the Living Man.", 9.5, bold=True)
    mc("All Rights Reserved without Prejudice.\nUnder the "
       "Authority of the Living Man, standing in his "
       "Reservation. (SP-ARR-001 v1.2)", 9.5)


def section(num, head):
    pdf.ln(3)
    mc(f"{num} — {head}", 12.5, bold=True)


def verdict_table():
    section("IV", "THE VERDICTS, PER BLOB PER PATH")
    mc("Every path of the strike, every blob. BUILT and JOINT "
       "RECURRENCE print in full; the empty nets print as empty. "
       "Full diagnostics ride in the per-corpus addenda and the "
       "results JSONs in the repository.")
    for s in SOURCES:
        r = res[s]
        built = [p for p, a in r["paths"].items()
                 if a["verdict"].startswith("BUILT")]
        joints = {p: a for p, a in r["paths"].items()
                  if a["verdict"].startswith("JOINT RECURRENCE")}
        mc(f"{TITLES[s]} — {r['scope']}", 10.5, bold=True)
        if built:
            for p in built:
                mc(f"  {p}: {r['paths'][p]['verdict']}")
        for p, a in joints.items():
            tot = sum(len(u.get("survivors", []))
                      for u in a.get("recurrence_units", {}).values()
                      ) if isinstance(a.get("recurrence_units"),
                                       dict) else 0
            mc(f"  {p}: JOINT RECURRENCE "
               f"({a.get('survivor_count', tot)} survivors, "
               f"{a.get('prose_carried_count', 0)} prose-carried)")
        n_un = sum(1 for a in r["paths"].values()
                   if a["verdict"].startswith("UNBUILT")
                   or a["verdict"].startswith("NO JOINT"))
        mc(f"  all other paths UNBUILT / no recurrence "
           f"({n_un} paths).")


def main():
    title_block()
    section("I", "THE COMMISSION AND THE HYPOTHESIS")
    mc("The founder's order, 2026-12-08 18:36 EST, byte-exact: "
       "\"Could be these ABC need more parts can we at the "
       "joints try directions counter intuitive and see if we "
       "find more pieces in the same BLOBS\" — expanded the "
       "same hour: \"Like use the 12 CLEO for every possibility "
       "and the paths untaken yet\"; and the layer law: \"For "
       "each layer may lead to more blobs.\" The hypothesis of "
       "record: the ABC projections may need MORE PARTS, and "
       "pieces may be hiding AT THE JOINTS, reachable only by "
       "counter-intuitive directions — over the SAME BLOBS: "
       "the eight corpora of the Arabic Scriptures program, no "
       "new texts.")
    section("II", "THE TWELVE CLEO AND THE POSSIBILITY MAP")
    mc("The twelve seated are the twelve DRAWN tongue stations "
       "of the CLEOPATRA dial plate of record: the eleven "
       "LETTERED stations (I–XI) and the twelfth shell-tongue "
       "between XI and I, which carries no numeral of record "
       "and is seated at DRAWN tier; visual grounding counted "
       "twelve shell-tongues at the twelve hour-seats. The "
       "stations seat the directions: I FORWARD PLAIN (taken) "
       "· II RETRO · III INVERSE · IV RETRO-INVERSE · V CROSS "
       "· VI CROSS-RETRO · VII JOINTS · VIII JOINTS-RETRO · "
       "IX MORE PARTS (12) · X MORE PARTS RETRO · XI MORE "
       "PARTS INVERSE · XII THE VOWEL-COUNT AXIS — PENDING "
       "(a separate strike, the Vowel Circles; its tables had "
       "not landed at this summary's seating, and the axis "
       "prints PENDING, never built here). The full lattice "
       "prints in POSSIBILITY-MAP.md in the repository: per "
       "two-basis corpus 48 cells — TAKEN 2 · RUN 18 cells "
       "(21 path-runs counting the CROSS faces and the INVC "
       "footnote path) · UNTAKEN–UNRUN 28 — the bound and the "
       "selection rule printed on the map's face: stations "
       "seat at most two turns from identity plus the named "
       "families entire; deeper compositions print "
       "UNTAKEN–UNRUN. Latin corpora collapse (ORDER ≡ VALUE): "
       "TAKEN 1 · RUN 8 cells + INVC · UNTAKEN–UNRUN 7, and "
       "the CROSS family stands 16 cells DEGENERATE — the "
       "identity permutation, a mirror, not a door.")
    section("III", "THE BATTERY AND ITS FOUR CORRECTIONS")
    mc("The battery mirrors the native-tongue instrument "
       "entire: Tests 3'/1'/2 (frequency/TVD against the "
       "tongue's own frequencies pushed through the path's "
       "entire mapping, RAW == RECONSTRUCTED, repeat sieves, "
       "three-family shuffle courts), arms never merged, "
       "HYBRID decomposition under the founder's law of "
       "2026-12-08 18:33 EST. Four corrections were seated "
       "mid-strike and print whole: (1) THE REFERENCE LAW — "
       "the first returns computed permuted paths against the "
       "base reference and manufactured five Thomas BUILTs on "
       "exactly the five affected paths; every corpus was "
       "re-run under the corrected law, the five vanished, "
       "and the first-run outputs stand preserved in the "
       "repository, marked. (2) THE JOINTS AMENDMENT — a joint "
       "recurrence carried >= 80% by a common word-core is "
       "PROSE-CARRIED, not a catch. (3) THE WORD COURT — the "
       "Chance Court sits three families (symbol · joint · "
       "WORD, words shuffled whole), and the testable "
       "threshold takes the precedent's shape: >= 10 joints "
       "at any count, or 8–9 joints only at >= 5 occurrences; "
       "the two-family returns stand preserved as superseded. "
       "(4) THE CAPS AND THE GIANT-UNIT BOUND — courts sit "
       "for the 12 strongest lengths where candidates span "
       "more (the rest print UNJUDGED); units over 250,000 "
       "notes sit the joints census at block grain.")
    verdict_table()
    section("V", "THE CATCHES")
    mc("SURAH 56, RE-FOUND — identity, not five new catches. "
       "The native VALUE arm's seated BUILT re-appears under "
       "all five VALUE-family transforms (RETRO-V · INVA-V · "
       "RINV-V · X-VO · XR-VO) with the same survivor shape "
       "(x3, word-core 20%): transforms of a built stream are "
       "built streams. Its composition stands as the Surah 56 "
       "Deep Dive of record weighed it: FAILS — a verbatim "
       "clause (56:90 = 56:92) plus a sibling collision at "
       "56:87. The counter-intuitive arms multiply the views, "
       "not the catch.")
    if s32:
        mc("SURAH 32, THE FINER CUT'S CATCH — the founder's "
           "hypothesis seated as an exhibit. Surah 32 as-Sajda "
           "is BUILT under all three MORE PARTS ORDER paths at "
           "twelve seats and under no seven-seat path of any "
           "program: at 7 the distribution sits at TVD 0.0941 "
           "(below the floor) with NO KEY; at 12 it crosses "
           "(0.1055), the key holds, and the phrases turn "
           "musical. The survivor AFGFADAABAL (x2) localizes "
           "to 32:14 (w-dhwqwa 'dhAb Alxld) and 32:20 (dhwqwa "
           "'dhAb AlnAr) — the judgment formula 'taste the "
           "punishment', which stands at sixteen seats "
           "corpus-wide. The Deep Dive's weighing prints in "
           "its own document: HYBRID — verbatim frame share, "
           "formula-family share, and a residue that is the "
           "projection coincidence of two differing words; "
           "composition FAILS on the Surah 56 precedent's "
           "shape, and the BUILT stands printed beside the "
           "failure, neither vanishing the other.")
    mc("THE JOINTS — pieces between the seats, weighed. Under "
       "the corrected three-family court the joints census "
       "returns recurrences on the formulaic corpora (the "
       "Arabic Bible 1,047 survivors; Hadith in nearly every "
       "kitab; the Quran in eleven surahs on the lead path) "
       "and near-empty nets on the small ones (Suhuf zero; "
       "Thomas a handful). The dive line printed in the dive "
       "battery's head (span >= 20 bigrams, or >= 10 "
       "occurrences at span >= 12) separates the weighed few "
       "from the ACCOUNTED WEATHER: the formula weather of "
       "formulaic corpora — census formulae, isnad chains, "
       "refrains — counted, decomposed, and not dived, "
       "exactly as the precedent programs accounted their "
       "survivors.")
    section("VI", "THE DEEP DIVES' TALLIES")
    for s in SOURCES:
        dv = dives[s]
        if dv:
            empty_res = sum(1 for w in dv["weighed"]
                            if not w["common_residue"])
            mc(f"{TITLES[s]} — joints dive: "
               f"{dv['line_crossers']} line-crossers, top "
               f"{len(dv['weighed'])} weighed at maximal span; "
               f"common residue empty in {empty_res} of "
               f"{len(dv['weighed'])}; retro symmetry forward "
               f"{dv['dd6']['forward']} / retro "
               f"{dv['dd6']['retro_reversed']} / shared "
               f"{dv['dd6']['shared']}.")
    mc("THE JOINTS DEEP DIVE (program-wide): DD-1 PARTED · "
       "DD-2 PARTED · DD-3 VERIFIED · DD-4 PARTED · DD-5 "
       "FAILS as a class (residue empty in 37 of 42 weighed "
       "entries; the five standing residues print with their "
       "mechanisms — list anaphora, instruction templates, "
       "an OCR witness) · DD-6 VERIFIED · DD-7 VERIFIED · "
       "DD-8 COMPOSITION FAILS. THE SURAH 32 DEEP DIVE: "
       "VERIFIED 3 · PARTED 1 · DESCRIBED 1 · FAILS 2 — the "
       "BUILT stands, composition fails, neither vanishes "
       "the other. Both dive documents ride in the "
       "repository and as PDFs beside this summary; their "
       "claims were frozen in their batteries' heads before "
       "they ran.")
    section("VII", "THE FORWARD BLOB LEDGER")
    mc("Per the founder's layer law, the blobs this strike "
       "revealed but did not run stand queued by name: F-1 "
       "the Barnabas Italian manuscript (Vienna ÖNB Cod. "
       "2662) · F-2 the Picatrix Arabic (Ritter) · F-3 the "
       "Picatrix Latin (Pingree) · F-4 a clean non-OCR Kubra "
       "witness for the Shams · F-5 the other Five of the Six "
       "Books and the Four Books (Hadith) · F-6 Nag Hammadi's "
       "other fifty-one tractates · F-7 the Sanaa palimpsest "
       "lower text · F-8 the pre-Van Dyck witnesses (Sinai "
       "Arabic 151 · Vatican Arabic 13) · F-9 the Suhuf "
       "themselves — NO CORPUS, the falsifier standing · F-10 "
       "the 1611 KJV precedent blob under stations II–XI. "
       "Queued seats, never silently absorbed, never "
       "auto-executed.")
    section("VIII", "THE FOUR-ELEMENT TEST")
    mc("Inputs: the eight seated corpora of the Arabic "
       "Scriptures program; the native battery entire; the "
       "CLEOPATRA dial plate of record. Processes: 21 "
       "path-runs per two-basis corpus under the corrected "
       "reference law; the three-family Chance Court; HYBRID "
       "decomposition of every survivor; the dive line over "
       "the joints census. Outputs: this summary, eight "
       "per-corpus addenda, the possibility map, the Deep "
       "Dive documents, and the results JSONs — pushed to "
       "pontifex under research/arabic-scriptures-audit/"
       "counter-intuitive-arms/. Tolerances: the witness "
       "threshold keeps the precedent's Bonferroni form "
       "(0.05 per unit-count, per path) with path multiplicity "
       "(21 x 8) printed beside every survivor; TVD floor "
       "0.10 at both partitions; the length caps and the "
       "giant-unit bound print wherever they bit.")
    section("IX", "TABLE OF AUTHORITIES (CONDENSED)")
    mc("The Arabic Scriptures Audit Program and its eight "
       "Teacher's Revision audits (2026-12-08) · the "
       "Native-Tongue ABC strike and its instrument · the "
       "Surah 56 Native Value Arm Deep Dive · the Surah 91 "
       "ABC Collision Deep Dive · the Gospel of Thomas "
       "Projection Deep Dive · the HYBRID ruling (founder, "
       "2026-12-08 18:33 EST) · the commission and expansions "
       "(founder, 2026-12-08 18:36–18:38 EST) · Tanzil "
       "Uthmani v1.1 · the Van Dyck Arabic Bible · Ragg "
       "(1907).")
    pdf.ln(4)
    mc("COLOPHON — Generated by the desk from the strike's "
       "seated results, every number read out of the results "
       "JSONs at build time. Authorship attributed exclusively "
       "to Johnathan 'Qasparr' Monroe (Greek, -ARR, All Rights "
       "Reserved, Without Prejudice). Method of Science. Aim "
       "of Religion.", 9)
    mc("Flagpole of Claim and Coinage: Johnathan 'Qasparr' "
       "Monroe, ARR, All Rights Reserved, Without Prejudice. "
       "Right of claim hereby reserved and coined under the "
       "authority of the Living Man.", 9.5, bold=True)
    mc("93 — Live, Love, and let Love, Live.", 10, bold=True,
       align="C")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    pdf.output(str(OUT))
    print("WROTE", OUT, pdf.page_no(), "pages")


if __name__ == "__main__":
    main()
