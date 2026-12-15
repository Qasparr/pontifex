# Math Court — “EIGHT CORNERS, TWO QUATERNIONS, ONE DIRAC EQUATION”

Source under review: Facebook post dated 2026-12-15 by Greg Partin, plus the
image text supplied with it (LFM electron candidate; spin axis conceptual, not
yet proven; 360° sign / 720° return; finite-orbit and exchange tests open).

Scope: only what follows from the relations stated in the post is verified
here. The post does not supply the explicit $8\times8$ matrices or the
Hamiltonian construction, so every claim depending on those is marked
**not seated from the post**, with the lift that would seat it.

## I. Verified from the stated relations

### 1. $A,K$ generate a quaternion algebra — VERIFIED, standard

Given real operators with
$$A^2=K^2=-I,\qquad AK=-KA,$$
the third relation is redundant:
$$(AK)^2=AKAK=A(KA)K=-A^2K^2=-I.$$
$A$, $K$, $AK$ pairwise anticommute (e.g. $A(AK)=-K$, $(AK)A=+K$).
Setting $i=A$, $j=K$, $k=AK$ gives $ij=k$, $jk=i$, $ki=j$,
$i^2=j^2=k^2=ijk=-I$: exactly the quaternion relations
($\mathrm{Cl}_{0,2}\cong\mathbb H$, textbook).

$\{I,A,K,AK\}$ is linearly independent from the relations alone:
conjugation by $A$ fixes $I,A$ and negates $K,AK$, so
$aI+bA+cK+dAK=0$ splits into $aI+bA=0$ and $(cI+dA)K=0$;
$K$ is invertible, and $aI+bA=0$ with $(a,b)\ne0$ would force $A$ to be a
real scalar squaring to $-I$, impossible. Hence the generated algebra is
4-dimensional over $\mathbb R$ and isomorphic to $\mathbb H$ — not a
degenerate quotient.

### 2. The sphere of imaginary units — VERIFIED, standard

For $F=aI+bA+cK+dAK$, write $J=bA+cK+dAK$. Pairwise anticommutation kills
all cross terms:
$$J^2=-(b^2+c^2+d^2)I,\qquad
F^2=\bigl(a^2-(b^2+c^2+d^2)\bigr)I+2aJ.$$
$F^2=-I$ forces $2ab=2ac=2ad=0$ and $a^2-(b^2+c^2+d^2)=-1$.
$a\ne0$ gives $b=c=d=0$ and $a^2=-1$, impossible over $\mathbb R$.
Therefore $a=0$ and
$$b^2+c^2+d^2=1,$$
a 2-sphere $S^2$ of complex structures **inside the quaternion algebra**.
Court note: this is not the space of all complex structures on
$\mathbb R^8$, which is far larger; the sphere is relative to the
commutant/algebra restriction (see §II.1).

### 3. All $J$ on the sphere are conjugate; stabilizer is $U(1)$ — VERIFIED, standard

Conjugation by unit quaternions acts as $SO(3)$ on
$\mathrm{Im}\,\mathbb H=\mathrm{span}\{A,K,AK\}$, transitively on $S^2$.
So any two imaginary units are related by $J'=qJq^{-1}$ for a unit
quaternion $q$ in the algebra. The stabilizer/centralizer of a chosen
unit, say $K$, inside the algebra is
$$\{\cos\theta\, I+\sin\theta\, K:\theta\in\mathbb R\}\cong U(1)\cong S^1,$$
i.e. $\mathrm{span}\{I,K\}\cong\mathbb C$. That is the residual circle —
**within the quaternion algebra**. In all of $M_8(\mathbb R)$ the
centralizer of a complex structure $K$ is $\mathfrak{gl}_4(\mathbb C)$
(real dimension 32; unitary part $U(4)$, dimension 16), so “residual
$U(1)$” is a statement about the restricted symmetry class, not about
all operators preserving $K$.

### 4. Spinor map norm and dimension counts — VERIFIED (norm only)

