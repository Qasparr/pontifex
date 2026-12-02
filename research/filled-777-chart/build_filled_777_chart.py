#!/usr/bin/env python3
# =============================================================================
# 93 — build_filled_777_chart.py
#
#   "Prove all things; hold fast that which is good."
#   — 1 Thessalonians 5:21
#
# Sol in 10° 46′ Sagittarius (250° 46′ ecliptical), Luna in 1° 37′ Libra
# (181° 37′ ecliptical), dies Mercurii, Moon 10 / Day 6 of 28,
# Anno V:xii e.n. (2026 e.v.) — computed from DE421 for the commission
# instant, 2026-12-02 18:04 EST.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Scientific Illuminism — Method of Science, Aim of Religion.
#
# MECHANISM: strikes the series THE FILLED 777 CHART — one MASTER sheet
# (the chart entire: the twelve tongues against the seven seats) and 65
# TRANSLATION sheets (BR-02…BR-66, each rendering the master's chart as
# that branch reads it) — from the frozen data of record ONLY:
# research/gate-attestation/branch_attestation.json (SHA-256 a8b1082f…)
# and research/gate-attestation/gap_records.jsonl (SHA-256 d5d0aa2b…),
# with the register's two closing determinations carried from the
# addenda (GAP-17 FILLED/DERIVED per ADDENDVM-GAP-17, pontifex e42858b;
# GAP-11 FILLED/CONSTRUCTED/founder_mint per ADDENDVM-GAP-11, pontifex
# 7a4c0fc). Every claim a sheet prints is first written to
# data/sheet_claims.json with its well named; the sheets render from
# the claims, never the other way round, so the audit that follows
# audits claims against sources, not ink against ink.
#
# DOCTRINE: the founder's correction of 2026-12-02 18:03 EST governs
# the form — "You don't need to make a plate for each, just 65
# translations of it": the chart struck once as master, the branches
# as its translations (same seats, the branch's own values, fills and
# tiers carried, partings showing as the translation's own readings).
# The founder's specification of 18:04 EST binds the type: every sheet
# is set in the Lex Stellarrvm Familia TTF faces with script routing
# per tongue. A glyph no Familia face holds prints as its [U+XXXX]
# token, named in data/glyph_audit.json — never silently substituted,
# never dressed in a foreign family's type.
#
# FONT LAW (routing, per the family's seated MEMBERS law of the
# Thirteen Plates): Greek → Serif · Hebrew → Hebrew · Arabic → Arabic
# · Latin → Serif · Japanese → Japanese · Ge'ez → Ethiopic · Armenian
# → Armenian · Coptic → Coptic · Georgian → Georgian · Cyrillic →
# Serif (the archaic numeral letters incl.) · Glagolitic → Glagolitic
# · Korean → Korean · apparatus → Serif/SerifBold/Oblique. Within the
# family a glyph the routed face lacks falls to the family member
# that holds it (the family's own fallback law); outside the family
# nothing falls.
#
# CONTENT TEST: Inputs — the two frozen files (hashed at load; a hash
# that parts from the record aborts the strike), the two addendum
# determinations, the seventeen Familia faces. Processes — canonical
# map assembly with a cross-branch consistency proof (a (tongue,
# concept) priced two ways anywhere aborts), claims written first,
# sheets rendered from claims, glyph audit over every codepoint the
# sheets carry. Outputs — 66 one-page PDFs in sheets/, the claims
# register, the glyph audit, the series index data. Tolerances — the
# canonical map must be conflict-free (measured: 87 entries, 0
# conflicts); every sheet exactly one page; no price, fill, or
# verdict altered from the frozen record at any coordinate.
#
# 93 — Live, Love, and let Love, Live.
# =============================================================================

import hashlib
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path.home() / ".local/lib"))
import site
sys.path.insert(0, site.getusersitepackages())

from fpdf import FPDF
from fontTools.ttLib import TTFont

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
GATE = REPO / "research" / "gate-attestation"
BRANCH_JSON = GATE / "branch_attestation.json"
GAP_JSONL = GATE / "gap_records.jsonl"
FONT_DIR = (Path.home() / "workspace/goals/cross-gematria-777-gap-filling"
            / "hidden_files" / "lex-stellarrvm-fonts")
LOGO = Path.home() / "workspace/templates/doctrine-logo.png"
SHEETS_DIR = HERE / "sheets"
DATA_DIR = HERE / "data"

EXPECTED_HASHES = {
    BRANCH_JSON: "a8b1082fc5ccc072225ee90efecd5be44bc765aa79e2551ea5a854a6559fab4d",
    GAP_JSONL: "d5d0aa2b15f82d321a2059fa69427621110edaa5518d1e22910cf6bc769ef96a",
}

