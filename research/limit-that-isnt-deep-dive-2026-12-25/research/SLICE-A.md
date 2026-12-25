# SLICE A — The Limit That Isn't: Mathematical Court

**Deep Dive:** `limit-that-isnt-deep-dive-2026-12-25`  
**Slice:** A (mathematics)  
**Date:** 2026-12-25  
**Source credited in full:** PiFerret, Facebook post, 2026-12-24 23:51 EST, https://facebook.com/61595600828120/posts/pfbid02ShJNTksmWTGcAGdXLAM2GtqxYzKfnzMNVbDNRQcqHnhT9ThHpAEP8VATpv5epNQml/

The source is summarized here, never reproduced verbatim. In substance it presents

\[
f(x,y)=\frac{x^{2}y}{x^{4}+y^{2}},\qquad (x,y)\ne(0,0),
\]

observes that straight-line approaches to the origin give height tending to \(0\), while the parabola \(y=x^{2}\) gives height exactly \(1/2\), concludes that the two-variable limit at the origin does not exist, notes the family \(y=mx^{2}\) giving \(m/(1+m^{2})\) with range \([-1/2,1/2]\), and draws the moral that agreement on straight lines does not prove a two-variable limit, although disagreement on paths disproves one. Garbled OCR in the image is not courted beyond that summary (Seat 20, NOT-SEATED).

**Court tally: 21 seats — HOLDS 16, FAILS 4, NOT-SEATED 1.**

**Verdict line:** The central mathematics HOLDS entire — every straight line through the origin gives limit \(0\), the parabola \(y=x^{2}\) sits at exactly \(1/2\) arbitrarily close to the origin, so no limit exists, no assigned value repairs it, and the full cluster set at the origin is the whole interval \([-1/2,1/2]\); the four FAILS are boundary overstatements around that core (an absolute "never" for line-checking, Gateaux derivatives "all zero," removability by assignment, and an unrestricted generalization), each proofed and lift-stated below.

---

## 0. Setup and notation

Domain: \(f\) is defined on \(\mathbb R^{2}\setminus\{(0,0)\}\). Over the reals,

\[
x^{4}+y^{2}=0 \iff x=0\ \text{and}\ y=0,
\]

so the denominator vanishes only at the origin. Where an extension is needed, write \(\tilde f(0,0)=0\) and \(\tilde f=f\) elsewhere; other assigned values are considered in Seat 14.

Two symmetries and one scaling organize everything:

- **Even in \(x\), odd in \(y\):** \(f(-x,y)=f(x,y)\), \(f(x,-y)=-f(x,y)\). Hence for \(x\ne0\), \(\operatorname{sign} f=\operatorname{sign} y\).
- **Anisotropic (weighted) homogeneity:** for \(t\ne0\),
  \[
  f(tx,t^{2}y)=\frac{t^{4}x^{2}y}{t^{4}x^{4}+t^{4}y^{2}}=f(x,y).
  \]
  The function is invariant under the dilation \((x,y)\mapsto(tx,t^{2}y)\) — weights \((1,2)\) — but not under ordinary dilation \((x,y)\mapsto(tx,ty)\). This single fact is the engine of the whole example: the "natural" approach curves are parabolas \(y=mx^{2}\), which the weighted dilation preserves, while straight lines \(y=kx\) are crushed toward the \(x\)-axis under it.

---

## 1. The court, seat by seat

### Seat 1 — Straight paths \(y=kx\) give limit \(0\). **HOLDS**

For \(x=t\ne0\), \(y=kt\):

\[
f(t,kt)=\frac{t^{2}\cdot kt}{t^{4}+k^{2}t^{2}}=\frac{kt}{t^{2}+k^{2}}\quad(k\ne0),
\qquad f(t,0)=0.
\]

For fixed \(k\ne0\), \(\dfrac{kt}{t^{2}+k^{2}}\to0\) as \(t\to0\); indeed \(\left|\dfrac{kt}{t^{2}+k^{2}}\right|\le\dfrac{|t|}{|k|}\). More precisely \(f(t,kt)\sim t/k\) as \(t\to0\): the height vanishes *linearly* in \(t\), with coefficient \(1/k\). That coefficient blowing up as \(k\to0\) is the first symptom of non-uniformity (Seats 10–12).

### Seat 2 — Axes and the vertical line give \(0\). **HOLDS**

- \(y=0,\ x\ne0:\ f(x,0)=0\).
- \(x=0,\ y\ne0:\ f(0,y)=0/y^{2}=0\).

So the vertical line \(x=0\) (the one straight line not of the form \(y=kx\)) also gives identically \(0\). Every straight line through the origin, without exception, has \(f\to0\) along it. In fact \(f\) is identically \(0\) on both axes.

### Seat 3 — The parabola \(y=x^{2}\) gives exactly \(1/2\). **HOLDS**

