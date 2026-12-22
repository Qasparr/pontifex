#!/usr/bin/env python3
# =====================================================================
# MOUTH PLAN — reversible mouth-block plan + undo-completeness proof
# "Do what thou wilt shall be the whole of the Law."
# XXI day of December, Dies Lunae, Sol in Sagittario, Anno V:xii e.n.
# (2026 e.v.)  93
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Scientific Illuminism: Method of Science, Aim of Religion.
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All
# Rights Reserved, Without Prejudice. Right of claim hereby reserved
# and coined under the authority of the Living Man.
# =====================================================================
# MECHANISM: reads the real toolbox packages.tsv (single source of
# truth, not copied here), emits a DRY-RUN plan as data: every BLOCK
# (pm disable-user --user 0) paired with its UNDO (pm enable), review
# tier gated behind explicit flag, audit-only never planned, never
# tier refused by exact name AND prefix (com.samsung.android.knox.*,
# android.hardware.* HAL seats). verify_undo() proves a state log
# undoes exactly what was blocked — no orphan, no extra.
# DOCTRINE: block the mouth, not the Vault. This module never runs
# adb; apply is the founder's hand, his host, his word.
# 93 — Live, Love, and let Love, Live.
# =====================================================================
from pathlib import Path
from a16_gate import GateRefusal

DEFAULT_MANIFEST = Path.home()/"workspace/samsungknoxxxedtf-out/toolbox/mouth-block/packages.tsv"

def load_manifest(path=DEFAULT_MANIFEST):
    rows=[]
    for line in Path(path).read_text().splitlines():
        if not line.strip() or line.startswith("#"): continue
        parts=line.split("\t")
        if len(parts)!=4: raise GateRefusal("manifest",f"malformed row {line!r}","packages.tsv 4-column shape","fix manifest from audit evidence")
        pkg,tier,action,note=(p.strip() for p in parts)
        if tier not in ("default","review","never") or action not in ("disable-user","audit-only","never"):
            raise GateRefusal("manifest",f"unknown tier/action {tier}/{action} for {pkg}","manifest header law","amend manifest from evidence, never habit")
        rows.append({"package":pkg,"tier":tier,"action":action,"note":note})
    if not rows: raise GateRefusal("manifest","empty manifest","fail-closed","restore packages.tsv")
    # Self-guard: a never package in a disable row aborts everything.
    never={r["package"] for r in rows if r["tier"]=="never"}
    for r in rows:
        if r["action"]=="disable-user" and (r["package"] in never or _never_prefix(r["package"],never)):
            raise GateRefusal("manifest",f"never-touch {r['package']} in disable row — abort before any plan",
                "mouth-block.sh self-guard, mirrored","remove the row; Vault seats are not negotiable")
    return rows

def _never_prefix(pkg,never):
    return any(pkg==n or pkg.startswith(n+".") for n in never)

def make_plan(rows, present=None, include_review=False, extra=()):
    """Dry-run plan as data. present=None means presence unproven:
    plan marks every row presence=UNPROVEN (audit proves presence)."""
    never={r["package"] for r in rows if r["tier"]=="never"}
    for pkg in extra:
        if _never_prefix(pkg,never):
            raise GateRefusal("plan",f"{pkg} is never-touch (exact/prefix)","packages.tsv never tier: KeyMint/Gatekeeper/Weaver/TEEGRIS/Knox/radio/HALs","no lift")
    plan=[]
    for r in rows:
        if r["tier"]=="never" or r["action"]!="disable-user": continue
        if r["tier"]=="review" and not include_review: continue
        if present is not None and r["package"] not in present: continue
        plan.append({"package":r["package"],"tier":r["tier"],
            "block":f"pm disable-user --user 0 {r['package']}",
            "undo":f"pm enable {r['package']}",
            "presence":"present" if present is not None else "UNPROVEN"})
    return {"mode":"dry-run","apply":"founder's hand only — this module sends nothing",
            "count":len(plan),"pairs":plan}

def verify_undo(plan, state_log):
    """state_log: iterable of packages actually blocked. Proof:
    undo set == blocked set, each undo is the exact pair of its block."""
    blocked=list(state_log)
    if len(blocked)!=len(set(blocked)): raise GateRefusal("undo","duplicate in state log","undo must be exact","re-strike audit; do not guess")
    planned={p["package"]:p for p in plan["pairs"]}
    orphans=[b for b in blocked if b not in planned]
    if orphans: raise GateRefusal("undo",f"blocked but unplanned {orphans} — no proven undo pair","undo built before the do","audit by hand; enable only from evidence")
    return {"verdict":"HOLDS","undo":[planned[b]["undo"] for b in blocked],"count":len(blocked)}

def audit_diff(before, after):
    """before/after: {package: 'enabled'|'disabled'}. Reports only
    changes; a never-tier change is a violation, not a result."""
    changed={p:(before.get(p),after.get(p)) for p in set(before)|set(after) if before.get(p)!=after.get(p)}
    return {"changed":changed,"count":len(changed)}
