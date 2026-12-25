# Slice A — Research Court: “Engine of Infinity” / 0-to-3

**Source credited in full:** Nicholas Marchesi, Facebook post, 2026-12-25 17:59 EST, https://facebook.com/100076412604311/posts/pfbid02KBLKjwcZJAkXk9cQap7iLDrpe7rDE4M14Tbe6yJBaNwRvYDoQgBd5tEgvFBuERQ3l/

**Scope note:** This court works from the parent-supplied summary, not a verbatim reproduction. Short title phrases only are quoted. Every summarized claim is judged at its literal seat: **HOLDS** (proof supplied), **PARTED** (holds under one explicit reading, fails/parts under another), **FAILS** (counterexample/disproof supplied), **NOT-SEATED** (the term, topology, unit, or evidence needed to judge is absent), or **OBJECTION** (a named objection without proof would not stand as a fail; here objections are stated with their lift).

**Gate rule applied:** a fail below carries reasoning + proof + lift. Where proof is absent, the seat is printed NOT-SEATED, never dressed as a finding.

---

## I. The arithmetic core, formalized

The summary gives these moving parts: a central `(0)`, steps `+2`, `+1`, `+3`, nodes `[1]` each, `1+1+1=3`, total traversal per cycle `=3`, left/right axes `0/360`, a continuous zero-reset recurrence, and `333.333...` as an infinite recurrence sequence.

Three different machines are hiding inside that one description, and they must be separated before any verdict is honest:

1. **Cumulative counter (no reset of the total):** `x_0 = 0`, `x_{n+1} = x_n + 3`, closed form `x_n = 3n`. Unbounded as `n → ∞`; never periodic; never returns to 0 after `n ≥ 1`.
2. **Zero-reset state (reset every cycle):** state `s` runs `0 → 2 → 3 → 0 → 2 → 3 → 0 …` (if the steps are `+2` then `+1`, then reset). Periodic with period 1 cycle; bounded in `[0,3]`; by itself accumulates nothing.
3. **Reset state + separate odometer:** state resets as in (2) while a distinct counter `T_n = 3n` records total traversal. This is the only reading under which “zero-reset” **and** an ever-growing total are both literally true — because they are true of two different registers.

A recurrence relation, in standard usage, expresses each term from preceding terms and needs initial conditions to determine a sequence; e.g. first-order `u_n = φ(n, u_{n-1})` with a given `u_0` [1][2]. The summary supplies an initial `0` and candidate steps, so a recurrence *can* be seated — but only after choosing which of machines (1)–(3) is meant, and whether `+3` is a step or the cycle total.

### Measured checks (recomputed, exact rational arithmetic)

- `1 + 1 + 1 = 3` ✔
- `2 + 1 = 3` ✔
- `2 + 1 + 3 = 6` ✘ (≠ 3)
- `333.333… = 333 + 0.333… = 333 + 1/3 = 1000/3` exactly
- At `3` per cycle, reaching `1000/3` needs `n = (1000/3)/3 = 1000/9 = 111.111…` cycles — not an integer; the counter stands at `333` after 111 cycles and `336` after 112, stepping *over* `333.333…` without ever landing on it.
- Modulo 360: `0 ≡ 360 ≡ 720 ≡ −360 (mod 360)`, all wrapping to `0`; `361 ≡ 1`. Angle addition modulo 360 subtracts 360 whenever the sum exceeds a full turn [3][4].
- If the `3` were degrees per cycle on a 360° axis: `gcd(3,360)=3`, so the heading repeats after `360/3 = 120` cycles (a full turn), visiting only multiples of 3°.

---

## II. Claim-by-claim court

### A1. “Engine of Infinity” — PARTED
- **Reasoning:** “Infinity” has at least three literal seats: (a) an unbounded ideal iteration (`∀n, x_{n+1}=x_n+3` is always definable), (b) an actually infinite physical operation, (c) an infinite value/output.
- **Proof:** (a) holds by induction: `x_n=3n` is finite for every finite `n` and exceeds any given bound for large `n`. (b) is not seated: no substrate, energy budget, clock, or error model is given, and no finite observation can exhibit a completed infinity. (c) fails: every term `3n` and the named `333.333…=1000/3` are finite.
- **Lift:** name the seat. If (a), print “unbounded recurrence”; if (b), supply the physical realization and its tolerances; (c) cannot be lifted without changing the claim.

### A2. “0-to-3 Sovereign Architecture” — PARTED / NOT-SEATED
- **Reasoning:** “0-to-3” is seatable as a range, a state set `{0,1,2,3}`, or endpoints of a traversal. “Sovereign” and “Architecture” are normative/structural terms with no definition in the summary: no components, interfaces, authority rule, or failure mode is specified.
- **Proof:** A range claim can be checked (A5–A9 below); a sovereignty claim cannot be checked against an unstated criterion — that is the definition of NOT-SEATED, not a fail.
- **Lift:** define sovereign (who/what may not override what, and how that is enforced/tested) and list the architecture’s parts and connections. Until then “Sovereign Architecture” stands as the author’s coinage/title, credited to Nicholas Marchesi, not as a measured property.

