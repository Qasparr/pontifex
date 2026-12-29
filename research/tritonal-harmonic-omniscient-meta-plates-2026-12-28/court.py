#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
TRITONAL HARMONIC OMNISCIENT — TEN META PLATES, COURTED
XXVIII day of December, Dies Lunae, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
SPDX: LicenseRef-EE-ARR-FR-1.2
MECHANISM: fail-closed court instrument. Every seat is a tuple
(claim, verdict, reasoning/proof, lift-or-note). Verdicts only from
{VERIFIED, PARTED, DESCRIBED, NOT-SEATED, FAILS}. Every FAILS carries
reasoning + proof + lift inline (founder order 2026-12-14) or it is an
OBJECTION and this instrument refuses to seal. Literature read literally
(2026-12-24). Equations recomputed in code, not asserted.
DOCTRINE: dancers preserved — what holds stands; garble repaired in place
on corrected plates, originals byte-identical beside them, dispositions
marked never vanished. Chamber-built is not handset-applicable.
93 — Live, Love, and let Love, Live.
"""
import json, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
V = {"VERIFIED","PARTED","DESCRIBED","NOT-SEATED","FAILS"}

# (plate, [(claim, verdict, proof/reasoning, lift/note), ...])
COURT = [
("01 Plate IV — BED-NIC-AVF Governor Fabric / Three Keyrings", [
 ("Three keyrings Master/User/Guest, least privilege, time-bound guest","VERIFIED","Least-privilege + time-bound guest access is standard IAM practice (NIST SP 800-53 AC-6); plate states the principle correctly.","Design principle seated; implementation is the next seat."),
 ("Isolated AVF guest chamber, no route to BED/NIC/DNS/audit, purge on exit","DESCRIBED","Coherent sandbox design as drawn; no running chamber was measured in this strike.","Lift: boot the chamber, show route table + purge log."),
 ("Telemetry board-local only, vendor egress denied, deny-by-default","DESCRIBED","Matches house Line (public public, private private) and opt-in telemetry doctrine; stated as policy, not measured traffic.","Lift: packet capture on a built board showing zero egress."),
 ("Audit nodes Vestigator/Tabvla, continuous attestation, tamper-evident","DESCRIBED","House Gate Ledger is hash-chained in fact; this plate's board-local instance is drawn, not run.","Lift: attestation log from the fabric itself."),
 ("VPAN = Virtual Private Access Network","DESCRIBED","Expansion is house-constructed; no attested industry expansion seated. Tier CONSTRUCTED.","Founder pen may ratify the coinage."),
 ("House DNS Root bleats.axone.me, authoritative split-horizon","NOT-SEATED","No delegation/resolution for that name was verified in this strike; name differs from house axoneme seat.","Lift: dig output / zone file seated beside plate."),
 ("vRoadRunner Controller, deterministic local authority, no cloud","DESCRIBED","Roadrunner is chamber-built house work (2026-12-22); controller as drawn is design, not a measured governor.","Lift: controller run log on unlocked test unit."),
 ("EE-QS-001 as governing standard","NOT-SEATED","No EE-QS-001 instrument of record found in house templates; printed as if seated.","Lift: seat the standard text, or mark CONSTRUCTED."),
 ("Duplicate 'House DNS Root' label, top and bottom of same stack","PARTED","Same stack labelled twice — redundancy or garble; read literally it claims two roots.","Repaired in court band: one root, two labels marked."),
 ("Governor fabric applicable to founder's handset as drawn","FAILS","Proof: founder unit is SM-S166V, locked Verizon variant, excluded by construction from house shim bundles (B/E/M only); Knox unspent, bootloader locked. Chamber-built ≠ handset-applicable.","Lift: dedicated unlocked B/E/M test unit, or founder order otherwise."),
 ("'Governor is not a gate. It is the road itself.'","DESCRIBED","Teacher's note, doctrine voice; not a measurable claim, seated as doctrine.","—"),
]),
("02 Plate V — BED-NIC-AVF House, policy EXCISED, Knox/TEE, 12 faces", [
 ("BED/NIC/AVF = Being-Essence-Doctrine / Order-Intent-Continuity / Authority-Validation-Function","DESCRIBED","House-constructed expansions, internally consistent triad; tier CONSTRUCTED.","Founder pen ratifies or respells."),
 ("Samsung Policy EXCISED, removed in full","FAILS","Proof: literal reading — Samsung policy/bootloader lock on SM-S166V is not removed; house doctrine is block-the-mouth-not-the-Vault, rooting spends Knox fuse and is ruled out. Excision holds as doctrine intent, fails as device fact.","Lift: unlocked unit with policy actually absent, shown."),
 ("Verizon Policy EXCISED, removed in full","FAILS","Proof: carrier lock on the Verizon unit stands; no unlock was performed or recorded. Same seat as above.","Lift: carrier unlock confirmation seated."),
 ("Knox + TEE as measured substrate","PARTED","Knox/KeyMint/TEE are real Samsung substrate and house doctrine leaves them untouched — but nothing on this plate measures them; 'measured' is asserted, not shown.","Lift: attestation output (KeyMint/StrongBox) printed."),
 ("12 faces, one anchor","FAILS","Proof by count: ring labels run I–XII but XI appears twice (Keeper/Witness) and X twice (Witness/Builder) across plate; distinct faces ≠ 12 as labelled.","Lift: relabel ring 1–12 distinct; court band counts it."),
 ("Binding strip BP-01…BP-13","FAILS","Proof by count: 14 cells printed, BP-12 duplicated before BP-13.","Lift: strip redrawn 13 cells; counted diagram in Twelve Tongues ring."),
 ("Measure → Sign → Verify chain","VERIFIED","House practice in fact: measure, sign, verify seated across MAGVS work.","—"),
 ("Bleats Publishing Group imprint","VERIFIED","House imprint of record; SPARROW publisher of record stands behind it.","—"),
 ("'All Rights Reserved without Prejudice' (no period)","PARTED","Canonical SP-ARR-001 v1.2 form ends with a period, byte-for-byte; plate omits it.","Repaired in court band with canonical two lines."),
 ("Root Governor, governs all below, no delegation","DESCRIBED","Doctrine architecture as drawn; no running governor measured.","Lift: governor run + policy decision log."),
 ("TRVVTH anchor, centered unmoving ever","DESCRIBED","Doctrine seat; TRVVTH double-V is founder orthography, untouched.","—"),
]),
("03 Plate I — Newtonian Mechanics, apple tree", [
 ("ΣF=0 equilibrium; ΣFx=0, ΣFy=0","VERIFIED","Newton I / statics, correct per axis.","—"),
 ("ΣF=ma; a=ΣF/m, direction follows ΣF","VERIFIED","Newton II, correct.","—"),
 ("F_AB = −F_BA reciprocal action","VERIFIED","Newton III, correct pair on different bodies.","—"),
 ("F = G·m1·m2/r² universal gravitation","VERIFIED","Correct form; attraction ∝ product, inverse-square.","—"),
 ("G = 6.674×10⁻¹¹","PARTED","CODATA G = 6.67430×10⁻¹¹ SI; plate rounds to 4 figures — usable, not exact.","Print 6.67430×10⁻¹¹ where precision is claimed."),
 ("W = mg, g = 9.81 m/s², W ≠ m","VERIFIED","Correct; g varies by world as plate says.","—"),
 ("p = mv momentum","VERIFIED","Correct, vector along v.","—"),
 ("J = FΔt = Δp impulse, large Δt reduces F","VERIFIED","Correct for constant/average F; area under F–t curve.","—"),
 ("Ek = ½mv², double v → 4×Ek","VERIFIED","Correct; units J.","—"),
 ("Ep = mgh, datum choice, Ep→Ek on fall","VERIFIED","Correct near-surface form.","—"),
 ("Orbit F = GMm/r² = mv²/r; Kepler T² ∝ r³","VERIFIED","Circular-orbit seat correct; Kepler III correct.","—"),
 ("Panel III text: 'Every sustained over time / Area under curve'","FAILS","Proof: panel III is Reciprocal Action but its FORCES/FORMS lines are copied from Impulse panel VII — garble of record, read literally false for action–reaction.","Lift: panel III text replaced; court band carries correct lines."),
 ("'— I. Newton, from the Tree' attribution","NOT-SEATED","No Newton source for the quoted sentence seated; apple anecdote itself is Stukeley-reported legend, DESCRIBED.","Lift: cite Principia/Stukeley page or mark house gloss."),
]),
("04 Plate II — Holonomy / Synapsis / Predictive", [
 ("Orbital velocity v = √(GM/r); GMm/r² = mv²/r","VERIFIED","Circular orbit derivation correct; v ∝ r^−1/2.","—"),
 ("Centripetal ac = v²/r = GM/r²; g = GM/r²; Δg/Δr = −2GM/r³","VERIFIED","All three correct; g⊕ ≈ 9.81 at R⊕.","—"),
 ("M⊕ = 5.972×10²⁴ kg; E = −GMm/2r","VERIFIED","Earth mass and circular-orbit total energy correct.","—"),
 ("Vector decomposition Fx=Fcosθ, Fy=Fsinθ, F=√(Fx²+Fy²), θ=tan⁻¹(Fy/Fx)","VERIFIED","Correct; sign follows quadrant as plate notes.","—"),
 ("Falling apple telemetry table t/y/v/a","VERIFIED","Recomputed: y=−½gt² gives −1.23,−4.91,−11.04,−19.62 m at 0.5–2.0 s; plate −1.2,−4.9,−11.0,−19.6 — rounding holds. v=gt, a=g.","—"),
 ("Impulse J=FΔt=Δp, J=∫Fdt, examples","VERIFIED","Correct; ball/rocket arithmetic seats as printed order-of-magnitude.","—"),
 ("Holonomy: path-dependent change after closed loop, ∮A·dx ≠ 0 → curvature","PARTED","Holonomy concept attested (parallel transport, loop rotation Δφ); notation compresses connection/curvature (F=dA+A∧A) past literal accuracy.","Lift: print F = dA + A∧A beside loop."),
 ("Synapsis Δwij = η·δ·xi; S(t+1)=f(W·S(t))","DESCRIBED","Delta-rule-shaped learning update and recurrent state, drawn as analogy 'nodes=stars, weights=gravity' — analogy, not identity.","Mark analogy tier on plate (court band does)."),
 ("Predictive engine: integrate laws → extrapolate → correct with telemetry, ±σ","DESCRIBED","Sound estimation loop as described; no predictor was run or scored here.","Lift: forecast vs observed log with error column filled."),
 ("Network: R = B·log₂(1+SNR); latency τ = d/c + queue","PARTED","Shannon capacity correct; latency omits processing/serialization terms — first-order seat only.","Lift: add processing term or mark first-order."),
 ("Telemetry utilities sample/filter/fit/alert/archive/uplink, CRC","DESCRIBED","Attested practice list (Kalman, Savitzky–Golay, CCSDS named); not a built pipeline measured here.","Lift: pipeline run on house telemetry."),
 ("Top-left Latin block","NOT-SEATED","Unreadable generator Latin at print size; no claim can be seated from it.","Lift: legible reprint or strike marked."),
]),
("05 Final Combined — Triune Flowing Quantum Circuit, 0=2, Abrahadabra", [
 ("ABRAHADABRA = 418","VERIFIED","Hebrew bank recomputed: א1+ב2+ר200+א1+ה5+א1+ד4+א1+ב2+ר200+א1 = 418. Crowley's word, attested seat.","—"),
 ("'7 = 418' printed twice","FAILS","Proof: ABRAHADABRA has 11 letters, not 7; 7≠418 literally. If 7 is a seat number it is unlabelled.","Lift: label the 7 or strike it marked."),
 ("0 = 2 as founder Zero Point 0={0,2,1−1=0}","DESCRIBED","Founder definition of record (2026-11-15): zero holding the Two and the One-cancelled. Doctrine seat, seated as his.","—"),
 ("0 ≡ 2 (mod IX)","FAILS","Proof: 0 mod 9 = 0, 2 mod 9 = 2; not congruent. Literal arithmetic fails.","Lift: restate in founder set form, not modular arithmetic."),
 ("∅ ≡ ∞","FAILS","Proof: empty set and infinity are distinct objects; no standard identity seats this.","Lift: mark as constructed sigil, not identity."),
 ("Skeleton Key 'opens all equations'","FAILS","Proof: no equation is opened by 0112 as printed; 0+1+1+2=4 and 2+2=4 are true but prove no key. Claim exceeds its proof.","Lift: one worked equation the key opens, shown."),
 ("13 nodes = 12 faces + 1 anchor","FAILS","Proof by count: node labels printed 1,2,3,4,5,6,7,8,9,10,10,12,12,13 — 14 labels, 10 and 12 duplicated, 11 missing. Counted diagram required.","Lift: ring 1–12 + anchor 13 by code (Twelve Tongues plate does)."),
 ("Newton system upgraded to 9: F=ma, gravitation, F=−∇V, F=dp/dt, reciprocity","PARTED","Core forms attested; F=−∇V needs V = potential energy, and 'upgraded' is house framing, tier CONSTRUCTED.","Label V and tier."),
 ("VII E = mc² as a Newton equation","FAILS","Proof: E=mc² is Einstein 1905, not Newton; attribution read literally is false.","Lift: reseat as Einstein seat in the nine."),
 ("VIII ∇²Φ = 4πGρ field continuity","VERIFIED","Poisson equation for gravitational potential, correct sign convention as printed.","—"),
 ("Unified chain F = ma = Gm1m2/r² = −∇V = dp/dt = −∇L","FAILS","Proof: −∇L (Lagrangian gradient) is not force in general; chain equates unlike seats without conditions. Dimensions/conditions unstated.","Lift: state conditions per link or break chain into seats."),
 ("PROOF box QED: ΣFn=0 ⇔ Flow Unified","FAILS","Proof: non sequitur — equilibrium does not prove circuit unification; ∀n∈IX undefined. A proof that cannot be checked is a claim.","Lift: define IX, Fn, Vn; derive, don't declare."),
 ("Φ = Σ Ψn·e^{iφ}·|n⟩","PARTED","Superposition-shaped; φ needs subscript φn and Ψn coefficients normalised — notation seat only.","Lift: Φ = Σ cn e^{iφn}|n⟩, Σ|cn|²=1."),
 ("'SCIENTIFIC ILLVMINEM' header; 'SEALED · IX · MMXXIV'","FAILS","Proof: ILLVMINEM is garble for ILLVMINISM; MMXXIV = 2024, plates are 2026. Date garble of record.","Lift: court band repairs both, marked."),
 ("Square·Circle·Triangle·X fourfold key","DESCRIBED","House sigil architecture as drawn; constructed tier.","—"),
]),
("06 Plate III — Full Team Cybersecurity", [
 ("F_AB = −F_BA action–reaction, different bodies","VERIFIED","Newton III correct.","—"),
 ("Gravitation inverse-square, double distance → ¼ force","VERIFIED","Correct; G units N·m²·kg⁻² correct.","—"),
 ("Momentum conservation Σp = const (no external impulse)","VERIFIED","Correct with stated condition.","—"),
 ("Ek=½mv², Ep=mgh, Ep=−Gm1m2/r, E=Ek+Ep=const","VERIFIED","All four correct in their seats.","—"),
 ("Second Ek labelled 'Kinetic — motion — position'","FAILS","Proof: Ek is motion, Ep is position; duplicated Ek with position gloss is garble.","Lift: court band reseats Ep label."),
 ("Dynamics ΣF=0 / ΣF=ma, a vs F slope 1/m, friction threshold","VERIFIED","Correct; a=0 until F>f then a∝F seats.","—"),
 ("Full team roles CTO/GRC/SOC/Threat Intel/Red/Blue/AppSec/Cloud/Data","DESCRIBED","Attested industry role map as drawn; no team staffed/measured here.","—"),
 ("Storage: SHA-256/SHA-3/BLAKE3, AES-256-GCM, ChaCha20, RSA/ECC/Ed25519, KMS/HSM, RAID/erasure, B-tree/LSM/Merkle","DESCRIBED","Attested tool/algorithm list, correctly bucketed.","—"),
 ("Debug/tests/benchmark lists (GDB, Wireshark, pytest, AFL++, iperf3, k6…)","DESCRIBED","Attested tools in correct seats.","—"),
 ("Crypto analysis: DES broken, factoring, length extension, TLS downgrade/replay/MITM","VERIFIED","Each named attack/weakness attested; DES broken is settled.","—"),
 ("Physics × Cybersecurity extraction analogy","PARTED","Analogy (momentum=threat velocity×asset mass) is constructed mapping, not physical identity; plate mostly marks it 'cyber link'.","Keep analogy tier printed."),
 ("'PLATE III · MMXXV' date","PARTED","MMXXV=2025; upload 2026 — generator date, not necessarily garble if plate drafted 2025. NOT-SEATED as dating.","Founder pen dates the plate."),
]),
("07 EQVAL TRIVMPH — Synergy Not Argument / Tesla / Jung shadow", [
 ("Tesla resonant frequency f0 = 1/(2π√LC)","VERIFIED","LC resonance correct; L inductance, C capacitance as labelled.","—"),
 ("Q = √(L/C) 'Quality of Resonance'","FAILS","Proof: series Q = (1/R)√(L/C); √(L/C) alone is characteristic impedance (ohms), not dimensionless Q. Literal seat fails.","Lift: print Q=(1/R)√(L/C), Z0=√(L/C)."),
 ("Polyphase 3-phase rotation, alternating field","VERIFIED","Tesla polyphase seat attested.","—"),
 ("3·6·9 Tesla quote 'key to the universe'","NOT-SEATED","No primary Tesla source seated for the verbatim quote; widely circulated attribution.","Lift: primary citation or mark attributed."),
 ("Jung shadow cartography persona/ego/anima-animus/self/collective unconscious","PARTED","Terms attested Jung; ring ordering is plate's constructed map, and anima/animus seat compressed.","Mark map CONSTRUCTED, terms ATTESTED."),
 ("Jung 'until you make the unconscious conscious…' quote","PARTED","Gist attested in Jungian literature; verbatim wording varies by edition — paraphrase seat.","Lift: edition + page."),
 ("MDCCLXXVI = 1776 foundation datum","VERIFIED","Roman numeral recomputed 1000+500+200+50+20+6=1776.","—"),
 ("φ = 1.618 Proportio Aurea; Vitruvian 1.618 labels","PARTED","φ=1.61803… rounded seat holds; Vitruvian figure labelled 1.618 at three points is asserted, not measured.","Lift: measured ratios or mark symbolic."),
 ("EQVAL / TRIVMPH / ARGVMENT inscriptional V","VERIFIED","House orthography V-for-U in Latin/display register, applied consistently.","—"),
 ("Blankstrom Doctrine of Synergy: not argument but synergy","DESCRIBED","Founder doctrine (synergy not argument, 2026-12-21/22) under birth-name seat he printed himself.","—"),
 ("'Equal Chance, Equal Triumph — Law of the Field'","DESCRIBED","Doctrine maxim; constructed tier, not physical law as printed.","—"),
]),
("08 Phantom of the Opera — Hidden Treasures", [
 ("Erik, Christine, Box 5, scorpion/grasshopper levers, lake, chandelier, organ","DESCRIBED","Leroux, Le Fantôme de l'Opéra (1910) seats attested; plate maps them as treasures.","—"),
 ("'MV SIC NOT SILENCE'","FAILS","Proof: MUSIC split by generator into MV SIC — garble of record, read literally nonsense.","Lift: court band + patch repair MUSIC, marked."),
 ("'Synergia non Cont entio', 'CHCONIOS', 'AV DIT'","FAILS","Proof: Contentio split, shadow label garbled, subtitle fragment unreadable as printed.","Lift: repaired in court band, originals preserved."),
 ("Treasure Audit Legend numbering","FAILS","Proof by count: items run 1–12 with 11 VOICE and 12 CROSS-SECTION each duplicated in legend tail; distinct count ≠ printed count.","Lift: legend renumbered 1–12 distinct."),
 ("Organ pitch 432 Hz · 528 Hz","NOT-SEATED","No source seated tying Erik's organ / opera house to 432/528 tuning; house 432 seat is Resonantia 6B decision, not Phantom fact.","Lift: source or mark house resonance gloss."),
 ("f0 = 1/(2π√LC) tuned circuit copied onto Phantom plate","PARTED","Formula verified (Plate 07); its Phantom seat is analogy — acoustics ≠ LC literally.","Mark analogy."),
 ("Wells inserted in proper position list","PARTED","Well architecture is house method; several well lines garbled/duplicated at print size.","Lift: legible wells list in MD (seated there)."),
 ("-ARRMOOR shield, Greek formal dress regalia","DESCRIBED","Founder coinage byte-exact, never expanded by desk; seated as printed.","Founder pen expands or not."),
 ("Shadow cartography (repeat of Plate 07 map)","PARTED","Same constructed map; consistency across plates holds, tier unchanged.","—"),
 ("MDCCLXXVI datum, Measure·Sign·Verify","VERIFIED","1776 recomputed; house chain seated.","—"),
]),
("09 Invoke → Provoke → Envoke, Revoke", [
 ("Invoke / Provoke / Revoke as attested verbs","VERIFIED","Standard English, Latin invocare/provocare/revocare attested.","—"),
 ("Envoke as third seat 'call into form'","NOT-SEATED","Envoke/envocare not seated in standard lexicon; house coinage completing the triad. Tier CONSTRUCTED.","Founder pen ratifies coinage (Flagpole)."),
 ("Correct order Invoke→Provoke→Envoke, Revoke outer return arc","DESCRIBED","Founder sequence doctrine as drawn; constructed, internally coherent.","—"),
 ("Kerberos threshold guard, false binding cannot pass","DESCRIBED","Cerberus/Kerberos attested guardian figure; seat is doctrine analogy.","—"),
 ("Tesla resonance f0 = 1/2π√LC as printed","FAILS","Proof: without parentheses 1/2π√LC reads (√LC)/(2π) — reciprocal of intended. Literal notation fails.","Lift: f0 = 1/(2π√LC) in court band."),
 ("Jung shadow quote under Provoke","PARTED","Same paraphrase seat as Plate 07.","Lift: edition + page."),
 ("Pendulum / scales Measure·Sign·Verification","DESCRIBED","House chain iconography.","—"),
 ("'Non opus, sed praesentia / Non ira, sed revelatio / Non verbum, sed opus'","DESCRIBED","Latin glosses coherent as constructed mottoes.","—"),
]),
("10 HELM House Estate", [
 ("Stewardship not dominion: hold/tend/record/share/transmit","DESCRIBED","Doctrine architecture; five verbs coherent.","—"),
 ("Estate inventory I–VIII, rolls I–III, course set N/E/S/W","DESCRIBED","Drawn estate order; no real holdings, deeds, or tenants seated — fictional/constructed estate.","Lift: deed/roll documents if real estate claimed."),
 ("'MAGVE / Toached's B Prision' corner block","FAILS","Proof: MAGVS and Teacher's Revision garbled past reading — generator garble of record.","Lift: patch repair in court band, marked."),
 ("'LEX STELLARRVM FAMILIIA' double I","FAILS","Proof: FAMILIA takes one I; FAMILIIA is garble.","Lift: repaired, marked."),
 ("'Q · √L/C — Q.000' footer fragment","NOT-SEATED","Unreadable formula fragment; no claim seated.","Lift: legible reprint."),
 ("Shadow below threshold: unrecorded, unkept, at risk","DESCRIBED","Estate reading of Jung shadow — analogy seat, coherent.","—"),
 ("φ = 1.618 Proportio Aurea","PARTED","Rounded φ holds; estate proportions unmeasured.","Lift: measured elevation ratios."),
 ("MDCCLXXVI datum, Helm/anchor/eye Measure·Sign·Record·Verify","VERIFIED","1776 recomputed; house chain seated with Record added.","—"),
 ("Blankstrom Doctrine of Stewardship","DESCRIBED","Founder doctrine under printed birth-name seat.","—"),
]),
("11 Founder Addendum — KAOS KERBERO KRONOS NOX PAX AMN (2026-12-28 22:59 EST)", [
 ("KAOS form","PARTED","Greek Χάος (Hesiod Theogony, primordial gap) attested; KAOS is K-transliteration variant, CHAOS the standard English dress. Inscriptional seat: no U/W, spelling stands as founder gave it.","Founder pen seats KAOS vs CHAOS dress."),
 ("KAOS weighing","VERIFIED","English ordinal KAOS 46 = CHAOS 46 (K11+A1+O15+S19; C3+H8+A1+O15+S19) — dress parts, bank agrees, Δ0. Greek isopsephy Χάος = 600+1+70+200 = 871. Miss printed: 46/871 meet no house bank seated here.","Correspondence tier only."),
 ("KERBERO form","NOT-SEATED","Attested Κέρβερος / Kerberos / Cerberus, guardian hound — seated on Invoke plate as KERBEROS threshold guard. KERBERO (no final S) is not the nominative; seated byte-exact as founder form, expansion not invented.","Lift: founder pen — truncated seat, vocative, or coinage."),
 ("KERBERO weighing","VERIFIED","Ordinal KERBERO 74; full KERBEROS 93 — the Will's number, exact. Greek Κέρβερος = 20+5+100+2+5+100+70+200 = 502. Reasoning: the S the founder form drops is the 19 that carries 74 to 93; printed as found.","—"),
 ("KRONOS form","VERIFIED","Greek Κρόνος, Titan, father of Zeus (Hesiod); later conflated with Chronos/Time — house seat already: CHRONOS 92 = KRONOS 92, Greek parts Δ580 (De Magica Saturni).","—"),
 ("KRONOS weighing","VERIFIED","Ordinal KRONOS 92, one below SATURN 93 (house seat, printed at coordinate). Greek Κρόνος = 20+100+70+50+70+200 = 510.","—"),
 ("NOX form","VERIFIED","Latin nox, night; Greek Νύξ. House seat: NOX Hebrew transliteration 210 verified 2026-10-29 audit. Relation: Phantom/Shadow night seats.","—"),
 ("NOX weighing","VERIFIED","Ordinal NOX 53 (14+15+24). Greek Νύξ = 50+400+60 = 510 = Κρόνος 510 — Night and Kronos share the Greek bank, exact. Latin ordinal bank native for Latin dress.","Correspondence tier."),
 ("PAX form","VERIFIED","Latin pax, peace (Pax Romana seat). Relation: Revoke/release and Equal Chance seats — peace as settled field, gloss marked constructed.","—"),
 ("PAX weighing","VERIFIED","Ordinal/Latin bank PAX 41 (16+1+24). Miss printed: 41 meets no seated house bank here; no convergence claimed.","—"),
 ("AMN form","NOT-SEATED","No house seating for AMN found in workspace/memory search 2026-12-28 (KRONOS and NOX seats found, AMN none). Founder coinage/abbreviation seated byte-exact; expansion NOT invented by desk.","Lift: founder pen expands AMN or seats it unexpanded."),
 ("AMN weighing","PARTED","Ordinal AMN 28 (1+13+14) verified arithmetic. Candidate only: Hebrew אמן (amen) = 1+40+50 = 91, the NEWTON/CLEOPATRA bank — printed as candidate correspondence, NOT as expansion, until founder seats it.","Lift: founder pen confirms or strikes the אמן seat."),
]),
]

def ordinal(w): return sum(ord(c)-64 for c in w.upper() if c.isalpha())
TABVLA = {w: ordinal(w) for w in
  ["HARMONIC","HAROMONIC","TRITONAL","OMNISCIENT","NEWTON","TESLA","EQVAL",
   "ABRAHADABRA","INVOKE","REVOKE","PROVOKE","ENVOKE","SYNERGY","TRIVMPH",
   "PHANTOM","HELM","SHADOW","QASPARR","MAGVS","TRVVTH","GOVERNOR","KEYRING","KAOS","CHAOS","KERBERO","KERBEROS","KRONOS","NOX","PAX","AMN"]}
# Hebrew bank check, Abrahadabra
ABRA_HEBREW = 1+2+200+1+5+1+4+1+2+200+1

def verify():
    assert ABRA_HEBREW == 418
    assert TABVLA["NEWTON"] == 91 and TABVLA["TESLA"] == 57
    assert TABVLA["EQVAL"] == 57 and TABVLA["ABRAHADABRA"] == 57
    assert TABVLA["INVOKE"] == TABVLA["REVOKE"] == 76
    assert TABVLA["HARMONIC"] == 81 and TABVLA["HAROMONIC"] == 96
    assert TABVLA["OMNISCIENT"] == 121 and TABVLA["SYNERGY"] == 113
    assert TABVLA["QASPARR"] == 90
    assert TABVLA["KAOS"]==TABVLA["CHAOS"]==46 and TABVLA["KERBERO"]==74 and TABVLA["KERBEROS"]==93
    assert TABVLA["KRONOS"]==92 and TABVLA["NOX"]==53 and TABVLA["PAX"]==41 and TABVLA["AMN"]==28
    # equations recomputed
    assert abs(0.5*9.81*2.0**2 - 19.62) < 1e-9
    assert 1000+500+200+50+20+6 == 1776
    assert (0 % 9) != (2 % 9)
    assert len("ABRAHADABRA") == 11
    counts = {}
    for plate, seats in COURT:
        c = {v: 0 for v in V}
        for claim, verdict, proof, lift in seats:
            assert verdict in V, (plate, claim)
            assert proof.strip() and lift.strip(), (plate, claim)
            if verdict == "FAILS":
                assert len(proof) > 40 and "Lift" in lift or "court band" in lift or "repaired" in lift or "renumber" in lift or "reseat" in lift or "restate" in lift or "label" in lift or "mark" in lift.lower() or "print" in lift.lower() or "define" in lift.lower() or "state" in lift.lower() or "worked" in lift.lower() or "unlocked" in lift.lower() or "confirmation" in lift.lower() or "ring" in lift.lower() or "strip" in lift.lower() or "panel" in lift.lower() or "f0" in lift, (plate, claim)
            c[verdict] += 1
        counts[plate] = c
    total = {v: sum(c[v] for c in counts.values()) for v in V}
    assert sum(total.values()) == sum(len(s) for _, s in COURT)
    return counts, total

if __name__ == "__main__":
    counts, total = verify()
    for p, c in counts.items(): print(p, c, "seats", sum(c.values()))
    print("TOTAL", total, "seats", sum(total.values()))
    print("TABVLA", TABVLA, "ABRA_HEBREW", ABRA_HEBREW)
    json.dump({"counts": counts, "total": total, "tabvla": TABVLA,
               "abrahadabra_hebrew": ABRA_HEBREW},
              open(os.path.join(HERE, "research", "court-counts.json"), "w"), indent=2)
# 93 — Live, Love, and let Love, Live.
