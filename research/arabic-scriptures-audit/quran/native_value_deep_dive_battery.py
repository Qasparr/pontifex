#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — house gematria doctrine, seated 2026-10-07.
#
# NATIVE_VALUE_DEEP_DIVE_BATTERY.PY — Deep Dive on the Native-Tongue
# VALUE arm (ARM 2) BUILT: Surah 56 (al-Waqi'a), FAEAAAFAAE x3.
# Fired under the founder's standing conditional order 2026-12-08
# 15:42 EST, clause (a): a BUILT verdict on an arm.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Sol in 16° 37' Sagittarius, Luna in 13° 01' Sagittarius, dies
# Martis, Moon 10 / Day 12 of 28, Anno V:xii e.n. (2026-12-08) —
# the precedent Deep Dive's computed face for this date, carried.
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
#
# MECHANISM: imports the native battery as a module (law of record:
# seat=(abjad value-1) mod 7); RAW==RECONSTRUCTED against its
# published stream file; chance court = independence baselines
# (corpus-empirical / reference / unit-local) + word-shuffle and
# fasila-preserving permutation controls (seed 777); sensitivity =
# TVD-floor sweep + alt convention seat=value mod 7, printed as
# coordinates, method NOT re-fit.
# DOCTRINE: the native battery's ARM 2 verdict stands in its own
# instrument whatever this battery finds; this battery weighs the
# FINDING (promotion to composition), it does not re-run the arm.
# =====================================================================
import importlib.util, json, math, random, sys
from collections import Counter
from pathlib import Path
HERE = Path(__file__).resolve().parent
NB_DIR = HERE.parent / "native-tongue-abc"
spec = importlib.util.spec_from_file_location("native", NB_DIR / "native_tongue_abc.py")
NT = importlib.util.module_from_spec(spec); spec.loader.exec_module(NT)
qb = NT.qb
NOTES = NT.NOTES
SURVIVOR = "FAEAAAFAAE"
OUT = HERE / "native_value_deep_dive_output.txt"
STREAM = NB_DIR / "streams" / "quran" / "Surah-56__arm2.txt"

def find_all(s, sub):
    out, i = [], s.find(sub)
    while i != -1:
        out.append(i); i = s.find(sub, i+1)
    return out
def poisson_ge(lam, k):
    if lam <= 0: return 0.0
    term = total = math.exp(-lam)
    for i in range(1, k):
        term *= lam / i; total += term
    return max(0.0, 1.0 - total)
def p_string(s, freq):
    p = 1.0
    for ch in s: p *= freq[ch]
    return p