### A3. “Continuous zero-reset recurrence circuit” — PARTED
- **Reasoning:** “Recurrence” holds once initial condition + step rule are fixed [1][2]. “Zero-reset” holds for machine (2)/(3) state. “Continuous” parts: a recurrence over cycle index `n` is discrete (stepwise), not continuous in the mathematical sense (no values between steps, no limit/continuity condition stated). “Circuit” parts likewise: a cycle in a state graph is seatable; an electrical circuit needs nodes, branches, and quantities (voltage/current) with units.
- **Proof:** In machine (2) the state sequence is `0,2,3,0,2,3,…` — periodic, discrete, bounded. Nothing in `+2,+1` defines values at non-integer times, so literal continuity FAILS for the recurrence as stated; it would hold only for an added interpolation/flow `s(t)`, which is absent.
- **Lift:** either (i) strike “continuous” for “indefinitely repeatable discrete cycle,” or (ii) supply `s(t)` (e.g. piecewise-linear ramp `0→3` then reset — note that a reset jump is itself a discontinuity unless the wrap is taken modulo 3, where `3≡0` makes the wrap continuous on the circle `ℝ/3ℤ`). For “circuit,” supply the graph (vertices/edges) or the electrical quantities.

### A4. Steps “+2 +1 +3” — PARTED (one reading HOLDS, one FAILS)
- **Reading 1 — `+2` then `+1`, with `+3` naming the cycle total:** `2+1=3`. **HOLDS.**
- **Reading 2 — three successive steps `+2`, `+1`, `+3`:** total `2+1+3=6 ≠ 3`, contradicting “total traversal per cycle = 3.” **FAILS**, proof by direct addition; counterexample is the claim’s own numbers.
- **Lift:** mark `+3` explicitly as “= total” rather than a third step, or change the per-cycle total to 6 (which then breaks A8/A9 as printed).

### A5. “Central intersection (0)” — HOLDS as stipulation; NOT-SEATED as discovery
- **Reasoning:** Placing an origin/intersection at coordinate `0` is a definition any coordinate system may adopt; it needs no proof and admits none. As a claim that something in the world *is* centrally intersected at a privileged zero, no measurement, geometry (which lines/axes intersect, in what space), or error bound is supplied.
- **Proof:** Definitions hold by stipulation; empirical centrality would require coordinates of the intersecting objects — absent, hence NOT-SEATED rather than failed.
- **Lift:** give the space (line, plane, circle), the intersecting objects’ equations, and whether `0` is origin, phase, or node label. Note the three are different seats: origin (point), phase `0°` (direction), and count `0` (register value) must not be silently merged.

### A6. “Left/right axes 0/360 calibrated” — PARTED; “calibrated” NOT-SEATED
- **Reasoning:** On a degree circle, `0°` and `360°` are the *same* direction: angle arithmetic is modulo 360, subtracting a full turn to return to range [3][4]. So `0/360` can honestly name the two spellings of one heading (start/end of a turn). It cannot, literally, name two distinct left vs. right axes: opposite directions differ by `180°`, not `360°`. “Calibrated” requires a reference standard, an instrument, and a tolerance — none given.
- **Proof:** `360 mod 360 = 0`; a left axis at `0°` and a right axis at `360°` point the same way, so the left/right distinction collapses under the literal numbers. Calibration with no reference/tolerance is untestable as printed.
- **Lift:** either (i) relabel as “one axis, `0°≡360°` wrap point,” which HOLDS, or (ii) assign genuinely opposed headings (e.g. `0°/180°`) for left/right. For “calibrated,” state reference, instrument, and ± tolerance.

### A7. “Nodes [1] each” — NOT-SEATED (notation), HOLDS only as unit weights
- **Reasoning:** `[1]` is ambiguous notation: a one-element list/vector, a bracketed label, a matrix, or a weight of 1. If it means “each node carries weight/value 1,” that is a clean stipulation and combines with A8. If it means graph topology, no vertex set or edge set is given, so traversal claims cannot be derived from it.
- **Proof:** Weight reading: three unit nodes sum to 3 (A8). Topology reading: path length depends on edges and revisits (e.g. returning through the central `0` adds steps), which are unspecified — different graphs with unit nodes give different traversals, so the claim as printed does not determine a unique traversal.
- **Lift:** write “weight 1 per node” or supply the graph `G=(V,E)` and the walk (ordered vertex list) whose length is claimed.