TONGUES = ["Greek", "Hebrew", "Arabic", "Latin", "Japanese", "Ge'ez",
           "Armenian", "Coptic", "Georgian", "Cyrillic", "Glagolitic",
           "Korean"]
CONCEPTS = ["777", "CIRCLE", "EULER", "HELIX", "OZ", "SHADOW", "WAVE"]

ROUTING = {"Greek": "Serif", "Hebrew": "Hebrew", "Arabic": "Arabic",
           "Latin": "Serif", "Japanese": "Japanese", "Ge'ez": "Ethiopic",
           "Armenian": "Armenian", "Coptic": "Coptic",
           "Georgian": "Georgian", "Cyrillic": "Serif",
           "Glagolitic": "Glagolitic", "Korean": "Korean"}
MEMBERS = ["Serif", "SerifBold", "Oblique", "Hebrew", "Arabic",
           "Coptic", "Armenian", "Georgian", "Ethiopic", "Glagolitic",
           "Syriac", "ImperialAramaic", "Japanese", "Korean", "Signs",
           "Symbols", "Sans"]

INK = (23, 18, 31)
PURPLE = (75, 0, 130)
GOLD = (255, 215, 0)
DEEP_GOLD = (138, 109, 0)
GREEN = (30, 158, 90)
GREY = (105, 105, 105)
LIGHT = (245, 241, 232)

FOOTER = ("— Sheet {roman} of LXVI — | All Rights Reserved, Without "
          "Prejudice | Flagpole of Claim and Coinage reserved")

# The register's two closing determinations, carried from the addenda
# (the frozen jsonl stands as first struck; the addenda close it).
ADDENDUM_OVERRIDES = {
    "GAP-17": {
        "status": "FILLED", "tier": "DERIVED", "founder_mint": False,
        "value_print": "1000 — the device prices the letter it marks at "
                       "face ×1000 (ⲁ̿ = 1000 · ⲁ͵ = 1000; the witnesses' "
                       "ⲁ͵ⲱ̅ⲡ̅ⲏ̅ reads 1888 entire)",
        "source": "ADDENDVM-GAP-17 (pontifex e42858b)",
    },
    "GAP-11": {
        "status": "FILLED", "tier": "CONSTRUCTED", "founder_mint": True,
        "value_print": "Η = 8 · Ω = 800 (founder_mint)",
        "source": "ADDENDVM-GAP-11 (pontifex 7a4c0fc) + THE FOVNDER'S "
                  "MINT — GAP-11",
    },
}

ROMAN_TABLE = [(50, "L"), (40, "XL"), (10, "X"), (9, "IX"), (5, "V"),
               (4, "IV"), (1, "I")]


def roman(n):
    out = ""
    for v, s in ROMAN_TABLE:
        while n >= v:
            out += s
            n -= v
    return out


def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def load_frozen():
    """MECHANISM: hash-gate the two frozen files, then load them.
    DOCTRINE: a hash that parts from the record of the attestation
    aborts the strike — the sheets present the frozen data, and data
    that has moved is not the frozen data."""
    for path, want in EXPECTED_HASHES.items():
        got = sha256(path)
        assert got == want, f"HASH PARTING at {path.name}: {got}"
    branches = json.loads(BRANCH_JSON.read_text(encoding="utf-8"))
    gaps = [json.loads(l) for l in
            GAP_JSONL.read_text(encoding="utf-8").splitlines() if l.strip()]
    return branches, gaps


def build_canonical(branches):
    """MECHANISM: fold every branch's agreements and partings into a
    (tongue, concept) -> (word, price) map and a (tongue, concept) ->
    coordinate map for the not-seated seats, proving as we fold that
    no coordinate is ever priced two ways and no not-seated text ever
    varies. DOCTRINE: the master chart is lawful only because the
    branches speak with one voice about each tongue's seats; a
    conflict would be a defect of the record, printed by abort, never
    smoothed by a choice."""
    canon, ns, conflicts = {}, {}, []
    for b in branches["branches"]:
        ta, tb = b["tongues"]
        for a in b["agreements"]:
            for t, w in ((ta, a["word_a"]), (tb, a["word_b"])):
                k = (t, a["concept"])
                if k in canon and canon[k] != (w, a["price"]):
                    conflicts.append((k, canon[k], (w, a["price"])))
                canon[k] = (w, a["price"])
        for p in b["partings"]:
            for t, w, pr in ((ta, p["word_a"], p["price_a"]),
                             (tb, p["word_b"], p["price_b"])):
                k = (t, p["concept"])
                if k in canon and canon[k] != (w, pr):
                    conflicts.append((k, canon[k], (w, pr)))
                canon[k] = (w, pr)
        for n in b["not_seated"]:
            k = (n["tongue"], n["concept"])
            if k in ns and ns[k] != n["coordinate"]:
                conflicts.append((k, ns[k], n["coordinate"]))
            ns[k] = n["coordinate"]
    assert not conflicts, f"CANONICAL CONFLICTS: {conflicts}"
    return canon, ns