For real $f_0,\dots,f_7$ and
$$\psi=(f_0-if_3,\;f_5+if_6,\;f_4-if_7,\;-f_1-if_2),$$
the index pairs $\{0,3\},\{5,6\},\{4,7\},\{1,2\}$ partition
$\{0,\dots,7\}$, so
$$\|\psi\|^2=f_0^2+f_3^2+f_5^2+f_6^2+f_4^2+f_7^2+f_1^2+f_2^2=\|f\|^2.$$
The map is a real-linear isometry $\mathbb R^8\to\mathbb C^4$ with an
explicit inverse (read off real/imaginary parts). Dimensions agree:
$\dim_{\mathbb R}\mathbb R^8=8=\dim_{\mathbb R}\mathbb H^2
=\dim_{\mathbb R}\mathbb C^4$ (4 complex). But dimension equality is
trivial; $\mathbb R^8\cong\mathbb H^2$ as a **module** requires the
specified $\mathbb H$-action, and $\mathbb C^4$ depends on the chosen
$J$. The norm check does **not** prove the map intertwines the cube
operators with Dirac $\gamma$-matrices or sends the model Hamiltonian to
a Dirac Hamiltonian — that needs the explicit matrices and equations of
the form $\Phi\,\gamma^\mu_{\text{cube}}\,\Phi^{-1}=\gamma^\mu_{\text{Dirac}}$
(and $\Phi K\Phi^{-1}=iI_4$ if $K$ is the chosen complex structure).

### 5. Orientation selection $(Je_0)_3=-1$ selects $K$ — CONDITIONAL

$(Je_0)_3=b(Ae_0)_3+c(Ke_0)_3+d(AKe_0)_3$ is a linear equation
$v\cdot(b,c,d)=-1$ on $S^2$. It has a unique solution iff $|v|=1$, namely
$(b,c,d)=-v$; selecting $K$ specifically requires
$v=(0,-1,0)$, i.e. $(Ae_0)_3=(AKe_0)_3=0$ and $(Ke_0)_3=-1$.
This does follow **if** $A,K$ are skew-orthogonal (signed permutations,
as “signed cube” suggests) and $Ke_0=-e_3$: then $Ae_0$ and $AKe_0$ are
both orthogonal to $Ke_0=-e_3$, the equation gives $c=1$, and the sphere
forces $b=d=0$. But $A^2=-I$ alone does not imply orthogonality, and the
matrix entries are not in the post. Verdict: plausible and checkable in
one line from the matrices; **not derivable from the stated relations**.

## II. Not derivable from the post — depends on the undisclosed construction

### 1. Commutant classification $F=aI+bA+cK+dAK$ — NOT SEATED from post

This is the load-bearing claim and it cannot follow from $A,K$’s
relations. Note first a terminology trap: $\mathrm{span}\{I,A,K,AK\}$ is
the algebra **generated by** $A,K$; it is not their commutant (within
that span, only scalars commute with both $A$ and $K$). So the claim must
be that this span is the commutant of something else — presumably the
model Hamiltonian $\mathcal H$ and/or its symmetry generators. That
requires: (a) $A$ and $K$ each commute with $\mathcal H$ (giving
$\supseteq$), and (b) nothing else does (giving $\subseteq$). Part (b) is
a concrete linear-algebra fact about the specific $\mathcal H$: the
commutator map $F\mapsto[F,\mathcal H]$ on $M_8(\mathbb R)$ (64 unknowns)
must have nullity exactly 4 (rank 60). **Falsifier/lift:** publish the
explicit $\mathcal H$ (and $A,K$) matrices; nullity $\ne4$ kills the
classification, nullity $=4$ with $A,K$ commuting seats it completely.

### 2. “All $J$ give equivalent free Dirac dynamics” — CONDITIONAL

If the commutant classification holds, the conjugating unit quaternion
$q$ lies in the commutant, hence commutes with $\mathcal H$, so $J$ and
$qJq^{-1}$ give unitarily intertwined free dynamics with the same
spectrum. That part is sound **given** §II.1. Caveats: $q$ need not
preserve site locality, boundary conditions, or couplings to external
probes/fields; equivalence is for the isolated free system in a fixed
abstract frame, and an orientation reference (the $(Je_0)_3$ condition)
is precisely extra structure that breaks it. Also, whether the dynamics
is **Dirac** dynamics (dispersion $E^2=p^2c^2+m^2c^4$, $\gamma$-matrix
Clifford relations, continuum/large-volume limit) is a property of
$\mathcal H$ not shown in the post.

### 3. “No preferred $J$ under the symmetries” — NOT SEATED from post

