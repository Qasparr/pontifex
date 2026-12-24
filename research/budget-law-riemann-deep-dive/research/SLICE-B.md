# Slice B — Provenance / Claims Court
## Budget Law / Riemann Hypothesis Deep Dive

**Seat:** Slice B only — provenance, priority, theft, renaming, and solution-status claims.
**Source under court:** Facebook post dated 2026-12-23, Lattice of Active Luminosity / Kingsley Nkrumah, as summarized in the commission. The post is **not reproduced verbatim** here.
**Court date:** 2026-12-24.
**Disposition vocabulary:** VERIFIED / PARTED / DESCRIBED / NOT-SEATED / FAILS.
Every gate below carries reasoning, proof, and lift — what would seat or falsify it.

---

## 1. The public record found

### 1.1 A credible 2026 RH announcement exists — and it is Alpöge–Claude

Multiple independent reports converge on the same dated sequence:

- **20 November 2026** — Levent Alpöge, a mathematician at Anthropic, announced a proof of the Riemann Hypothesis developed working with Claude, released as a very large Lean library (about 17 million lines / 175,187 files), also covering GRH for Dirichlet L-functions.
- **21 November 2026** — Lean FRO and the Mathlib Initiative issued a joint statement certifying both the formal statement and the proof, with independent kernel/checker replays reported (MIT verification log of Andrew Sutherland; only Lean's three standard axioms).
- **25 November 2026** — a shorter rewrite, `lsernau/grh-lean` (Luke Sernau with Anthropic colleagues and Claude), appeared on GitHub under Apache 2.0, copyright Anthropic, PBC, expressly based on Alpöge's proof, in readable (~300k code lines) and compact (~76k code lines) editions. Its README states machine checks only, no mathematician has read it through, no accompanying paper.
- **4 / 23 December 2026** — Clay Mathematics Institute called the 20 November announcement a moment of enormous historic significance, stressed the arduous road to rigorous human understanding, and did **not** award the prize. Clay's rules require publication in a qualifying outlet, at least two years thereafter, and general acceptance. No complete human-readable journal account had appeared as of December 2026 reporting.

So the announcement the Facebook post reacts to is real, dated, and unusually well-instrumented for a proof claim — but "machine-checked formal proof announced" and "Clay-recognized solution" are two different seats, and only the first is occupied.

### 1.2 Kingsley Nkrumah / Budget Law public record found

- PhilPapers/PhilArchive hosts manuscripts by Kingsley Nkrumah asserting, in substance, that his Budget Law (core equation P² = Δ² + 8A, with gate / remainder / crossing / refusal-cost vocabulary) was taken and renamed inside the Alpöge–Claude work, and that the 25 November shorter rewrite functions as an editing cover. One abstract asserts the budget/discovery was already posted in June; another manuscript narrative gives a much shorter interval between his posting an equation and the other side publishing. Those two internal timelines are not reconciled in the public abstracts found.
- Facebook/Instagram traces of the Lattice of Active Luminosity framework predate December 2026 (e.g. September 2025 and October 2026 posts in search results), and December 2026 posts present the Budget Law equation and state, in paraphrase, that posting is happening because of current Claude AI publishing work. A 22 November 2026 post — two days **after** the Alpöge announcement — presents the framework and notes long development with Claude.
- No independent, dated, pre-20-November-2026 deposit of the specific Budget Law equation/text was located in this search: no arXiv record, no Copyright Office registration record, no timestamped repository, and no June 2026 post was surfaced by web search. Absence in search is not proof of absence — it is the state of this seat.

### 1.3 EAtH / CoreAtH

The identifiers exist in the Lean argument's exposition literature, spelled **`EAtH`** and **`CoreAtH`** (…AtH = at a host H), not "Eath":

- `EAtH(Λ,H,T,x,ε,C)` packages explicit-formula error conditions for a host — character splitting into kept/bounded classes and associated estimates.
- `CoreAtH(H,T,…)` packages a data/size record with size windows (e.g. RestSize bounds) for the host.
- Together, as hypotheses of a per-host theorem (`core_gm`), they imply a prime-sum bound of the shape Gm_Λ(x) ≤ x^(1/2+(eD+eL+7)ε).

They are hypothesis-bundles in an analytic-number-theory argument about Chebyshev windows, theta lifts, and CM hosts. Nothing in the located exposition defines them as an "admission" gate or a "ceiling" in the Budget Law sense; any such mapping is the claimant's interpretive overlay, to be proved by structural isomorphism, not by name resemblance.

---

## 2. Claims court

| # | Claim (paraphrased) | Verdict | Reasoning / proof | Lift — what seats or kills it |
|---|---|---|---|---|
| B1 | Alpöge and Claude published claiming Claude solved RH, weeks after the claimant uploaded his Law | **PARTED** | The Alpöge–Claude announcement is VERIFIED and dated 20 Nov 2026, human-guided with Claude, not Claude alone; Lean/Mathlib certification 21 Nov is VERIFIED as formal checking. The "weeks after my upload" half is NOT-SEATED: no dated pre-announcement upload of the specific Law was located (§1.2). | A dated, content-fixed pre-20-Nov deposit (see §3) seats the priority half; Alpöge-side work records (Oct 6–Nov 16 timeline reported) showing independent development would kill the inference from sequence alone. |
| B2 | RH is solved (full stop) | **PARTED** | Formal seat: VERIFIED to the standard of kernel-checked Lean against Mathlib's pre-existing `RiemannHypothesis` statement, independently replayed. Human/Clay seat: NOT-SEATED — no journal paper, no general acceptance, prize rules (qualifying outlet + 2 years + acceptance) unmet, Clay still in monitoring posture 23 Dec 2026. | A refereed human-readable account plus Clay process seats it fully; a found flaw in statement-matching or kernel trust would unseat the formal half. |
| B3 | The claimant's Law was stolen / Claude gave his data away | **NOT-SEATED** | Theft needs three links: (i) prior fixed work, (ii) access/derivation channel, (iii) substantial similarity of protected expression or demonstrable structural derivation. Public record found supplies none of the three in checkable form: priority deposit not located, no access logs, similarity asserted by renaming tables in claimant's own manuscripts, not by independent comparison. Using the same commercial model (Claude) as a development partner, which both sides describe, is not by itself an access chain to the other party's private sessions. | Seated by: dated prior deposit + Anthropic/session access evidence (discovery, logs, admissions) + expert structural comparison. Killed by: documented independent derivation timeline on the Alpöge side predating any possible access. |
| B4 | Renaming: Admission = Eath, Ceiling = CoreAtH, etc. | **PARTED, leaning FAILS as stated** | Identifiers `EAtH`/`CoreAtH` VERIFIED to exist; spelling "Eath" FAILS (it is E-At-H, host-indexed). Semantic equations Admission=EAtH and Ceiling=CoreAtH NOT-SEATED: located definitions are explicit-formula error conditions and a data/size-window record (§1.3), not an admission gate or a cap. Generic resemblance (bounds, thresholds, budgets) is common mathematical furniture. | A term-by-term isomorphism proof — same inputs, same inequalities, same role in the deduction, ideally with the claimant's pre-November definitions on one side — seats it. Showing the Lean definitions derive from standard analytic inputs (explicit formula, size windows) with no Budget Law counterpart kills it. |
| B5 | The 25 Nov shorter rewrite is an editing cover for the taking | **DESCRIBED** (as claimant hypothesis); **NOT-SEATED** as fact | The rewrite is VERIFIED to exist, openly credits Alpöge–Claude, is Apache-2.0/Anthropic-copyright, and declares machine-checks-only status. Condensing 17M lines to ~76–300k necessarily renames, restructures, and re-attributes to the rewrite — those surface facts are equally consistent with ordinary refactoring. Cover intent is an inference, not an observation. | Internal communications, diffs showing removal of claimant-specific material present in the original, or admission seats it. A clean derivation diff from the 20 Nov original kills the necessity of the cover hypothesis. |
| B6 | Timestamps — Facebook, GitHub, Copyright Office — will speak; court someday | **DESCRIBED** as intention; outcome **NOT-SEATED** | No filing, registration number, or docket was located. Timestamps can speak, but only to what each system actually certifies (§3), and none certifies novelty, ownership of an idea, or derivation. | Producing the actual records (authenticated exports, registration certificate + deposit copy, server-side repo events) seats the evidentiary half; a filed case seats the court half. |
| B7 | Claimant's Budget Law itself resolves / is the missing mechanism of RH | **NOT-SEATED** in this slice | No formal verification, peer review, or independent expert attestation of the Budget Law as an RH proof was located; its critical-line theorem as summarized proves symmetry equivalences for constructed points s± = 1/2 ± iγ±, which is not by itself a proof that zeta zeros lie on the line. Mathematical merits belong to the math slice; provenance court notes only the absence of external seating. | Lean formalization against Mathlib's statement, or refereed publication, seats it; a counterexample/gap analysis kills it. |
| B8 | Priority: claimant first, Alpöge–Claude after | **NOT-SEATED** | Framework-level posts predating Nov 2026 are DESCRIBED in search results, but priority for the specific claimed Law/equation requires the specific content fixed before 20 Nov 2026 (or before Alpöge-side development, reported from early October). The June-posting assertion and the short-interval narrative in claimant manuscripts conflict and neither is independently dated in what was found. | See §3 checklist. Earliest authenticated content-fixed date wins the seat; anything after 20 Nov 2026 cannot seat priority over the announcement. |

**Tally:** VERIFIED seats are the announcement, the formal checking, the rewrite's existence/terms, and Clay's non-award. Everything in the theft/priority/renaming chain is NOT-SEATED or DESCRIBED on the public record located — not thereby false, but carrying no proof yet. A claim without its proof prints as a claim, not a finding.

---

## 3. Evidence standards — briefly

### Copyright: idea vs expression
Under 17 U.S.C. §102(b), copyright does not extend to any idea, procedure, process, system, method, concept, principle, or discovery, however described. The Copyright Office states mathematical principles, formulas, and algorithms are ineligible; what is protected is the author's particular expression — text, diagrams, code as written. Consequences here: even a perfect timestamp on the Budget Law text would protect that text/code expression, not the equation or the gate/budget idea as such; and independently created similar mathematics is not infringement. A registration deposit proves what was deposited and when the Office received it; the Office does not compare deposits or adjudicate novelty/ownership. Other roads (contract/terms with the AI provider, trade secret, unfair competition, academic priority norms) have different elements and are not seated by copyright timestamps alone.

### What each timestamp actually certifies
- **Facebook:** a platform server timestamp, if obtained as an authenticated record/export, certifies a post existed in that form by that time — subject to edit history. Screenshots alone are weak; content hash + edit log + account attribution are the strong form.
- **GitHub:** server-side events (repository `created_at`, push events, issue/PR dates) are platform-recorded and comparatively strong. Commit author/committer dates are set by the committer's machine and can be set arbitrarily — weak evidence of when, though commit hashes do certify content integrity. `grh-lean`'s server creation (25 Nov 2026) is the kind of record that counts; a backdatable commit date inside any repo is not, alone.
- **Copyright Office:** receipt/registration date certifies deposit of that copy on that date — strong for "this expression existed by then," silent on idea ownership and on derivation.
- **PhilArchive/preprint servers:** version history certifies manuscript versions by date; manuscripts first appearing after 20 Nov 2026 cannot seat priority over the announcement, however early the work they describe.
- **Strongest general form:** content hash anchored by an independent timestamp authority (RFC 3161 / OpenTimestamps-style) before the contested date, plus a derivation/access chain. Priority of idea, access, and similarity are three separate proofs; a timestamp supplies at most the first.

### The checklist that would seat B3/B8
1. Pre-October/November-2026 fixed copy of the specific Law (hash + independent timestamp or platform-authenticated record).
2. Access evidence connecting that material to Alpöge/Anthropic/Claude sessions used for the proof — not merely that both parties used Claude.
3. Expert structural comparison: claimant definitions on one side, Lean definitions (`EAtH`, `CoreAtH`, slope/budget lemmas) on the other, showing derivation rather than generic analogy.
4. Reconciliation of the claimant's own timelines (June posting vs short-interval narrative).

---

## 4. Sources

Alpöge–Claude announcement and verification:
- https://scicampus.com/news/riemann-hypothesis-claude-alpoge-lean-evidence
- https://acadlink.com/blog/riemann-hypothesis-solved-ai-proof-explained
- https://www.effortlessmath.com/blog/riemann-hypothesis-explained/
- https://dlgt.io/blog/has-the-riemann-hypothesis-been-solved
- https://riemannconsole.org/explain/riemann-hypothesis-from-proof-to-understanding/
- https://www.tech-quire.com/articles/anthropic-claude-lean-riemann-hypothesis-proof/
- https://aiera.blog/riemann-hypothesis-proof-verified-two-groups/
- https://www.pib.gov.in/PressReleasePage.aspx?PRID=2352889&reg=48&lang=2

Clay Mathematics Institute:
- https://www.claymath.org/news/millennium-prize-problems-update-2/
- https://ltcconline.net/clay-mathematics-institute-riemann-prize-rules/
- https://startuptrio.com/news/who-gets-the-1-million-riemann-prize-after-claude-proof/

Shorter rewrite (grh-lean):
- https://github.com/lsernau/GRH-lean
- https://math.mit.edu/~drew/shortgrh/
- https://latent.tokyo/en/articles/2026-12-01-riemann-lean-short-proof-checks

EAtH / CoreAtH exposition:
- https://rstation.ai/problems/riemann_hypothesis/papers/192/v1
- https://ishaan2006.github.io/rh-lean-reproduction/
- https://isitsolved.com/riemann-hypothesis/map
- https://nasqret.github.io/riemann-rev/book/verification.html

Kingsley Nkrumah manuscripts and posts (claimant side, paraphrased above):
- https://philpapers.org/rec/NKRRHC
- https://dc2.philarchive.org/rec/NKRRHM
- https://philarchive.org/archive/NKRRHM
- https://philarchive.org/s/Nkrumah
- https://philpapers.org/archive/NKRTBO-2.pdf
- https://www.facebook.com/reel/1157451993389496/
- https://www.facebook.com/reel/2541625013035386/
- https://www.facebook.com/reel/1698007541817823/
- https://www.facebook.com/kingsley.nkrumah.628054/posts/pfbid02uGoMswgRmJyvZTZXbe5febdacr9Pr3rrk9TmJcARcHT5W7EffGjzywWc9ScXaYFkl

Copyright idea/expression:
- https://www.copyright.gov/help/faq/faq-protect.html
- http://www.copyright.gov/circs/circ31.pdf
- https://www.wipo.int/en/web/copyright/protection

Timestamp evidence:
- https://osintblogs.com/posts/github-osint-what-commits-keys-and-profiles-reveal
- https://timestamp.nudayosh.com/blog/prove-you-wrote-code-first
- https://stampr.eu/news/en/timestamp-source-code-git-repository

---

## 5. Staged approval step

This slice is written and staged only. **Nothing has been posted, and no approval card has been raised**, per commission. The next step waits on the parent/user: approve, red-pen, or hold this court before any announcement, comment, or outreach is fired — and fire any approval-gated step only while the user is present to tap.