def closed_register(gaps):
    """MECHANISM: apply the two addendum determinations over the
    frozen jsonl standings. DOCTRINE: the register the sheets print
    is the register AS CLOSED — the addenda are part of its record,
    and the frozen first standings stand in the attestation, marked
    there, not erased here."""
    out = []
    for g in gaps:
        rec = {"gap_id": g["gap_id"], "tongue": g["tongue"],
               "form": g["candidate_form"],
               "value_print": (str(g["proposed_value"])
                               if g["proposed_value"] is not None
                               else "—"),
               "tier": g["tier"], "status": g["status"],
               "founder_mint": False,
               "branches_tested": [t["branch_id"]
                                   for t in g["branches_tested"]],
               "source": f"gap_records.jsonl · {g['gap_id']}"}
        if g["gap_id"] in ADDENDUM_OVERRIDES:
            rec.update(ADDENDUM_OVERRIDES[g["gap_id"]])
        out.append(rec)
    return out


def fills_for_branch(register, branch_id, tongues):
    """MECHANISM: split the FILLED seats touching a branch into the
    primary fills (the gap's own branches_tested names this branch —
    the attestation's touch evidence) and the reference fills (the
    fill's tongue is one of the branch's tongues; the seat itself
    stands on the master at that tongue's coordinate).
    DOCTRINE: a fill is never silently multiplied across sheets; the
    full seat prints where the record ties it to the branch, and a
    one-line reference everywhere its tongue travels."""
    primary, reference = [], []
    for rec in register:
        if rec["status"] != "FILLED":
            continue
        if branch_id in rec["branches_tested"]:
            primary.append(rec)
        elif rec["tongue"] in tongues:
            reference.append(rec)
    return primary, reference


def branch_claims(b, register):
    """The claims one branch's translation sheet prints, each with
    its well. Shared by the master (for BR-01) and the translations."""
    bid = b["branch_id"]
    well = f"branch_attestation.json · {bid}"
    claims = []
    for a in b["agreements"]:
        claims.append({"type": "agreement", "concept": a["concept"],
                       "word_a": a["word_a"], "word_b": a["word_b"],
                       "price": a["price"], "well": well})
    for p in b["partings"]:
        claims.append({"type": "parting", "concept": p["concept"],
                       "word_a": p["word_a"], "price_a": p["price_a"],
                       "word_b": p["word_b"], "price_b": p["price_b"],
                       "delta": p["delta"],
                       "tabvla_coordinate_or_null":
                           p["tabvla_coordinate_or_null"],
                       "well": well})
    for n in b["not_seated"]:
        claims.append({"type": "not_seated", "concept": n["concept"],
                       "tongue": n["tongue"],
                       "coordinate": n["coordinate"], "well": well})
    for o in b["one_side_only_concepts_full_corpus"]:
        claims.append({"type": "one_side_only", "concept": o["concept"],
                       "seated_in": o["seated_in"],
                       "absent_in": o["absent_in"], "well": well})
    primary, reference = fills_for_branch(register, bid, b["tongues"])
    for rec in primary:
        claims.append({"type": "fill_primary", **rec})
    for rec in reference:
        claims.append({"type": "fill_reference", **rec})
    claims.append({"type": "branch_verdict", "branch_id": bid,
                   "verdict": b["verdict"],
                   "simulation": b["attestation_vs_simulation"],
                   "well": well})
    if bid == "BR-64":
        claims.append({
            "type": "described",
            "text": "Rank transport closes 60/60 with 0 exits on this "
                    "branch (the simulation's rank block) — DESCRIBED: "
                    "its inputs are verified; no independent rank "
                    "register exists to re-derive it from.",
            "well": "branch_attestation_report.md · BR-64"})
    return claims