This requires the actual symmetry group’s action on $S^2$ to have no
fixed point (transitivity suffices). The relations alone do not imply
it: adjoin any term to $\mathcal H$ that singles out $A$ (or take the
symmetry group trivial) and $A,K$ still satisfy every stated relation
while $A$ is preferred. **Lift:** list the symmetry generators, compute
their induced action on $(b,c,d)$, show transitivity/no invariant point.

### 4. Electron / LFM candidate — UNPROVEN (post itself says “candidate”)

An 8-dimensional internal space with quaternionic structure does not by
itself yield an electron: no momentum/position degrees of freedom,
Lorentz (or emergent Lorentz) covariance, mass, charge, $g$-factor,
stability, or interaction data are exhibited. The image text concedes
the spin axis is “conceptual not yet proven” and finite-orbit and
exchange tests are open — that concession is correctly placed.
**Lift:** dispersion relation and continuum limit, spin-$\tfrac12$
representation of the rotation group acting on physical states, charge
coupling with a measured/derived value, stability of the excitation.

### 5. Electromagnetism from the residual $U(1)$ — UNPROVEN

A global phase circle $\{\cos\theta I+\sin\theta K\}$ is standard
complex-structure bookkeeping; it is not electromagnetism. EM requires
**local** gauging: a connection $A_\mu$, covariant derivative, Maxwell
equations/dynamics, coupling constant, and charge assignments.
None is derived in the post. **Lift:** exhibit the gauged theory and
recover Maxwell dynamics (or a lattice analogue with the right
continuum limit) plus the electron’s charge.

### 6. 360° sign / 720° return; exchange — STANDARD if spin lift exists; OPEN here

$U(2\pi)=-I$, $U(4\pi)=+I$ is the standard spin-$\tfrac12$ fact
($SU(2)\to SO(3)$ double cover). In a discrete signed-cube model it
must be earned: define the rotation action/path on states and show its
lift returns $-I$ after $2\pi$, independent of path choices. A sign
under single-particle rotation still does not prove fermionic exchange
statistics — that needs a two-excitation construction (in relativistic
QFT it follows from locality + Lorentz invariance; in nonrelativistic QM
it is an added postulate). The post marks exchange tests open; correct.
**Falsifier/lift:** explicit rotation sequence composing to $-I$ (not
$+I$) at $2\pi$ and $+I$ at $4\pi$; two-particle exchange operator with
eigenvalue $-1$ on the physical sector.

### 7. Lean verification — SCOPE NOT AUDITABLE from post

A Lean proof certifies the formal statement as encoded, nothing more.
Without the repository one cannot tell whether Lean checked (i) only
the algebra identities of §I (already standard), (ii) the commutant
classification for explicit matrices (the real content), or (iii)
physical identifications smuggled in as definitions. **Lift/audit:**
theorem statements, definitions of $\mathcal H,A,K$, `#print axioms`
(no `sorry`, no extra axioms), and a check that the formal statement
matches the prose claim word for word.

## III. Standard vs. potentially novel

- **Standard textbook:** $\mathrm{Cl}_{0,2}\cong\mathbb H$; $S^2$ of
  imaginary units; $SO(3)$ conjugacy transitivity; $U(1)$ stabilizer;
  $\mathbb C^4$ Dirac spinor dimension; spinor norm; $720^\circ$ return.
  None of this is new, and presenting it as derivation is fine only if
  credited as known structure.
- **Potentially novel, if proved:** the specific signed-cube Hamiltonian
  whose commutant is exactly this $\mathbb H$; the orientation
  selection of $K$ from cube geometry; a finite model passing
  finite-orbit, rotation-lift, and exchange tests; any derivation of
  charge/EM coupling. Novelty lives entirely in the construction and
  the tests the post lists as open — not in the quaternion algebra.

## IV. Bottom line

The algebra on display is correct and standard: two anticommuting
square roots of $-I$ generate $\mathbb H$, its imaginary units form
$S^2$, the spinor map is a norm-preserving identification
$\mathbb R^8\cong\mathbb C^4$, and the residual circle is the usual
$U(1)$ stabilizer. Everything that would make this physics — exact
commutant of a specified Hamiltonian, Dirac dispersion, no-preferred-$J$
under the actual symmetry group, electron identification, EM derivation,
exchange statistics, Lean scope — depends on material not in the post
and is, by the post’s own image text, still open. The single most
decisive lift: publish the explicit $8\times8$ matrices for
$\mathcal H,A,K$; commutant nullity, orientation entries, intertwining,
and symmetry action then become one-page computations that either seat
or kill the claims.