For \(x=t\ne0\), \(y=t^{2}\):

\[
f(t,t^{2})=\frac{t^{2}\cdot t^{2}}{t^{4}+t^{4}}=\frac{t^{4}}{2t^{4}}=\frac12.
\]

Exactly \(1/2\) at every point of the parabola except the origin (where \(f\) is undefined), hence in every neighborhood of the origin, however small. By oddness in \(y\), \(f(t,-t^{2})=-1/2\) exactly.

### Seat 4 — The limit at the origin does not exist. **HOLDS**

Two sequences tending to \((0,0)\): \((1/n,0)\) with \(f=0\), and \((1/n,1/n^{2})\) with \(f=1/2\). A limit, if it existed, would have to equal both sequential limits; \(0\ne1/2\). Hence \(\lim_{(x,y)\to(0,0)}f(x,y)\) does not exist. ∎

### Seat 5 — The family \(y=mx^{2}\): value \(m/(1+m^{2})\), range \([-1/2,1/2]\), extrema at \(m=\pm1\). **HOLDS**

For \(x=t\ne0\), \(y=mt^{2}\):

\[
f(t,mt^{2})=\frac{t^{2}\cdot mt^{2}}{t^{4}+m^{2}t^{4}}=\frac{m}{1+m^{2}},
\]

constant along the whole parabola (weighted homogeneity, §0). Let \(g(m)=m/(1+m^{2})\). Then

\[
g'(m)=\frac{1-m^{2}}{(1+m^{2})^{2}},
\]

so \(g\) increases on \((-1,1)\), decreases outside, with maximum \(g(1)=1/2\), minimum \(g(-1)=-1/2\), and \(g(m)\to0\) as \(m\to\pm\infty\). By continuity on \([-1,1]\), the range of \(g\) is exactly \([-1/2,1/2]\). Note the reciprocal symmetry \(g(m)=g(1/m)\) for \(m\ne0\): e.g. \(g(2)=g(1/2)=2/5\).

### Seat 6 — Agreement on all straight lines, by itself, does not prove a two-variable limit; disagreement on paths disproves one. **HOLDS**

Disagreement disproving is the contrapositive of the sequential characterization of limits (Seat 4). Agreement not proving is witnessed by this very function: Seats 1–2 show agreement (every line gives \(0\)); Seat 4 shows the limit does not exist. One counterexample settles the general claim: no amount of straight-line checking, even *all* lines, is by itself a proof of existence. ∎

### Seat 7 — The absolute reading: line-checking can *never* figure in a proof of existence. **FAILS**

- **Reasoning:** Seat 6 kills line-agreement *alone*. It does not kill line-agreement *plus a uniformity estimate*, and uniformity in direction is exactly the missing ingredient. Read literally as an absolute ban, the claim is false.
- **Proof:** In polar coordinates (Seat 10), \(\lim_{(x,y)\to0}f=L\) iff \(f(r\cos\theta,r\sin\theta)\to L\) as \(r\to0^{+}\) *uniformly in \(\theta\)*. So line limits plus a bound \(|f-L|\le h(r)\) with \(h(r)\to0\) independent of direction *does* prove the limit. Concrete witness: \(h(x,y)=\dfrac{x^{2}y}{x^{2}+y^{2}}\) has line limits \(0\) and polar form \(r\cos^{2}\theta\sin\theta\), so \(|h|\le r\) uniformly in \(\theta\), proving \(\lim h=0\). The lines were checked; the uniform bound is what converted checking into proof.
- **Lift:** Restate as Seat 6 — agreement on lines alone never proves existence; agreement plus uniformity in direction (equivalently a direction-independent dominating bound) does. Under that restatement the seat HOLDS.

### Seat 8 — \(f\) is continuous (indeed smooth) away from the origin. **HOLDS**

\(f\) is a quotient of polynomials with denominator \(x^{4}+y^{2}>0\) on \(\mathbb R^{2}\setminus\{(0,0)\}\); hence \(f\) is \(C^{\infty}\) (indeed real-analytic) there. The origin is the sole singularity. ∎

### Seat 9 — Global bound \(|f|\le 1/2\), sharp. **HOLDS**

By AM–GM, for all real \(x,y\):

\[
x^{4}+y^{2}\ \ge\ 2\sqrt{x^{4}y^{2}}\ =\ 2x^{2}|y|.
\]

If \(x=0\) or \(y=0\) then \(f=0\). Otherwise \(|f|=\dfrac{x^{2}|y|}{x^{4}+y^{2}}\le\dfrac{x^{2}|y|}{2x^{2}|y|}=\dfrac12\). Equality in AM–GM iff \(x^{4}=y^{2}\), i.e. \(|y|=x^{2}\): the bound is attained on both parabolas \(y=\pm x^{2}\) (Seat 3), so \(1/2\) is best possible, and the global range of \(f\) is exactly \([-1/2,1/2]\) (every intermediate value is attained, Seat 5; indeed any point with \(x\ne0\) lies on \(y=mx^{2}\) for \(m=y/x^{2}\)). ∎