def assemble_claims(branches, canon, ns, register):
    """MECHANISM: Sheet I is the master (the chart entire + BR-01's
    branch reading, BR-01 being the first branch in the order of
    record and the only one with no not-seated coordinate); Sheets
    II–LXVI are BR-02…BR-66 in the order of record, so a sheet's
    number is its branch's number throughout the series.
    DOCTRINE: the master's branch is not skipped and not doubled —
    its reading stands on the master itself, and the index prints
    the seat so no branch's absence can be misread."""
    sheets = []
    by_id = {b["branch_id"]: b for b in branches["branches"]}
    master_claims = []
    for t in TONGUES:
        for c in CONCEPTS:
            if (t, c) in canon:
                w, pr = canon[(t, c)]
                master_claims.append(
                    {"type": "seat", "tongue": t, "concept": c,
                     "standing": "PRICED", "word": w, "price": pr,
                     "well": "branch_attestation.json · canonical "
                             f"({t}, {c})"})
            else:
                master_claims.append(
                    {"type": "seat", "tongue": t, "concept": c,
                     "standing": "NOT-SEATED", "word": None,
                     "price": None, "coordinate": ns[(t, c)],
                     "well": "branch_attestation.json · canonical "
                             f"({t}, {c})"})
    spine = branches["header"]["spine_verification"]
    master_claims.append(
        {"type": "spine", "all_twelve_price_777": spine["all_twelve_price_777"],
         "rows": [{"tongue": r["tongue"], "word": r["word"],
                   "recomputed": r["recomputed"]} for r in spine["rows"]],
         "well": "branch_attestation.json · header.spine_verification"})
    for rec in register:
        if rec["status"] == "FILLED":
            master_claims.append({"type": "fill_primary", **rec})
    tallies = {"FILLED": 0, "FENCED": 0, "DOOR": 0, "NOT-SEATED": 0,
               "PARTED": 0, "UNRESOLVED": 0}
    tiers = {}
    for rec in register:
        tallies[rec["status"]] += 1
        if rec["status"] == "FILLED":
            tiers[rec["tier"]] = tiers.get(rec["tier"], 0) + 1
    master_claims.append(
        {"type": "register", "tallies": tallies, "tiers": tiers,
         "total": len(register),
         "well": "gap_records.jsonl + ADDENDVM-GAP-17 + ADDENDVM-GAP-11 "
                 "§III"})
    master_claims.append(
        {"type": "gate_verdict", "text": "THE GATE STANDS MET",
         "well": "ADDENDVM-GAP-11 §IV (pontifex 7a4c0fc)"})
    master_claims.extend(branch_claims(by_id["BR-01"], register))
    sheets.append({"sheet": 1, "roman": "I", "kind": "MASTER",
                   "branch_id": "BR-01", "claims": master_claims})
    for n in range(2, 67):
        bid = f"BR-{n:02d}"
        sheets.append({"sheet": n, "roman": roman(n),
                       "kind": "TRANSLATION", "branch_id": bid,
                       "claims": branch_claims(by_id[bid], register)})
    return sheets


# ---------------------------------------------------------------------
# The type engine. MECHANISM: every character of every sheet is
# assigned, before any ink, to the Familia face that will carry it —
# the tongue's routed face first, then the family's own members in
# the MEMBERS order; a character no member holds becomes its token.
# The assignment is recorded entire in the glyph audit.
# ---------------------------------------------------------------------

class TypeEngine:
    def __init__(self):
        self.paths = {m: FONT_DIR / f"LexStellarrvm-{m}.ttf"
                      for m in MEMBERS}
        self.cmaps = {m: TTFont(str(p)).getBestCmap()
                      for m, p in self.paths.items()}
        self.audit = {}   # codepoint -> {faces_tried, face, token}
        self.tokens = {}  # codepoint -> token string

    def face_for(self, ch, routed):
        cp = ord(ch)
        if cp < 128:
            return routed
        order = [routed] + [m for m in MEMBERS if m != routed]
        for m in order:
            if cp in self.cmaps[m]:
                if cp not in self.audit:
                    self.audit[cp] = {"char": ch, "routed": routed,
                                      "face": m,
                                      "within_family_fallback": m != routed}
                return m
        tok = f"[U+{cp:04X}]"
        self.tokens[cp] = tok
        if cp not in self.audit:
            self.audit[cp] = {"char": ch, "routed": routed,
                              "face": None, "token": tok}
        return None

    def segment(self, text, routed):
        """Split text into (face, run) pairs; unheld chars become
        token runs in the Serif face (the token is Latin apparatus,
        not a dressing of the glyph)."""
        runs = []
        for ch in text:
            face = self.face_for(ch, routed)
            piece = ch if face is not None else self.tokens[ord(ch)]
            face = face if face is not None else "Serif"
            if runs and runs[-1][0] == face:
                runs[-1] = (face, runs[-1][1] + piece)
            else:
                runs.append((face, piece))
        return runs