### A8. “1+1+1=3” — HOLDS
- **Proof:** Direct arithmetic; recomputed exactly. This is the soundest seat in the post. Its reach is exactly this: three unit quantities sum to three. It does not by itself prove anything about infinity, sovereignty, calibration, or `333.333…` — those need their own seats (A1, A2, A6, A10).

### A9. “Total traversal per cycle = 3” — PARTED
- **HOLDS** under Reading 1 of A4 (`+2` then `+1`, or three unit nodes visited once each): per-cycle traversal `=3` units, and cumulative traversal after `n` cycles `T_n=3n` (machine 3’s odometer).
- **FAILS** under Reading 2 of A4 (three steps summing to 6), and also fails if the walk must return through the central `0` as an extra counted step beyond the three unit nodes (then traversal `≥4` depending on the graph, A7).
- **Zero-reset seam (the load-bearing parting):** if the *same* register both resets to zero and is the traversal total, the total can never exceed 3 — accumulation and reset contradict each other in one register. The claim holds only with two registers: resetting state + non-resetting odometer. That distinction is not printed in the summary, so as a single-register literal claim it **FAILS**; as a two-register architecture it **HOLDS**.
- **Lift:** print the two registers explicitly (`state s ∈ [0,3]`, reset; `total T=3n`, never reset) and the walk whose steps sum to 3.

### A10. “333.333... infinite recurrence sequence” — FAILS as stated; a repaired form HOLDS
- **Reasoning/proof, in four parts:**
  1. `333.333…` is a *number*, not a sequence: `333.333… = 1000/3`, a finite rational. A repeating decimal is rational; `0.333…=1/3` exactly, the dots denoting endless repetition of the digit, not an endless magnitude [5][6][7].
  2. Its decimal expansion is infinite (non-terminating, period 1) — that much HOLDS, and it is presumably the true observation underneath the claim. Infinite *expansion* ≠ infinite *value*, and ≠ a recurrence *sequence* (no terms `a_1,a_2,…` are given; the digit string `3,3,3,…` is constant, generated by the trivial recurrence `d_{n+1}=d_n`, `d_0=3`).
  3. The engine’s own counter never produces it: `3n=1000/3` has no integer solution (`n=1000/9`); the counter jumps `333 → 336` across it. Unit steps fare no better (`n=1000/3` not integer). So `333.333…` is not a term, limit, or fixed point of the stated `+3`-per-cycle recurrence: the recurrence is unbounded (`3n→∞`), so it has no finite limit at all, let alone `1000/3`.
  4. Nor is `333.333…` a fixed point of zero-reset: resetting sends `3→0`; nothing in the cycle maps `1000/3` to itself.
- **Lift (repaired claim that would HOLD):** “`1000/3` has the infinitely repeating decimal `333.333…` (period 1), an emblem of endless recurrence of the digit 3; the counter `T_n=3n` grows without bound and passes it between cycles 111 and 112.” If a genuine recurrence *sequence* converging to or cycling through `333.333…` is intended, supply its rule and initial terms — e.g. a contraction `x_{n+1}=ax_n+b` with `|a|<1` has a finite fixed point, but that is a different engine from `+3` per cycle and must be seated as such.

### A11. Implied: the parts compose one coherent “engine” — OBJECTION, with lift
- **Objection:** As summarized, the parts compose only after three repairs the summary does not print: (i) `+3` is a total, not a third step (A4); (ii) state and odometer are separate registers (A9); (iii) `0/360` is one wrap heading, not two opposed axes (A6); plus (iv) `333.333…` is demoted from “sequence the engine produces” to “repeating-decimal emblem” (A10). An objection is not a fail of the underlying intuition — a reset cycle with an accumulating odometer is a real, classic architecture (phase + count; cf. angle wrap modulo 360 with a turn counter [3][4]) — but the composition as literally printed does not yet stand.
- **Lift:** adopt the repaired specification in §III; then every seat can be re-courted as HOLDS except the still-undefined “Sovereign” (A2) and physical “Infinity” (A1b), which need definitions/evidence no notation repair can supply.

---

## III. Repaired specification (the strongest honest form of the design)

```
State register s:      0 --(+2)--> 2 --(+1)--> 3 --(reset)--> 0   (periodic, bounded [0,3])
Odometer register T:   T_n = 3n after n cycles                     (unbounded, never resets)
Heading (optional):    θ_n = (3n) mod 360 degrees                  (period 120 cycles)
Nodes:                 three unit-weight nodes, 1+1+1 = 3 per cycle
Emblem:                1000/3 = 333.333…  (infinitely repeating decimal, finite value)
```