### Seat 10 — The polar-coordinate pitfall: fixed \(\theta\) gives \(0\), but convergence is not uniform in \(\theta\). **HOLDS**

With \(x=r\cos\theta\), \(y=r\sin\theta\) (\(r>0\)):

\[
f=\frac{r^{3}\cos^{2}\theta\sin\theta}{r^{4}\cos^{4}\theta+r^{2}\sin^{2}\theta}
=\frac{r\cos^{2}\theta\sin\theta}{\,r^{2}\cos^{4}\theta+\sin^{2}\theta\,}.
\]

- **Fixed \(\theta\):** if \(\sin\theta\ne0\), the denominator tends to \(\sin^{2}\theta>0\) while the numerator is \(O(r)\), so \(f\to0\). If \(\sin\theta=0\), \(f=0\) identically. So along every ray — every straight line — the polar form "proves" \(0\). This is precisely the trap: holding \(\theta\) fixed only re-tests straight lines.
- **\(\theta\) depending on \(r\):** the parabola \(y=x^{2}\) meets every circle of radius \(r>0\) (solve \(x^{2}+x^{4}=r^{2}\); \(x^{2}=\tfrac{-1+\sqrt{1+4r^{2}}}{2}\)), and \(f=1/2\) there; likewise \(y=-x^{2}\) gives \(-1/2\). Hence for **every** \(r>0\),
  \[
  \sup_{\theta} f(r,\theta)=\tfrac12,\qquad \inf_{\theta} f(r,\theta)=-\tfrac12
  \]
  (using Seat 9 for the bound). Along the parabola, \(\theta=\arctan(x)\sim r\to0\): the bad direction slides toward the \(x\)-axis as \(r\) shrinks, escaping every fixed-\(\theta\) test.