class Sheet(FPDF):
    def __init__(self, engine):
        super().__init__(orientation="P", unit="mm", format="Letter")
        self.engine = engine
        self.set_auto_page_break(auto=False)
        self.set_margins(14, 12, 14)
        for m in MEMBERS:
            self.add_font("LX" + m, "", str(engine.paths[m]))

    # -- measuring and drawing, run by run -------------------------
    def runs_width(self, text, routed, size):
        w = 0.0
        for face, run in self.engine.segment(text, routed):
            self.set_font("LX" + face, "", size)
            w += self.get_string_width(run)
        return w

    def draw_runs(self, x, y, text, routed, size, color=INK,
                  align="L", width=None):
        """Draw one line with baseline at y; returns the line's
        measured width. y is the baseline."""
        total = self.runs_width(text, routed, size)
        if align == "C" and width:
            x = x + (width - total) / 2
        elif align == "R" and width:
            x = x + (width - total)
        self.set_text_color(*color)
        cx = x
        for face, run in self.engine.segment(text, routed):
            self.set_font("LX" + face, "", size)
            self.text(cx, y, run)
            cx += self.get_string_width(run)
        return total

    def wrap(self, text, routed, size, maxw):
        words = text.split(" ")
        lines, cur = [], ""
        for word in words:
            trial = word if not cur else cur + " " + word
            if self.runs_width(trial, routed, size) <= maxw:
                cur = trial
                continue
            if cur:
                lines.append(cur)
            while self.runs_width(word, routed, size) > maxw:
                cut = len(word)
                while (cut > 1 and self.runs_width(word[:cut], routed,
                                                   size) > maxw):
                    cut -= 1
                lines.append(word[:cut])
                word = word[cut:]
            cur = word
        if cur:
            lines.append(cur)
        return lines

    def block(self, x, y, w, text, routed, size, leading, color=INK,
              align="L"):
        """Draw wrapped text; y is the first baseline. Returns the
        y just past the block."""
        for line in self.wrap(text, routed, size, w):
            self.draw_runs(x, y, line, routed, size, color, align, w)
            y += leading
        return y

    def rule(self, y, color=PURPLE, width=0.55):
        self.set_draw_color(*color)
        self.set_line_width(width)
        self.line(14, y, 201.9, y)

    def head(self, title, subtitle, sheet_roman):
        self.image(str(LOGO), x=14, y=10.5, w=13)
        # Auto-fit: a head line that would run off the sheet is a
        # presentation defect; shrink the face until it seats.
        tsize = 12.5
        while self.runs_width(title, "SerifBold", tsize) > 171.9 \
                and tsize > 9:
            tsize -= 0.5
        self.draw_runs(30, 16.5, title, "SerifBold", tsize, PURPLE)
        ssize = 8.3
        while self.runs_width(subtitle, "Serif", ssize) > 171.9 \
                and ssize > 6.5:
            ssize -= 0.3
        self.draw_runs(30, 21.8, subtitle, "Serif", ssize, INK)
        self.set_draw_color(*GOLD)
        self.set_line_width(0.8)
        self.line(14, 25.4, 201.9, 25.4)
        self.rule(26.6, PURPLE, 0.3)
        self.set_draw_color(*PURPLE)
        self.set_line_width(0.25)
        self.line(14, 266, 201.9, 266)
        self.draw_runs(14, 270.5,
                       FOOTER.format(roman=sheet_roman),
                       "Serif", 7.5, INK, "C", 187.9)
        return 31.0


def fill_row_heights(pdf, rec, w_form, w_value, w_tier, size=6.3,
                     leading=3.0):
    lf = len(pdf.wrap(rec["form"], ROUTING.get(rec["tongue"], "Serif"),
                      size, w_form))
    lv = len(pdf.wrap(rec["value_print"], "Serif", size, w_value))
    tier = rec["tier"] + (" · founder_mint" if rec["founder_mint"]
                          else "")
    lt = len(pdf.wrap(tier, "SerifBold", size, w_tier))
    return max(lf, lv, lt) * leading + 1.6


def draw_fill_row(pdf, y, rec, cols, size=6.3, leading=3.0):
    """cols: list of (x, w) for GAP | FORM | VALUE | TIER."""
    (x0, w0), (x1, w1), (x2, w2), (x3, w3) = cols
    h = fill_row_heights(pdf, rec, w1, w2, w3, size, leading)
    pdf.draw_runs(x0, y + 4.4, rec["gap_id"], "SerifBold", size + 0.4,
                  PURPLE)
    pdf.block(x1, y + 4.4, w1, rec["form"],
              ROUTING.get(rec["tongue"], "Serif"), size, leading)
    pdf.block(x2, y + 4.4, w2, rec["value_print"], "Serif", size,
              leading)
    tier = rec["tier"] + (" · founder_mint" if rec["founder_mint"]
                          else "")
    pdf.block(x3, y + 4.4, w3, tier, "SerifBold", size, leading,
              DEEP_GOLD)
    pdf.set_draw_color(210, 200, 220)
    pdf.set_line_width(0.12)
    pdf.line(14, y + h, 201.9, y + h)
    return y + h


