# =====================================================================
# 93 — THE YELLOW BRICKS · THE SIXTY-SIX — THE BRICK LEDGER AS DATA
# ---------------------------------------------------------------------
# Authorship attributed exclusively to Johnathan "Qasparr" Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice).
# A Scientific Illuminist seating of the sixty-six roads.
# Method of Science, Aim of Religion.
#
# MECHANISM: the sixty-six are the Familia's branch manifests of
# record — BR-01..BR-66, the C(12,2) = 66 unordered pairings of the
# PRIOR twelve tongues, seated as manifest JSONs in
# pontifex/fonts/lex-stellarrvm-family-66/branches/, each SHA-256'd
# in BUILD-DATA.json. This module reads those manifests directly;
# no pairing, status, or spelling is retyped by hand. Each branch
# carries FOUR bricks, in road order:
#   1. The Manifest Seated      — LAID for all 66 (the file stands).
#   2. The Offset Law / Head Proof — LAID where the manifest's own
#      status is BUILT (12); AHEAD at BOUNDARY (30) and UNBUILT (24),
#      the manifest's words carried verbatim into the note.
#   3. The Five Outputs Filed   — AHEAD for all 66: the manifest
#      names five required outputs; no branch's five-output dossier
#      stands filed complete in the record. Register verification
#      is work toward them, not the dossier itself.
#   4. The Pairing Sung        — AHEAD for all 66: no render of
#      record sings a seated pairing against itself (the EN/JA pilot
#      pairs two tongues of the NEW roster, not a seated branch).
#
# DOCTRINE: the parting of record prints with the ledger — the
# seated manifests pair the PRIOR twelve (family-66 build), while
# the upgrade's Plate VII distribution counts the NEW twelve's
# pairings. The number 66 carries; the pairings are two sets, and
# this ledger roads the set that stands manifested and hashed.
# =====================================================================
import glob
import json
import os

HOME = os.path.expanduser("~")
BRANCH_DIR = os.path.join(
    HOME, "workspace/pontifex/fonts/lex-stellarrvm-family-66/branches")

FIVE_OUTPUTS = ("offset_map \u00b7 shared_values \u00b7 partings \u00b7 "
                "gap_applications \u00b7 null_results")


def _status_code(status):
    """MECHANISM: the manifest's status string opens with its census
    word; the brick takes its status from that word alone."""
    if status.startswith("BUILT"):
        return "BUILT"
    if status.startswith("BOUNDARY"):
        return "BOUNDARY"
    return "UNBUILT"


def load_branches():
    """Read the 66 manifests of record, in BR order, and build the
    four-brick ledger row for each. Asserts the census of record:
    66 manifests — BUILT 12 \u00b7 BOUNDARY 30 \u00b7 UNBUILT 24."""
    rows = []
    for path in sorted(glob.glob(os.path.join(BRANCH_DIR, "BR-*.json"))):
        with open(path, encoding="utf-8") as fh:
            m = json.load(fh)
        code = _status_code(m["status"])
        pair = f"{m['tongue_a']} \u2014 {m['tongue_b']}"
        if code == "BUILT":
            proof = ("LAID",
                     "Manifest status of record: BUILT \u2014 offset law / head proof "
                     "verified in the Branch-Offset Register.")
        elif code == "BOUNDARY":
            proof = ("AHEAD",
                     "Manifest status of record: BOUNDARY \u2014 the register prints "
                     "where it stops; fill by sound / digits / native numerals, no "
                     "false zero claim. The brick ahead: the boundary closed cell by cell.")
        else:
            proof = ("AHEAD",
                     "Manifest status of record: UNBUILT \u2014 needs cell-by-cell offset "
                     "check; fill shown for audit, not assumed. The brick ahead: the check run.")
        rows.append({
            "branch": m["branch_id"],
            "pair": pair,
            "family": m["family"],
            "status_code": code,
            "bricks": [
                ("The Manifest Seated", "LAID",
                 f"branches/{m['branch_id']}.json stands under the pairing rule "
                 "(references two tongue families; mints no glyphs of its own); "
                 "SHA-256 carried in BUILD-DATA.json."),
                ("The Offset Law / Head Proof", proof[0], proof[1]),
                ("The Five Outputs Filed", "AHEAD",
                 f"The manifest names five required outputs ({FIVE_OUTPUTS}); no "
                 "branch's five-output dossier stands filed complete in the record. "
                 "The brick ahead: the dossier filed."),
                ("The Pairing Sung", "AHEAD",
                 "No render of record sings this pairing against itself; the EN/JA "
                 "pilot pairs two tongues of the new roster, not a seated branch. "
                 "The brick ahead: the pair sung."),
            ],
        })
    codes = [r["status_code"] for r in rows]
    assert len(rows) == 66, len(rows)
    assert codes.count("BUILT") == 12, codes.count("BUILT")
    assert codes.count("BOUNDARY") == 30, codes.count("BOUNDARY")
    assert codes.count("UNBUILT") == 24, codes.count("UNBUILT")
    return rows


def counts(rows):
    """Counts computed from the rows, never typed."""
    total = laid = 0
    for r in rows:
        for _name, status, _note in r["bricks"]:
            total += 1
            laid += (status == "LAID")
    return total, laid, total - laid


if __name__ == "__main__":
    rows = load_branches()
    t, l, a = counts(rows)
    print(f"SIXTY-SIX: {len(rows)} branches x 4 bricks = {t} - LAID {l} - AHEAD {a}")
# 93 — Live, Love, and let Love, Live.