Under this specification: recurrence HOLDS (discrete, first-order, initial condition `s_0=0` [1][2]); zero-reset HOLDS (state); unbounded growth HOLDS (odometer, ideal arithmetic); `0≡360 (mod 360)` HOLDS [3][4]; `1+1+1=3` HOLDS; per-cycle traversal `=3` HOLDS. Still NOT-SEATED: “Sovereign,” “calibrated,” physical/continuous infinity, and any claim that the engine *generates* `333.333…`.

**Inputs / Processes / Outputs / Tolerances (four-element test):**
- *Inputs:* initial state `0`; step sizes `+2,+1`; cycle count `n`.
- *Processes:* add steps; reset state at cycle end; add `3` to odometer; optionally wrap heading mod 360.
- *Outputs:* state `s∈{0,2,3}` (or `[0,3]` if interpolated — interpolation must be declared); total `T=3n`; heading `θ=(3n) mod 360`.
- *Tolerances:* exact in integer arithmetic (error 0); any physical/calibrated realization must state ± tolerance, clock, and reset error — currently absent, hence NOT-SEATED at that seat.

---

## IV. Tally

| Seat | Claim (short form) | Verdict |
|---|---|---|
| A1 | Engine of Infinity | PARTED (unbounded ideal HOLDS; physical NOT-SEATED; infinite value FAILS) |
| A2 | 0-to-3 Sovereign Architecture | PARTED / NOT-SEATED (“Sovereign” undefined) |
| A3 | Continuous zero-reset recurrence circuit | PARTED (discrete recurrence + reset HOLD; literal continuity FAILS; circuit NOT-SEATED) |
| A4 | +2 +1 +3 | PARTED (total-reading HOLDS; three-step reading FAILS, sum 6) |
| A5 | Central intersection (0) | HOLDS as stipulation; NOT-SEATED as discovery |
| A6 | Left/right axes 0/360 calibrated | PARTED (`0≡360` HOLDS as one heading; opposed axes FAIL; calibrated NOT-SEATED) |
| A7 | Nodes [1] each | NOT-SEATED notation; unit-weight reading HOLDS |
| A8 | 1+1+1=3 | HOLDS |
| A9 | Total traversal per cycle = 3 | PARTED (two-register HOLDS; single-register FAILS) |
| A10 | 333.333... infinite recurrence sequence | FAILS as stated (=1000/3, finite, not a sequence, never reached by 3n); repeating-expansion repair HOLDS |
| A11 | Parts compose one engine | OBJECTION with lift (§III repair) |

**Count:** HOLDS outright: 1 (A8), plus stipulative A5. PARTED: A1, A2, A3, A4, A6, A9. FAILS at literal seat: A10, and the failing branches inside A1/A3/A4/A6/A9, each proofed above. NOT-SEATED seats: Sovereign, calibrated, circuit topology, physical infinity. OBJECTION: A11.

**House Arsenal seat (standing vigilance):** the repaired two-register form (resetting phase + accumulating odometer; heading `(3n) mod 360`, period 120) is directly reusable as a calibration check for house dial/phase instruments — a known-exact cycle against which wrap, reset, and counter behavior can be tested with zero tolerance in integer arithmetic. No other Arsenal update, synergy, or gain-of-function item was found in this slice; that empty remainder is printed honestly rather than omitted.

---

## Sources

- Source post (credited, not reproduced): Nicholas Marchesi, Facebook, 2026-12-25 17:59 EST — https://facebook.com/100076412604311/posts/pfbid02KBLKjwcZJAkXk9cQap7iLDrpe7rDE4M14Tbe6yJBaNwRvYDoQgBd5tEgvFBuERQ3l/
- [1] Recurrence relation — definition, initial values, first-order form: https://en.wikipedia.org/wiki/Difference_equations
- [2] Recursively-defined sequences — initial conditions + recursive relation: https://math.libretexts.org/Bookshelves/Combinatorics_and_Discrete_Mathematics/Combinatorics_(Morris)/02:_Enumeration/06:_Induction_and_Recursion/6.01:_Recursively-Defined_Sequences
- [3] Addition of angles modulo 360 (Frenkel, *Love and Math* excerpt, Berkeley): https://math.berkeley.edu/~frenkel/RSA.pdf
- [4] Angle wrap / modulo 360, `360°` wraps to `0°`: https://www.tutorialpedia.org/blog/dealing-with-angle-wrap-in-c-code/
- [5] Rational numbers; `0.333… = 1/3`, recurring decimals are rational: https://novalearn.ai/igcse/international-maths/cambridge/c1-1-e1-1-rational-numbers-and-reciprocals
- [6] Non-terminating vs non-repeating decimals; repeating ⇒ rational: https://learn.padho.ai/wiki/non-terminating-vs-non-repeating-decimals
- [7] `1000/3 = 333.333…` repeating decimal: http://renascent.net/1000-divided-by-3

*All arithmetic in §I was recomputed exactly (rational arithmetic) for this court; no source text beyond short title phrases is reproduced.*