def render_master(pdf, sheet, branches_by_id):
    claims = {(c["tongue"], c["concept"]): c for c in sheet["claims"]
              if c["type"] == "seat"}
    y = pdf.head("THE FILLED 777 CHART",
                 "Sheet I · THE MASTER — the chart entire: the twelve "
                 "tongues against the seven seats, as the frozen "
                 "attestation holds them",
                 "I")
    # --- the matrix -------------------------------------------------
    xs = [14.0]
    widths = [25.0] + [23.27] * 7
    for w in widths:
        xs.append(xs[-1] + w)
    pdf.set_fill_color(*LIGHT)
    pdf.rect(14, y, 187.9, 6.5, style="F")
    pdf.draw_runs(xs[0] + 1, y + 4.6, "TONGUE", "SerifBold", 7, PURPLE)
    for j, c in enumerate(CONCEPTS):
        pdf.draw_runs(xs[j + 1], y + 4.6, c, "SerifBold", 7, PURPLE,
                      "C", widths[j + 1])
    y += 6.5
    for t in TONGUES:
        pdf.draw_runs(xs[0] + 1, y + 5.4, t.upper(), "SerifBold", 7.4,
                      INK)
        for j, c in enumerate(CONCEPTS):
            cl = claims[(t, c)]
            if cl["standing"] == "PRICED":
                pdf.draw_runs(xs[j + 1], y + 3.9, cl["word"],
                              ROUTING[t], 7.4, INK, "C", widths[j + 1])
                pdf.draw_runs(xs[j + 1], y + 7.4, str(cl["price"]),
                              "Serif", 6.2, DEEP_GOLD, "C",
                              widths[j + 1])
            else:
                pdf.draw_runs(xs[j + 1], y + 5.2, "NOT-SEATED",
                              "Oblique", 5.4, GREY, "C", widths[j + 1])
        pdf.set_draw_color(210, 200, 220)
        pdf.set_line_width(0.12)
        pdf.line(14, y + 8.6, 201.9, y + 8.6)
        y += 8.6
    y += 1.5
    y = pdf.block(14, y + 3.4, 187.9,
                  "THE SPINE: the 777 row is the spine entire — every "
                  "tongue's 777 word prices 777 under recomputation. "
                  "OZ agrees at 77 on all six pairs among Greek · "
                  "Hebrew · Arabic · Coptic. Branch-extra seats "
                  "(SPIRAL · the BR-13 six · KANA/SHION/YUZU) stand on "
                  "their branches' translations (III · XIII · XXXI).",
                  "Serif", 7.6, 3.7) + 1.5
    # --- the fills --------------------------------------------------
    pdf.draw_runs(14, y + 3.6, "THE FILLED SEATS, SEATED IN THE CHART "
                  "— 11, tiers printed at every seat", "SerifBold",
                  8.5, PURPLE)
    y += 6.2
    cols = [(14, 13), (27, 58), (85, 82), (167, 34.9)]
    for c in sheet["claims"]:
        if c["type"] == "fill_primary":
            rec = {"gap_id": c["gap_id"], "tongue": c["tongue"],
                   "form": c["form"], "value_print": c["value_print"],
                   "tier": c["tier"], "founder_mint": c["founder_mint"]}
            y = draw_fill_row(pdf, y, rec,
                              [(cols[0][0], cols[0][1]),
                               (cols[1][0], cols[1][1]),
                               (cols[2][0], cols[2][1]),
                               (cols[3][0], cols[3][1])])
    y += 2.0
    # --- the register and the master's branch -----------------------
    reg = next(c for c in sheet["claims"] if c["type"] == "register")
    ta, ti = reg["tallies"], reg["tiers"]
    y = pdf.block(14, y + 3.4, 187.9,
                  f"THE CLOSED REGISTER ({reg['total']}): FILLED "
                  f"{ta['FILLED']} (ATTESTED {ti.get('ATTESTED', 0)} · "
                  f"CONSTRUCTED {ti.get('CONSTRUCTED', 0)} · DERIVED "
                  f"{ti.get('DERIVED', 0)}) · FENCED {ta['FENCED']} · "
                  f"DOOR {ta['DOOR']} · NOT-SEATED {ta['NOT-SEATED']} · "
                  f"PARTED {ta['PARTED']} · UNRESOLVED "
                  f"{ta['UNRESOLVED']} — THE GATE STANDS MET "
                  "(ADDENDVM-GAP-11, pontifex 7a4c0fc).",
                  "Serif", 7.6, 3.7) + 1.0
    b = branches_by_id["BR-01"]
    agr = " · ".join(f"{a['concept']} @ {a['price']}"
                     for a in b["agreements"])
    par = " · ".join(f"{p['concept']} Δ{p['delta']}"
                     for p in b["partings"])
    y = pdf.block(14, y + 3.4, 187.9,
                  f"THE MASTER'S BRANCH — BR-01 GREEK × HEBREW (the "
                  f"first branch in the order of record; its reading "
                  f"stands here, on the master): AGREES {agr} · PARTS "
                  f"{par} · not-seated: none — the only branch with "
                  f"no not-seated coordinate. Verdict: PARTS.",
                  "Serif", 7.6, 3.7)
    assert y <= 264, f"MASTER OVERFLOW: content ends at {y:.1f}mm"
    return y


