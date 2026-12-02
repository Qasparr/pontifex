# FOUND EXHIBIT — the Vector Calculus sheet (received 2026-12-02 03:07 EST)

As received: a Facebook share link sent by the founder in chat —
https://www.facebook.com/share/1F26W2xrRG/ — resolving (via
`facebook-cli link-sharing decode-url`) to a public post by the
page **Philosophy Of Physics** (owner_id 61587105251194), posted
2026-12-01 21:51:45 EST:
https://facebook.com/61587105251194/posts/pfbid031W48aYnyU3jRe8hgHobZ1enN96FDb8vZYAVqKV3JWebc3g4PJvyonvNnnesLNXt7l/
(post_id 122144819739236841; photo fbid 122144819709236841;
engagement at read: 27 likes, 2 comments). The page is the maker
of record for the sheet; the share link above is the exhibit's
credit, per the founder's unknown-author ruling (the page name
stands where a personal author would).

The post carries a one-page reference sheet, "Vector Calculus
Identities," over a caption. The caption — clean, and the claim
source of record — reads, in substance: vector calculus is the
working grammar of modern physics; three local operators
describe how fields behave in three dimensions — the gradient
points up the steepest slope of a scalar field, divergence
measures how strongly a vector field radiates from a point, and
curl measures its local rotation. Two zero identities sit at
the center: the curl of any gradient always vanishes, and the
divergence of any curl always vanishes. Because of those two
facts, conservative electric fields can be written as gradients
of a scalar potential, and magnetic fields with no monopoles
can be written as curls of a vector potential. Combine those
operators with the curl-of-curl identity and Maxwell's
equations turn directly into the electromagnetic wave equation.
The sheet is offered as a quick reference for field theory,
fluid dynamics, and electromagnetism.

The sheet itself, as established by two independent reads (the
connector's media OCR and the page fetcher's visual summary,
agreeing on structure): a header band with three operator
figures (Gradient, Divergence, Curl) around a point; a band of
the three core identities (curl of gradient, divergence of
curl, curl-of-curl); a panel CORE OPERATORS (3D) giving Grad,
Div, Curl, and the Laplacian in Cartesian form; a panel PRODUCT
RULES; a panel INTEGRAL THEOREMS — Gradient Theorem (curve),
Stokes Theorem (surface/loop), Divergence Theorem
(volume/surface); and a closing panel WHY THEY POWER PHYSICS,
concluding that all three integral theorems are special cases
of one statement: the boundary of a boundary is zero.

CAPTURE NOTE (marked, not smoothed): this exhibit arrived as a
link; no byte-identical media file was captured, and none was
obtainable by the desk's roads — the connector returns post
data and OCR but no media file, and the photo page serves no
direct file to the desk's fetch. The desk's record of the sheet
rests on the post data returned by the Facebook connector
(metadata, caption, OCR) and the fetcher's visual summary of
the image. The caption text is clean and is treated as read.
The sheet's OCR is **garbled** — Latin formulae mangled into
neighbouring scripts ("민=[0일동" where the gradient's
components stood, "ебиге5" where a curl phrase stood), though
its section titles and several labels survive legibly
("CORE OPERATORS (3D", "INTEGRAL THEOREMS", "PRODUCT RULES",
"Gradient Theorem (curve)", "Stokes Theorem", "Divergence
Theorem (volume surface)", "Laplacian", "special … statement:
boundary … boundary …"). The sheet's formulas are therefore
**not** letter-verified and are **not reconstructed** anywhere
in the audit; every identity the audit judges is stated from
its Wells in canonical form and judged on the house bench.
Where a panel's content cannot be read at the level a verdict
requires — the PRODUCT RULES panel, whose individual rules do
not survive the OCR — the audit seats no verdict and prints
the gap (claim S2, NOT-SEATED).

## THE FROZEN CLAIM REGISTER

Frozen before any verdict, 2026-12-02. Caption claims V0–V9;
sheet claims S1–S4, at the level the two reads establish.

- **V0** — Framing: vector calculus is the working grammar of
  modern physics; three local operators describe how fields
  behave in three dimensions.
- **V1** — The gradient points up the steepest slope of a
  scalar field.
- **V2** — Divergence measures how strongly a vector field
  radiates from a point.
- **V3** — Curl measures a field's local rotation.
- **V4** — The curl of any gradient always vanishes:
  ∇×(∇φ) ≡ 0.
- **V5** — The divergence of any curl always vanishes:
  ∇·(∇×F) ≡ 0.
- **V6** — Because of those two facts, conservative electric
  fields can be written as gradients of a scalar potential.
- **V7** — Magnetic fields with no monopoles can be written
  as curls of a vector potential.
- **V8** — Combine the operators with the curl-of-curl
  identity and Maxwell's equations turn directly into the
  electromagnetic wave equation.
- **V9** — Use claim: the sheet serves as a quick reference
  for field theory, fluid dynamics, and electromagnetism.
- **S1** — The sheet's CORE OPERATORS (3D) panel: Grad, Div,
  Curl, and the Laplacian in Cartesian component form.
- **S2** — The sheet's PRODUCT RULES panel: product rules for
  scalar and vector fields (individual rules not legible in
  the capture; see the capture note).
- **S3** — The sheet's INTEGRAL THEOREMS panel: the Gradient
  Theorem (curve), Stokes' Theorem (surface/loop), and the
  Divergence Theorem (volume/surface).
- **S4** — The sheet's closing unification: all three integral
  theorems are special cases of one principle — the boundary
  of a boundary is zero.

The audit stands at resonantia `docs/THE-VECTOR-CALCULUS-AUDIT.md`;
its instrument is `resonance/studio/vectorcalc.py`, its battery
`tests/test_studio_vectorcalc.py`.