- **Consequence:** there is no dominating \(h(r)\to0\) with \(|f|\le h(r)\); any polar proof attempt that bounds the \(\theta\)-dependent factor by a constant is committing the fallacy. A correct polar proof must produce a bound uniform in \(\theta\) (compare Seat 7's witness, where \(|h|\le r\) works).

### Seat 11 — "Gateaux directional derivatives are all zero." **FAILS**

- **Reasoning:** Straight-line *values* tending to \(0\) (Seats 1–2) says \(f(tv)=o(1)\) as \(t\to0\). A directional derivative asks the sharper question \(f(tv)/t\) — whether \(f(tv)=o(t)\). Seat 1 already shows \(f(t,kt)\sim t/k\), which is \(O(t)\) with nonzero coefficient, not \(o(t)\). The claim conflates the two rates.
- **Proof:** Take the extension \(\tilde f(0,0)=0\). For a direction \(v=(a,b)\),
  \[
  \frac{\tilde f(tv)-\tilde f(0)}{t}
  =\frac{1}{t}\cdot\frac{t^{3}a^{2}b}{t^{4}a^{4}+t^{2}b^{2}}
  =\frac{a^{2}b}{t^{2}a^{4}+b^{2}}
  \ \xrightarrow[t\to0]{}\ 
  \begin{cases} a^{2}/b, & b\ne0,\\ 0, & b=0.\end{cases}
  \]
  For a unit vector \(u=(\cos\theta,\sin\theta)\): \(D_{u}\tilde f(0)=\cos^{2}\theta/\sin\theta\) when \(\sin\theta\ne0\), and \(0\) when \(\sin\theta=0\). In particular \(D_{(1,1)}\tilde f(0)=1\ne0\). Only the partial derivatives vanish: \(D_{e_{1}}=D_{e_{2}}=0\).
- **Lift:** Replace "all zero" with the formula above: partials zero, general directional derivative \(a^{2}/b\) (\(b\ne0\)). (If one wants a variant whose Gateaux derivatives genuinely are all zero yet which is still discontinuous, none exists with this denominator and a monomial numerator of the same shape — raising the numerator to \(x^{3}y\) makes \(D_{v}=0\) for all \(v\) but also makes the function continuous at the origin, Seat 19. The nonzero, direction-singular Gateaux map is intrinsic to the critical scaling, Seat 18.)

### Seat 12 — What straight-line agreement *does* prove: Gateaux derivatives exist in every direction, yet \(\tilde f\) is discontinuous and not Fréchet differentiable. **HOLDS**

From Seat 11's computation, \(D_{v}\tilde f(0)\) exists (two-sided) for every \(v\). But:

- **Discontinuous:** \(\tilde f=1/2\) on \(y=x^{2}\) arbitrarily close to \(0\), while \(\tilde f(0)=0\) (Seat 4). So existence of all directional derivatives does not imply continuity.
- **Gateaux map is not linear:** \(D_{(1,1)}=1\) but \(D_{e_{1}}+D_{e_{2}}=0+0=0\). A Fréchet derivative would force \(D_{v}=L(v)\) linear; also the partials would force \(L=0\), hence all \(D_{v}=0\), contradicting \(D_{(1,1)}=1\). So \(\tilde f\) is not Fréchet differentiable at \(0\) — proved twice over (discontinuity alone suffices; the nonlinear Gateaux map is an independent obstruction).
- **Gateaux map is unbounded near horizontal directions:** \(D_{u}=\cos^{2}\theta/\sin\theta\sim1/\theta\) as \(\theta\to0\), while \(D_{u}=0\) at \(\theta=0\) exactly. The ridge tangent to the \(x\)-axis (Seat 17) is what the directional derivatives are feeling: directions nearly horizontal have enormous slope because the ridge, though never met by any fixed line near \(0\) except at \(0\), passes within distance \(\sim\theta^{2}\) of the ray at angle \(\theta\).

Summary of the hierarchy this function separates: line limits agree \(\nRightarrow\) joint limit; partials exist \(\nRightarrow\) continuity; all directional derivatives exist \(\nRightarrow\) continuity, linearity, or Fréchet differentiability.

### Seat 13 — Epsilon–delta formulation of the failure. **HOLDS**

The limit statement would be: \(\exists L\ \forall\varepsilon>0\ \exists\delta>0\ \forall (x,y):\ 0<\sqrt{x^{2}+y^{2}}<\delta\Rightarrow|f(x,y)-L|<\varepsilon\).

Negation, witnessed concretely: take \(\varepsilon=1/4\). For **every** \(\delta>0\), choose \(t>0\) small enough that both \((t,0)\) and \((t,t^{2})\) lie within distance \(\delta\) of the origin (e.g. \(t=\min(\delta/2,1/2)\) gives \(\sqrt{t^{2}+t^{4}}<\delta\)). Then \(f(t,0)=0\) and \(f(t,t^{2})=1/2\). If both \(|0-L|<1/4\) and \(|1/2-L|<1/4\) held, the triangle inequality would give \(1/2\le|1/2-L|+|L-0|<1/2\), a contradiction. So no \(L\) and no \(\delta\) work for \(\varepsilon=1/4\); the limit does not exist. The choice \(\varepsilon=1/4\) is exactly half the separation between the two path values — the largest scale at which the contradiction is strict. ∎

### Seat 14 — "Some assigned value at the origin makes \(f\) continuous (removable singularity)." **FAILS**

- **Reasoning:** Removability requires the limit to exist (finite) and merely differ from, or lack, a value. Here the limit itself does not exist (Seats 4, 13), so there is no candidate value for continuity to use.
- **Proof:** For any assigned value \(c\), continuity at \(0\) would require \(f\to c\) along every path; along \(y=0\) that forces \(c=0\), along \(y=x^{2}\) it forces \(c=1/2\). Contradiction. Hence no assignment works; the discontinuity of any extension is non-removable (essential in the multivariable sense: the cluster set, Seat 15, is a whole interval rather than a point).
- **Lift:** No lift exists within value-assignment. The singularity is removed only by changing the function in every neighborhood of the origin (e.g. the \(x^{3}y\) variant, Seat 19), or by restricting the domain to a set that excludes approach along \(y=mx^{2}\) with \(m\ne0\) — e.g. a cusp region \(|y|\le x^{4}\) type restriction where \(|f|\le x^{6}/x^{4}=x^{2}\to0\). On the full punctured plane, the seat stands failed.

### Seat 15 — Cluster set at the origin is the entire interval \([-1/2,1/2]\). **HOLDS**

Every value \(c\in[-1/2,1/2]\) is a sequential limit at the origin: choose \(m\) with \(g(m)=m/(1+m^{2})=c\) (Seat 5, range is the full interval); along \(y=mx^{2}\), \(f\equiv c\) at points arbitrarily close to \(0\). No value outside \([-1/2,1/2]\) is a sequential limit, by the global bound (Seat 9). Hence the set of limits along paths/sequences — the cluster set — is exactly \([-1/2,1/2]\). The origin is not a point where \(f\) "almost" has a value; it is a point where \(f\) accumulates onto *every* value in its range. ∎

### Seat 16 — Level sets are parabolas \(y=mx^{2}\) (or empty). **HOLDS**

Solve \(f(x,y)=c\).

- \(c=0\): \(x^{2}y=0\), so the level set is the union of the two axes minus the origin.
- \(c\ne0\): then \(x\ne0\) (since \(f(0,y)=0\)), and
  \[
  x^{2}y=cx^{4}+cy^{2}\iff cy^{2}-x^{2}y+cx^{4}=0
  \iff y=x^{2}\,\frac{1\pm\sqrt{1-4c^{2}}}{2c},
  \]
  provided \(1-4c^{2}\ge0\).
  - \(0<|c|<1/2\): two distinct parabolas \(y=m_{+}x^{2}\), \(y=m_{-}x^{2}\) with \(m_{+}m_{-}=1\) (reciprocal pair, echoing \(g(m)=g(1/m)\)), \(m_{+}+m_{-}=1/c\), both of the sign of \(c\); one has \(|m|<1\), the other \(|m|>1\).
  - \(c=1/2\): the double root \(y=x^{2}\). \(c=-1/2\): \(y=-x^{2}\).
  - \(|c|>1/2\): discriminant negative — level set empty (consistent with Seat 9).

Every nonempty level set with \(c\ne0\) is one or two parabolas tangent to the \(x\)-axis at the origin; all of them accumulate at the origin, which is the level-set picture of Seat 15.

### Seat 17 — Graph geometry: a ridge and a valley tangent to the \(x\)-axis; critical loci. **HOLDS**

- **Ridge/valley:** The global maximum \(1/2\) is attained along the entire parabola \(y=x^{2}\) (minus origin) and the global minimum \(-1/2\) along \(y=-x^{2}\). In the graph \(z=f(x,y)\) these are a horizontal ridge line and valley line at heights \(\pm1/2\), lying in the vertical parabolic cylinders over \(y=\pm x^{2}\), both tangent to the \(x\)-axis at the origin and closing onto the missing point \((0,0,\pm1/2)\) — which is not part of the graph, since \(f\) is undefined at the origin. The surface is trapped between the planes \(z=\pm1/2\) (Seat 9), is \(0\) on both coordinate axes, positive for \(y>0\), negative for \(y<0\) (\(x\ne0\)).
- **Cross-sections:** Fix \(x=a\ne0\): \(y\mapsto\dfrac{a^{2}y}{a^{4}+y^{2}}\) is a Lorentzian-shaped odd curve with max \(1/2\) at \(y=a^{2}\), min \(-1/2\) at \(y=-a^{2}\), decaying like \(a^{2}/y\) for large \(|y|\). As \(a\to0\) the height stays \(1/2\) while the width shrinks like \(a^{2}\) — a spike of constant height and quadratically vanishing width, which is why straight lines (which at abscissa \(a\) sit at height-coordinate \(y=ka\), far outside the spike width \(a^{2}\) when \(a\) is small) miss it. Fix \(y=b>0\): \(x\mapsto\dfrac{bx^{2}}{x^{4}+b^{2}}\) is even, \(0\) at \(x=0\), max \(1/2\) at \(x=\pm\sqrt b\), decaying like \(b/x^{2}\).
- **Critical points:** \(\displaystyle f_{x}=\frac{2xy\,(y^{2}-x^{4})}{(x^{4}+y^{2})^{2}},\qquad f_{y}=\frac{x^{2}(x^{4}-y^{2})}{(x^{4}+y^{2})^{2}}\) (symbolically verified, §2). \(f_{y}=0\) iff \(x=0\) or \(y=\pm x^{2}\), and each case also gives \(f_{x}=0\). So the critical set in the domain is exactly \(\{x=0,y\ne0\}\cup\{y=x^{2},x\ne0\}\cup\{y=-x^{2},x\ne0\}\): the ridge and valley (global extrema, degenerate along their length) plus the \(y\)-axis at height \(0\), a degenerate local-minimum floor for \(y>0\) (nearby \(f\ge0\)) and local-maximum floor for \(y<0\) (nearby \(f\le0\)).
- **Far field:** The ridge persists to infinity: \(f=1/2\) on \(y=x^{2}\) for arbitrarily large \(x\) too, so \(f\) has no limit at infinity either; but along any fixed horizontal line \(y=b\ne0\), \(f\to0\) as \(|x|\to\infty\), and along any fixed vertical line \(x=a\ne0\), \(f\to0\) as \(|y|\to\infty\).

### Seat 18 — Generalization \(x^{a}y^{b}/(x^{c}+y^{d})\): scaling criterion. **HOLDS under stated hypotheses; FAILS unrestricted.**

**18a. Under hypotheses \(a,b\ge0\), \(c,d>0\), with non-cancelling denominator** \(F(x,y)=\dfrac{|x|^{a}|y|^{b}}{|x|^{c}+|y|^{d}}\) (this includes integer cases with \(c,d\) even, e.g. the present \(a=2,b=1,c=4,d=2\)): **HOLDS** that the threshold is

\[
\alpha+\beta\ \text{vs}\ 1,\qquad \alpha=\frac{a}{c},\ \beta=\frac{b}{d}.
\]

- *Balanced path:* the denominator's two terms balance when \(|y|^{d}\sim|x|^{c}\), i.e. \(y=mx^{c/d}\) (\(x>0\), \(m>0\)). There
  \[
  F=\frac{m^{b}\,x^{\,a+bc/d}}{x^{c}(1+m^{d})}
  =\frac{m^{b}}{1+m^{d}}\;x^{\,c(\alpha+\beta-1)}.
  \]
  Under the weighted dilation \((x,y)\mapsto(tx,t^{c/d}y)\), \(F\) scales by \(t^{\,a+bc/d-c}=t^{c(\alpha+\beta-1)}\): weighted-homogeneous of degree \(c(\alpha+\beta-1)\) with weights \((1,c/d)\). Present case: weights \((1,2)\), degree \(0\) — scale-invariant, hence constant on parabolas.
- *\(\alpha+\beta>1\):* limit \(0\). Proof: with \(u=|x|^{c}\), \(v=|y|^{d}\), \(F=u^{\alpha}v^{\beta}/(u+v)\le(u+v)^{\alpha+\beta-1}\to0\), since \(u^{\alpha}v^{\beta}\le(u+v)^{\alpha+\beta}\).
- *\(\alpha+\beta=1\) (critical):* \(F\) is bounded (\(u^{\alpha}v^{\beta}\le\alpha u+\beta v\le u+v\) by weighted AM–GM, so \(F\le1\)), but along \(y=mx^{c/d}\) it tends to \(m^{b}/(1+m^{d})\), which varies with \(m\); no limit. Present case: \(\alpha=\beta=1/2\), sum exactly \(1\) — the example sits precisely on the critical line, which is why it is bounded yet limit-free.
- *\(\alpha+\beta<1\):* along the balanced path \(F\to+\infty\); unbounded in every neighborhood of the origin, no finite limit.
- *Why lines mislead:* along \(y=kx\) (\(k\ne0\)) the numerator is order \(|x|^{a+b}\) and the denominator is dominated by the *smaller* exponent, order \(|x|^{\min(c,d)}\); lines give limit \(0\) whenever \(a+b>\min(c,d)\). Present case: \(3>2\), so lines give \(0\) even though the balanced curve \(y=mx^{2}\) (tangent to the \(x\)-axis because \(c/d=2>1\)) detects the criticality. Line tests see the exponent \(\min(c,d)\); the truth is governed by the weighted balance \(c/d\).

**18b. The same criterion stated for unrestricted \(x^{a}y^{b}/(x^{c}+y^{d})\) (arbitrary signs/exponents): FAILS.**

- **Reasoning:** With odd powers the denominator can cancel, creating singular curves through the origin that the scaling criterion does not see; with non-integer powers the expression may not even be real-valued on a full punctured neighborhood.
- **Proof (counterexample):** \(F(x,y)=\dfrac{x^{2}y^{2}}{x^{3}+y^{3}}\) has \(\alpha+\beta=\tfrac23+\tfrac23=\tfrac43>1\), so the unrestricted criterion would predict limit \(0\). But along \(y=-x+x^{2}\),
  \[
  F=\frac{(t-1)^{2}}{t^{2}-3t+3}\ \xrightarrow[t=x\to0]{}\ \frac13\ne0,
  \]
  while along \(y=0\), \(F=0\). No limit \(0\); indeed the denominator vanishes on the whole line \(y=-x\).
- **Lift:** Impose the 18a hypotheses — \(a,b\ge0\), \(c,d>0\), denominator \(|x|^{c}+|y|^{d}\) (or even integer \(c,d\) with integer \(a,b\)). Under the lift the criterion HOLDS as proved.

### Seat 19 — Related classic counterexamples and the contrast class. **HOLDS**

Each verified by the displayed path computation (and numerically, §2):

- \(\dfrac{xy}{x^{2}+y^{2}}\): lines already disagree — \(y=kx\) gives \(k/(1+k^{2})\) (\(0\) on axes, \(1/2\) on \(y=x\)). Critical case \(\alpha+\beta=\tfrac12+\tfrac12=1\) with balanced curve a *line* (\(c/d=1\)), so line tests suffice to kill it. The present function is the sharper specimen: balanced curve bent (\(c/d=2\)), lines blind.
- \(\dfrac{x^{2}y}{x^{4}+y^{4}}\): \(\alpha+\beta=\tfrac12+\tfrac14<1\), unbounded: \(y=kx\) gives \(k/\bigl(t(1+k^{4})\bigr)\to\pm\infty\); \(y=x^{2}\) gives \(\to1\). Lines detect the blow-up here.
- \(\dfrac{x^{2}y}{x^{6}+y^{2}}\): lines give \(0\) (\(y=kx\): \(\dfrac{kt}{k^{2}+t^{4}}\to0\)), \(y=x^{2}\) gives \(\to1\), but the balanced curve \(y=x^{3}\) gives \(1/(2x)\to\infty\) (\(\alpha+\beta=\tfrac13+\tfrac12<1\)). Same line-blindness as the present function, one degree more violent: boundedness itself fails.
- \(\dfrac{x^{3}y}{x^{4}+y^{2}}\) (one extra \(x\)): \(\alpha+\beta=\tfrac34+\tfrac12>1\), limit \(0\), by the squeeze \(|F|\le|x|/2\) from AM–GM \(x^{4}+y^{2}\ge2x^{2}|y|\). Extended by \(0\) at the origin it is continuous, partials and all Gateaux derivatives are \(0\), yet it is still not Fréchet differentiable with derivative \(0\) at the origin along \(y=x^{2}\) at the rate required? — check: on \(y=x^{2}\), \(F=x/2\), and \(|h|\sim|x|\), so \(F/|h|\to1/2\ne0\); continuity plus vanishing Gateaux derivatives still does not give Fréchet differentiability. (This is the correct home for the "Gateaux all zero" phenomenon mis-seated in Seat 11.)
- \(\dfrac{x^{2}y}{x^{2}+y^{2}}\): \(\alpha+\beta=1+\tfrac12>1\), limit \(0\) with uniform polar bound \(|F|\le r\) (Seat 7); continuous extension, partials \(0\), Gateaux \(D_{u}=\cos^{2}\theta\sin\theta\) nonlinear — continuous but not Fréchet differentiable. Together with Seats 11–12 this separates: continuous \(\nRightarrow\) differentiable; Gateaux-everywhere \(\nRightarrow\) continuous; Gateaux-zero-everywhere \(+\) continuous \(\nRightarrow\) Fréchet.

### Seat 20 — Exact wording/OCR content of the source image beyond the summary. **NOT-SEATED**

- **Reasoning:** The task summary supplies the mathematical substance, and Seats 1–19 court that substance completely; the image OCR is stated to be garbled, so no claim about the post's exact phrasing, notation, or any additional assertions in the image can be proofed from what is in hand.
- **Lift:** A legible image or a faithful transcript of the post. On receipt, any additional claims seat as new court items; nothing in Seats 1–19 depends on the wording, only on the function and the claims as summarized.

---

## 2. Numerical verification (Python)

Computed independently of the proofs (float arithmetic; symbolic checks via SymPy). Numerics corroborate; the proofs above are what seat the verdicts.

**Straight lines \(f(t,kt)=kt/(t^{2}+k^{2})\):**

| \(k\) | \(t=10^{-1}\) | \(t=10^{-2}\) | \(t=10^{-3}\) |
|---|---|---|---|
| \(-3\) | \(-0.0332963\) | \(-0.00333330\) | \(-0.000333333\) |
| \(-1\) | \(-0.0990099\) | \(-0.00999900\) | \(-0.000999999\) |
| \(-0.5\) | \(-0.192308\) | \(-0.0199920\) | \(-0.00199999\) |
| \(0\) | \(0\) | \(0\) | \(0\) |
| \(0.5\) | \(0.192308\) | \(0.0199920\) | \(0.00199999\) |
| \(1\) | \(0.0990099\) | \(0.00999900\) | \(0.000999999\) |
| \(3\) | \(0.0332963\) | \(0.00333330\) | \(0.000333333\) |

Axes: \(f(t,0)=f(0,t)=0\) exactly. Parabola: \(f(t,t^{2})=0.5\) at \(t=1,0.1,0.01,-0.1\) (to float precision). ✓ Seats 1–3.

**Family \(y=mx^{2}\) at \(x=0.01\):** \(m=-2,-1,-0.5,0,0.5,1,2,10\) give \(-0.4,-0.5,-0.4,0,0.4,0.5,0.4,0.0990099\), matching \(m/(1+m^{2})\) exactly, extrema \(\mp0.5\) at \(m=\mp1\), reciprocal symmetry \(g(2)=g(0.5)=0.4\). ✓ Seat 5.

**Boundedness:** \(2\times10^{6}\) log-scale random samples (\(|x|\in[10^{-6},10^{2}]\), \(|y|\in[10^{-12},10^{2}]\), random signs): max \(|f|=0.4999999999999856\), attained near the ridge at \((x,y)\approx(-2.12\times10^{-5},-4.50\times10^{-10})\) where \(y\approx-x^{2}\). Never exceeds \(1/2\). ✓ Seat 9.

**Gateaux quotients \(\tilde f(tv)/t\):** \(v=(1,1)\): \(0.990099\) at \(t=10^{-1}\), \(0.999999\) at \(t=10^{-3}\), \(0.9999999999\) at \(t=10^{-5}\) \(\to1=a^{2}/b\), **not** \(0\). \(v=(2,-3)\): \(-1.31004,-1.33333,-1.3333333331\) \(\to-4/3=a^{2}/b\). \(v=(1,0),(0,1)\): identically \(0\). ✓ Seats 11–12 (the FAIL and its correction).

**Epsilon–delta witness:** for \(\delta=1,0.1,10^{-6}\), the point \((t,t^{2})\) with \(t=\delta/2\) satisfies \(\sqrt{t^{2}+t^{4}}<\delta\) and \(f=0.5\). ✓ Seat 13.

**Level sets:** discriminant factor \(1-4c^{2}\): \(0\) at \(c=0.5\), \(0.75\) at \(c=\pm0.25\), negative (\(-0.44\)) at \(c=0.6\) (empty). ✓ Seat 16.

**Symbolic (SymPy):** \(f_{x}=-2xy(x^{2}-y)(x^{2}+y)/(x^{4}+y^{2})^{2}\), \(f_{y}=x^{2}(x^{2}-y)(x^{2}+y)/(x^{4}+y^{2})^{2}\) ✓ Seat 17; directional quotient simplifies to \(a^{2}b/(a^{4}t^{2}+b^{2})\) ✓ Seat 11; circle–parabola intersection \(x^{2}=\tfrac{-1+\sqrt{1+4r^{2}}}{2}\) gives \(x^{2}+x^{4}=r^{2}\) and \(f=1/2\) ✓ Seat 10; cousins' path formulas \(k/(k^{2}+1)\), \(k/\bigl(t(k^{4}+1)\bigr)\), \(kt/(k^{2}+t^{4})\), \(m/(m^{2}+t^{2})\), \(1/(2t)\), \(kt^{2}/(k^{2}+t^{2})\), \(mt/(m^{2}+1)\) ✓ Seat 19; unrestricted-generalization counterexample \(\frac{x^{2}y^{2}}{x^{3}+y^{3}}\) along \(y=-x+x^{2}\) equals \(\frac{(t-1)^{2}}{t^{2}-3t+3}\to\frac13\) (values \(0.29889,0.32999,0.33300\) at \(t=0.1,0.01,0.001\)) ✓ Seat 18b.

---

## 3. Inputs / Processes / Outputs / Tolerances

- **Inputs:** the source summary (function, path claims, range claim, moral); the task's court list (axes/vertical, parabola, range extremum, continuity away from origin, AM–GM bound, polar pitfall, Gateaux, epsilon–delta, removability, level sets, graph geometry, weighted-homogeneity generalization, classic counterexamples).
- **Processes:** exact path algebra; AM–GM; polar uniformity analysis via \(\sup_{\theta}\); Gateaux quotient computation; epsilon–delta negation with \(\varepsilon=1/4\); level-set quadratic; gradient factorization; weighted-scaling threshold \(\alpha+\beta\) vs \(1\) with counterexample for the unrestricted form; independent numeric + symbolic verification.
- **Outputs:** 21-seat court (HOLDS 16, FAILS 4, NOT-SEATED 1), each FAIL carrying reasoning + proof + lift inline, the NOT-SEATED seat naming its lift; this file.
- **Tolerances:** exact rational/symbolic results throughout; float numerics agree to displayed precision and are corroboration only — no verdict rests on numerics. Literal reading enforced: overbroad absolutes (Seats 7, 18b) are failed at their literal seat and re-seated under explicit scope, not rescued by restatement.

---

## 4. Closing summary for the parent strike

The post's core is correct and is in fact the canonical specimen of its phenomenon: \(f(x,y)=x^{2}y/(x^{4}+y^{2})\) is bounded by \(1/2\) (AM–GM, sharp), smooth away from the origin, identically \(0\) on both axes, tends to \(0\) along **every** straight line through the origin, yet equals \(1/2\) on \(y=x^{2}\) and \(-1/2\) on \(y=-x^{2}\) arbitrarily close to the origin; the family \(y=mx^{2}\) realizes every value \(m/(1+m^{2})\in[-1/2,1/2]\), so the cluster set at the origin is the full interval, the limit does not exist (epsilon–delta fails at \(\varepsilon=1/4\) for every \(\delta\)), and no assigned value makes it continuous. Polar coordinates fail exactly through non-uniformity in \(\theta\): \(\sup_{\theta}f=1/2\) on every circle \(r>0\), the bad angle sliding to \(0\) like \(r\). Straight-line agreement proves the limit *would have to be* \(0\) and yields Gateaux derivatives everywhere — but those derivatives are \(a^{2}/b\), **not** all zero (partials only), nonlinear and unbounded near horizontal directions, coexisting with discontinuity. The governing principle is weighted homogeneity: \(\alpha+\beta=a/c+b/d=1\) is the critical line between limit-\(0\) (\(>1\)) and blow-up (\(<1\)) for non-cancelling denominators; unrestricted, the generalization fails by denominator cancellation. Level sets are reciprocal parabola pairs \(y=m_{\pm}x^{2}\), \(m_{+}m_{-}=1\); the graph is a \(1/2\)-ridge and \(-1/2\)-valley tangent to the \(x\)-axis, of constant height and quadratically narrowing width — invisible to every straight line, which is the whole lesson.

*Slice A only. Not announced, not pushed, per tasking.*