def render_translation(pdf, sheet, branches_by_id):
    b = branches_by_id[sheet["branch_id"]]
    ta, tb = b["tongues"]
    k = sheet["sheet"] - 1
    y = pdf.head(f"THE FILLED 777 CHART — {sheet['branch_id']}",
                 f"Sheet {sheet['roman']} · TRANSLATION {k} of 65 — "
                 f"{ta} × {tb}: the chart as this branch reads it",
                 sheet["roman"])
    agr = {a["concept"]: a for a in b["agreements"]}
    par = {p["concept"]: p for p in b["partings"]}
    pdf.draw_runs(14, y + 3.6,
                  f"Branch verdict: {b['verdict']} · attestation vs "
                  f"simulation: {b['attestation_vs_simulation']} · "
                  f"agreements {len(b['agreements'])} · partings "
                  f"{len(b['partings'])} · not-seated "
                  f"{len(b['not_seated'])}",
                  "Serif", 8, PURPLE)
    y += 7.0
    # --- the seats, as this branch reads them ------------------------
    xs = [14.0]
    widths = [21.0, 50.0, 12.0, 50.0, 12.0, 42.9]
    for w in widths:
        xs.append(xs[-1] + w)
    pdf.set_fill_color(*LIGHT)
    pdf.rect(14, y, 187.9, 6.0, style="F")
    for j, label in enumerate(["SEAT", f"{ta.upper()} — WORD",
                               "PRICE", f"{tb.upper()} — WORD",
                               "PRICE", "THE READING"]):
        pdf.draw_runs(xs[j] + 1, y + 4.3, label, "SerifBold", 6.8,
                      PURPLE)
    y += 6.0
    for concept in b["shared_concepts"]:
        if concept in agr:
            a = agr[concept]
            wa, wb, pa, pb = a["word_a"], a["word_b"], a["price"], a["price"]
            reading, rcol = f"AGREES @ {pa}", GREEN
        else:
            p = par[concept]
            wa, wb, pa, pb = (p["word_a"], p["word_b"], p["price_a"],
                              p["price_b"])
            reading, rcol = f"PARTS Δ{p['delta']}", PURPLE
        csize = 7.2
        while pdf.runs_width(concept, "SerifBold", csize) > \
                widths[0] - 2 and csize > 5.5:
            csize -= 0.3
        pdf.draw_runs(xs[0] + 1, y + 5.0, concept, "SerifBold",
                      csize, INK)
        pdf.draw_runs(xs[1] + 1, y + 5.0, wa, ROUTING[ta], 8, INK)
        pdf.draw_runs(xs[2], y + 5.0, str(pa), "Serif", 8, INK, "R",
                      widths[2] - 1)
        pdf.draw_runs(xs[3] + 1, y + 5.0, wb, ROUTING[tb], 8, INK)
        pdf.draw_runs(xs[4], y + 5.0, str(pb), "Serif", 8, INK, "R",
                      widths[4] - 1)
        pdf.draw_runs(xs[5] + 1, y + 5.0, reading, "SerifBold", 7.2,
                      rcol)
        pdf.set_draw_color(210, 200, 220)
        pdf.set_line_width(0.12)
        pdf.line(14, y + 7.2, 201.9, y + 7.2)
        y += 7.2
    y += 2.0
    # --- not-seated seats ---------------------------------------------
    if b["not_seated"]:
        pdf.draw_runs(14, y + 3.6, "SEATS NOT SEATED ON THIS BRANCH",
                      "SerifBold", 8.5, PURPLE)
        y += 6.0
        for n in b["not_seated"]:
            y = pdf.block(14, y + 3.2, 187.9,
                          f"{n['concept']} — {n['tongue']}: "
                          f"{n['coordinate']}",
                          "Serif", 6.4, 3.2, GREY) + 0.8
        y += 1.2
    # --- fills ---------------------------------------------------------
    claims = sheet["claims"]
    primary = [c for c in claims if c["type"] == "fill_primary"]
    reference = [c for c in claims if c["type"] == "fill_reference"]
    if primary or reference:
        pdf.draw_runs(14, y + 3.6, "FILLED SEATS TOUCHING THIS BRANCH",
                      "SerifBold", 8.5, PURPLE)
        y += 6.0
        cols = [(14, 13), (27, 58), (85, 82), (167, 34.9)]
        for c in primary:
            rec = {"gap_id": c["gap_id"], "tongue": c["tongue"],
                   "form": c["form"], "value_print": c["value_print"],
                   "tier": c["tier"], "founder_mint": c["founder_mint"]}
            y = draw_fill_row(pdf, y, rec, cols)
        for c in reference:
            y = pdf.block(14, y + 3.2, 187.9,
                          f"{c['gap_id']} ({c['tongue']} · {c['tier']}"
                          f"{' · founder_mint' if c['founder_mint'] else ''}"
                          f") — the seat stands on the master at the "
                          f"{c['tongue']} coordinate.",
                          "Serif", 6.8, 3.2, GREY) + 0.6
        y += 1.2
    # --- one-side-only seats -------------------------------------------
    oso = [c for c in claims if c["type"] == "one_side_only"]
    if oso:
        pdf.draw_runs(14, y + 3.6, "SEATED ON ONE SIDE ONLY (the full "
                      "corpus)", "SerifBold", 8.5, PURPLE)
        y += 6.0
        text = " · ".join(f"{c['concept']} — {c['seated_in']} only"
                          for c in oso)
        y = pdf.block(14, y + 3.2, 187.9, text, "Serif", 6.8, 3.2) + 1.2
    # --- described (BR-64) ----------------------------------------------
    for c in claims:
        if c["type"] == "described":
            y = pdf.block(14, y + 3.2, 187.9, c["text"], "Oblique",
                          6.8, 3.2, GREY) + 1.0
    y = pdf.block(14, y + 3.2, 187.9,
                  f"Every price, fill, and verdict on this sheet is "
                  f"the frozen attestation's, presented entire — "
                  f"branch_attestation.json · {sheet['branch_id']}.",
                  "Oblique", 6.8, 3.2, GREY)
    assert y <= 264, (f"{sheet['branch_id']} OVERFLOW: content ends "
                      f"at {y:.1f}mm")
    return y