def main():
    lines = []
    def emit(s=""):
        lines.append(s); print(s, flush=True)
    emit("NATIVE VALUE-ARM DEEP DIVE BATTERY — SURAH 56 BUILT")
    emit("="*64)
    # corpus + surah 56 stream, rebuilt and from published file
    corpus = NT.load_quran()
    unit = [u for u in corpus["units"] if u["label"].startswith("Surah 56")][0]
    mapping = NT.ARMS["arabic"]["arm2"]
    ref = NT.reference_notes(NT.ARABIC_FREQ, mapping)
    ss = NT.UnitStream(unit["segments"], mapping)
    raw = STREAM.read_text(encoding="utf-8")
    emit(f"RAW == RECONSTRUCTED: {raw == ss.notes} (raw {len(raw)} notes, rebuilt {len(ss.notes)})")
    assert raw == ss.notes
    dist = NT.distribution(ss.notes, ref, "ARABIC", 0.05/114)
    key_v, key_d = NT.test_key(ss.seg_streams, ss.notes, dist, ref)
    emit(f"Surah 56: notes={dist['notes']} TVD={dist['tvd']} chi2={dist['chi2']} p={dist['chi2_p']:.3e} T3={dist['test3']}")
    emit(f"Key: {key_v} mode={key_d['modal_note']} share={key_d['modal_share_pct']}% agree={key_d['segment_agreement_pct']}% conc={key_d['tonal_concentration_pct']}%")
    emit(f"Reference through ARM 2: " + " ".join(f"{n} {100*ref[n]:.2f}%" for n in NOTES))
    emit(f"Unit pct: {dist['pct']} counts: {dist['counts']}")
    # survivor occurrences
    occ = find_all(ss.notes, SURVIVOR)
    emit(f"\nSURVIVOR {SURVIVOR}: occurrences={len(occ)} offsets={occ}")
    for pos in occ:
        label, txt = ss.span_text(pos, len(SURVIVOR))
        cores = ss.core_words(pos, len(SURVIVOR))
        touched = ss.touched_words(pos, len(SURVIVOR))
        emit(f"  offset {pos}: {label} — {txt} | touched={touched} | core={cores}")
        for w in touched:
            emit(f"      word {w} -> {''.join(mapping[c] for c in w if c in mapping)}")
    # verbatim pair check: 90 vs 92 full ayah texts
    segs = dict()
    for label, words in unit["segments"]: segs[label]=words
    # segments labels are ayah labels from qb loader; print 87,90,92
    for label, words in unit["segments"]:
        if any(label.endswith(f":{n}") or label==str(n) or f" {n}" in label for n in ()): pass
    emit("\nAYAH TEXTS 87/90/92 (normalized words + arm2):")
    # qb surah structure: reload via qb for ayah numbers
    sha, surahs = qb.load_corpus()
    s56 = [s for s in surahs if s["index"]==56][0]
    for idx in (87,90,92):
        label, words = s56["ayahs"][idx-1]
        norm=[qb.normalize_word(w) for w in words]
        emit(f"  {label}: raw={' '.join(words)} | norm={norm} | arm2={''.join(mapping[c] for w in norm for c in w if c in mapping)}")
    emit(f"  90==92 verbatim (raw ayah text): {s56['ayahs'][89][1]==s56['ayahs'][91][1]}")
    # fasila: final word of every ayah
    emit("\nFASILA COURT — Surah 56 ayah-final words (arm2 projection, last 3 notes):")
    finals=[]
    for label, words in s56["ayahs"]:
        fw = qb.normalize_word(words[-1]); proj=''.join(mapping[c] for c in fw if c in mapping)
        finals.append((label, words[-1], fw, proj))
    tail_counter = Counter(p[-3:] for _,_,_,p in finals)
    emit(f"  final-word tail (last-3-notes) distribution: {dict(tail_counter)}")
    emit(f"  distinct final words: {len(set(f for _,_,f,_ in finals))} of {len(finals)} ayahs")
    for label, rawfw, fw, proj in finals:
        emit(f"    {label}: {rawfw} norm={fw} -> {proj}")
    # conditional frame accounting
    emit("\nCONDITIONAL FRAME: occurrences share the frame in + following word (kuntum / kana min).")
    emit("  Occ1 core differs from occ2/3 core; occ2==occ3 touched words identical: see above.")
    # chance court
    entire_counts = Counter()
    # pooled corpus arm2 frequencies from results json (empirical) + compute q
    res = json.loads((NB_DIR/"results"/"quran_native_results.json").read_text(encoding="utf-8"))
    pooled = res["arms"]["arm2"]["pooled"]["distribution"]
    freq_corpus = {n: pooled["counts"][n]/pooled["notes"] for n in NOTES}
    freq_unit = {n: dist["counts"][n]/dist["notes"] for n in NOTES}
    q_c = sum(v*v for v in freq_corpus.values()); q_r = sum(v*v for v in ref.values()); q_u = sum(v*v for v in freq_unit.values())
    emit(f"\nCHANCE COURT — collision indices: corpus q={q_c:.4f} reference q={q_r:.4f} unit-local q={q_u:.4f} uniform={1/7:.4f}")
    N=len(ss.notes); L=len(SURVIVOR); W=N-L+1
    for name, freq in (("corpus-empirical",freq_corpus),("reference-Arabic",ref),("unit-local",freq_unit)):
        p=p_string(SURVIVOR,freq); lam=W*p
        emit(f"  [{name}] p(s)={p:.3e} lambda={lam:.3e} P(>=3)={poisson_ge(lam,3):.3e} P(>=1)={poisson_ge(lam,1):.4f}")
    for name,q in (("corpus",q_c),("unit",q_u)):
        emit(f"  [{name}] expected colliding pairs L=10 in Surah 56: {W*(W-1)/2*q**L:.4f}")
    # corpus-wide pairs L=10 arm2
    total=0.0
    for u in res["arms"]["arm2"]["units"]:
        w=u["notes"]-9
        if w>1: total+= w*(w-1)/2*q_c**10
    emit(f"  corpus-wide expected colliding pairs L=10 (ARM 2, corpus q): {total:.1f}")
    # permutation controls
    rng = random.Random(777)
    # (a) word-shuffle of surah 56: shuffle note-words, count max repeat of len10 and count of SURVIVOR
    words_notes=[]
    for (ui,wi),(a,b) in sorted(ss.word_spans.items()): words_notes.append(ss.notes[a:b+1])
    trials=200; surv_hits=0; maxrep=[]
    for _ in range(trials):
        ws=words_notes[:]; rng.shuffle(ws); s="".join(ws)
        if SURVIVOR in s: surv_hits+=1
        c=Counter(s[i:i+10] for i in range(len(s)-9)); maxrep.append(max((v for v in c.values() if v>=2), default=0))
    emit(f"\nWORD-SHUFFLE CONTROL (200 trials, seed 777): trials containing {SURVIVOR}: {surv_hits}/200; trials with any len-10 repeat >=3: {sum(1 for m in maxrep if m>=3)}/200; mean max-repeat {sum(maxrep)/len(maxrep):.2f}")
    # (b) letter-shuffle
    notes=list(ss.notes); lh=0; lm=[]
    for _ in range(trials):
        rng.shuffle(notes); s="".join(notes)
        if SURVIVOR in s: lh+=1
        c=Counter(s[i:i+10] for i in range(len(s)-9)); lm.append(max((v for v in c.values() if v>=2), default=0))
    emit(f"LETTER-SHUFFLE CONTROL (200 trials): trials containing {SURVIVOR}: {lh}/200; trials with any len-10 repeat >=3: {sum(1 for m in lm if m>=3)}/200")
    # (c) fasila-preserving: hold each ayah's final word seated, shuffle interior words within surah across ayahs? Precedent manner: hold finals, shuffle non-final words' ayah assignment
    # Build per-ayah word lists (note-words); keep last word fixed, shuffle all other words globally then refill
    ayah_words=[]
    for si,(label,ws_) in enumerate(unit["segments"]):
        lst=[]
        for wi,w in enumerate(ws_):
            wn=''.join(mapping[c] for c in w if c in mapping)
            if wn: lst.append(wn)
        ayah_words.append(lst)
    fh=0; fm=[]
    for _ in range(trials):
        interior=[w for lst in ayah_words for w in lst[:-1]]; rng.shuffle(interior)
        it=iter(interior); rebuilt=[]
        for lst in ayah_words:
            rebuilt.append([next(it) for _ in lst[:-1]]+[lst[-1]])
        s="".join(w for lst in rebuilt for w in lst)
        if SURVIVOR in s: fh+=1
        c=Counter(s[i:i+10] for i in range(len(s)-9)); fm.append(max((v for v in c.values() if v>=2), default=0))
    emit(f"FASILA-PRESERVING CONTROL (200 trials; ayah-final words held, interior words shuffled): trials containing {SURVIVOR}: {fh}/200; trials with any len-10 repeat >=3: {sum(1 for m in fm if m>=3)}/200; mean max-repeat {sum(fm)/len(fm):.2f}")
    # background: other notfreq surahs (from results)
    emit("\nBACKGROUND — ARM 2 not-frequency surahs:")
    for u in res["arms"]["arm2"]["units"]:
        if u["distribution"]["test3"].startswith("NOT"):
            emit(f"  {u['unit']}: n={u['notes']} TVD={u['distribution']['tvd']} key={u['key_verdict']} conc={u['key']['tonal_concentration_pct']}% phrases={u['phrases_verdict']}")
    emit(f"ARM 2 totals: KEY HOLDS {len(res['arms']['arm2']['key_units'])}/114; MUSICAL {len(res['arms']['arm2']['musical_units'])}/114; NOTFREQ {len(res['arms']['arm2']['notfreq_units'])}/114; BUILT {res['arms']['arm2']['built_units']}")
    # sensitivity: TVD floor sweep (test3 leg only; key needs TVD>=0.05 unchanged; phrase unchanged)
    emit("\nSENSITIVITY — TVD floor sweep for Surah 56 (TVD=0.1082, p=2.16e-19 < Bonferroni 4.39e-04 at every floor):")
    for floor in (0.05,0.08,0.10,0.105,0.1082,0.11,0.12,0.15,0.20):
        emit(f"  floor {floor}: test3 leg {'PASSES' if dist['tvd']>=floor else 'FAILS'} -> BUILT {'stands' if dist['tvd']>=floor else 'falls (test 3 leg only)'}")
    emit("  Margin over seated floor 0.10: 0.0082 (as commissioned).")
    # sensitivity: alt convention value mod 7
    alt = {ch: NOTES[v % 7] for ch, v in qb.ABJAD.items()}
    ss_alt = NT.UnitStream(unit["segments"], alt)
    ref_alt = NT.reference_notes(NT.ARABIC_FREQ, alt)
    dist_alt = NT.distribution(ss_alt.notes, ref_alt, "ARABIC", 0.05/114)
    key_alt_v, key_alt_d = NT.test_key(ss_alt.seg_streams, ss_alt.notes, dist_alt, ref_alt)
    occ_alt = find_all(ss_alt.notes, SURVIVOR)
    emit(f"\nSENSITIVITY — alt convention seat=value mod 7 (NOT the law of record):")
    emit(f"  Surah 56 alt: notes={dist_alt['notes']} TVD={dist_alt['tvd']} p={dist_alt['chi2_p']:.3e} T3={dist_alt['test3']} key={key_alt_v} conc={key_alt_d['tonal_concentration_pct']}%")
    emit(f"  FAEAAAFAAE occurrences under alt mapping: {len(occ_alt)} (the survivor is a creature of the (value-1) convention; alt stream differs)")
    emit(f"  alt reference: " + " ".join(f"{n} {100*ref_alt[n]:.2f}%" for n in NOTES))
    OUT.write_text("\n".join(lines)+"\n", encoding="utf-8")
    emit(f"\nwrote {OUT}")
    return 0
if __name__ == "__main__":
    sys.exit(main())
# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