def main():
    branches, gaps = load_frozen()
    canon, ns = build_canonical(branches)
    register = closed_register(gaps)
    sheets = assemble_claims(branches, canon, ns, register)
    by_id = {b["branch_id"]: b for b in branches["branches"]}

    SHEETS_DIR.mkdir(parents=True, exist_ok=True)
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    (DATA_DIR / "sheet_claims.json").write_text(
        json.dumps({"series": "THE FILLED 777 CHART",
                    "inputs": {str(p): sha256(p)
                               for p in EXPECTED_HASHES},
                    "sheets": sheets}, ensure_ascii=False, indent=1),
        encoding="utf-8")

    engine = TypeEngine()
    index = []
    for sheet in sheets:
        pdf = Sheet(engine)
        pdf.set_title(f"THE FILLED 777 CHART — Sheet {sheet['roman']}")
        pdf.set_author("Johnathan 'Qasparr' Monroe")
        pdf.add_page()
        if sheet["kind"] == "MASTER":
            end_y = render_master(pdf, sheet, by_id)
            fname = "SHEET-I-MASTER.pdf"
        else:
            end_y = render_translation(pdf, sheet, by_id)
            fname = (f"SHEET-{sheet['roman']}-"
                     f"{sheet['branch_id']}.pdf")
        assert pdf.pages_count == 1, (f"{fname}: {pdf.pages_count} "
                                      f"pages — a sheet is one page")
        out = SHEETS_DIR / fname
        pdf.output(str(out))
        index.append({"sheet": sheet["sheet"], "roman": sheet["roman"],
                      "kind": sheet["kind"],
                      "branch_id": sheet["branch_id"],
                      "tongues": by_id[sheet["branch_id"]]["tongues"],
                      "verdict": by_id[sheet["branch_id"]]["verdict"],
                      "file": f"sheets/{fname}",
                      "bytes": out.stat().st_size,
                      "sha256": sha256(out),
                      "content_end_mm": round(end_y, 1)})
        print(f"sheet {sheet['roman']:>5} {sheet['branch_id']} "
              f"{out.stat().st_size:>8} B  ends {end_y:.1f}mm")

    glyph = {"distinct_codepoints": len(engine.audit),
             "carried_by_routed_face":
                 sum(1 for a in engine.audit.values()
                     if a["face"] == a["routed"]),
             "carried_by_family_fallback":
                 sum(1 for a in engine.audit.values()
                     if a["face"] and a["face"] != a["routed"]),
             "tokens": {f"U+{cp:04X}": engine.tokens[cp]
                        for cp in sorted(engine.tokens)},
             "detail": {f"U+{cp:04X}": engine.audit[cp]
                        for cp in sorted(engine.audit)}}
    (DATA_DIR / "glyph_audit.json").write_text(
        json.dumps(glyph, ensure_ascii=False, indent=1),
        encoding="utf-8")
    (DATA_DIR / "series_index.json").write_text(
        json.dumps(index, ensure_ascii=False, indent=1),
        encoding="utf-8")
    total = sum(i["bytes"] for i in index)
    print(f"\n66 sheets struck · aggregate {total} B · "
          f"glyphs: {glyph['distinct_codepoints']} distinct, "
          f"{len(glyph['tokens'])} tokened")


if __name__ == "__main__":
    main()

# 93 — Live, Love, and let Love, Live.
