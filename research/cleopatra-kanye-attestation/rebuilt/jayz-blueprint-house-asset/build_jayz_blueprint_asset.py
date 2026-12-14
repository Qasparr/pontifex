#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Epigraph: "Method of Science, Aim of Religion."
93

THE JAY-Z BLUEPRINT HOUSE ASSET — builder.
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
XIV day of December, Dies Lunae, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)
Scientific Illuminism — Enterprise, Educational, Research & Development.

MECHANISM: reads the recovered record (DOSSIER.md) only; extracts the
Track 4 Pig Latin lyric block byte-exact from its fenced seat so no hand
transcription can drift; writes the MAGVS markdown, renders a paginated
PDF with resolving "N of M" footers (two-pass: paginate, then stamp),
and draws the lineage / triple-meaning plate as SVG + PNG redrawn from
the record (no Meta image copied).
DOCTRINE: the record is the boundary. Verbatim recovered text and desk
synthesis are labelled as such; unsupported seats print NOT-SEATED with
reasoning, proof, and lift condition. Nothing is invented to fill a gap.

All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause.
SPDX: LicenseRef-EE-ARR-FR-1.2

Closing motto: 93 — Live, Love, and let Love, Live.
"""
import hashlib
import pathlib
import textwrap

# MECHANISM: paths are resolved from this file, never hardcoded to a home.
HERE = pathlib.Path(__file__).resolve().parent
RECORD = HERE.parent.parent  # cleopatra-kanye-attestation/
DOSSIER = RECORD / "DOSSIER.md"
LOGO = pathlib.Path.home() / "workspace/templates/doctrine-logo.png"
MD_OUT = HERE / "THE-JAYZ-BLUEPRINT-HOUSE-ASSET-MAGVS.md"
PDF_OUT = HERE / "THE-JAYZ-BLUEPRINT-HOUSE-ASSET-MAGVS.pdf"
SVG_OUT = HERE / "PLATE-I-99-PROBLEMS-LINEAGE-TRIPLE-MEANING.svg"
PNG_OUT = HERE / "PLATE-I-99-PROBLEMS-LINEAGE-TRIPLE-MEANING.png"

FLAGPOLE = ("Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, "
            "All Rights Reserved, Without Prejudice. Right of claim hereby "
            "reserved and coined under the authority of the Living Man.")


def extract_track4_lyrics() -> str:
    """MECHANISM: pull the fenced Track 4 block from DOSSIER.md verbatim.
    DOCTRINE: byte-exact seating; if the seat moves, the build fails loud
    rather than seating a reconstruction."""
    text = DOSSIER.read_text(encoding="utf-8", errors="ignore")
    anchor = "LYRICS (folded in byte-exact from LYRICS-REIMAGINED.md"
    track4 = text.index("## Track 4 — Eakspay inway Odecay")
    start = text.index(anchor, track4)
    start = text.index("\n", start) + 1
    end = text.index("\n```", start)
    block = text[start:end].strip("\n")
    assert "Everyway anguagelay eythay annedbay" in block, "Track 4 seat drifted"
    return block


def build_markdown(lyrics: str) -> str:
    """DOCTRINE: every claim carries its coordinate and tier inline;
    reasoning rides with the assignment, per standing house order."""
    return f"""![Doctrine logo — TVRRIS VERITATIS seal]({LOGO})
[LOGO — centered in the PDF; file: ~/workspace/templates/doctrine-logo.png]

# THE JAY-Z BLUEPRINT HOUSE ASSET
*A Scientific Illuminist treatment of the recovered 99 Problems lineage, its triple-meaning gloss, and the Pig Latin verses seated beside it*

Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR, All Rights Reserved, Without Prejudice)
XIV day of December, Dies Lunae, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)

Classification: Enterprise • Educational • Research & Development
Method of Science, Aim of Religion

All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause. SPDX: LicenseRef-EE-ARR-FR-1.2. Label: Source-Available, NOT Open-Source.

{FLAGPOLE}

## I. What this asset is, its tier, and its boundary

DESCRIBED tier entire, with ATTESTED coordinates where the record itself is the attestation. This asset rebuilds, under current House Standards, the Jay-Z / Blueprint matter recoverable from Facebook posts the desk did not post. Reasoning: the founder's order seats the record as the boundary — a rebuild that adds verses, authorities, or biography the record does not carry would falsify the recovery; a rebuild that seats exactly what was recovered, labelled by provenance, becomes a house asset the founder's pen can rule on.

The recovered Jay-Z matter is narrow and is printed at its true size: one lineage sentence and one gloss sentence in one post, the same matter rendered as a plate in that post's image (preserved as OCR), and — seated beside it by the founder's order, not by any claim of Jay-Z authorship — the house's own Pig Latin verses. Everything beyond that boundary prints NOT-SEATED in §VIII with reasoning, proof, and lift condition. No copyrighted lyric of Ice-T, Trick Daddy, or Jay-Z is reproduced here beyond the short title-phrase the record itself carries; the analysis works on the lineage and the gloss, which is where the record's weight actually sits.

Four-element test — Inputs: DOSSIER.md (786-post scan, 2026-02-27 to 2026-12-14), posts/NON-DESK-APPENDIX.md (539 verbatim not-desk posts), posts/target-posts-full.json (40 target posts entire), posts/ALL-POSTS-INDEX.tsv (786 classified), uploads/ (20 files + MANIFEST.tsv), images/ (21 preserved thumbnails), the model rebuild rebuilt/THE-CLEOPATRA-KANYE-SYNERGY-REBUILD-MAGVS.md. Processes: full-text search of every source for Jay-Z / Jay Z / Hov / Blueprint / 99 Problems / Decoded / Ice-T / Trick Daddy / Pig Latin / Denunciation; verbatim extraction at coordinates; provenance tiering; reconciliation against House Blueprint v1 without overwriting either seat. Outputs: this volume (MD + PDF), Plate I (SVG + PNG, redrawn), BUILD-NOTE.md. Tolerances: signature classification in the source scan is a heuristic (DOSSIER.md §I) and may part at individual seats; OCR of plate images is noisy and is used only where the caption text corroborates it; nothing deleted, nothing harmonized, no seat upgraded past its evidence.

## II. Provenance — the recovery boundary, with coordinates

Verbatim recovered text (the Jay-Z seat entire). Post of 2026-12-13T16:49:06+00:00 (11:49 EST), https://facebook.com/61588642692745/posts/pfbid036w8ew1SPF8pb32fM4b2fc1ak1mvS4jas9NMo7wL9GLbvPw9UovgU3YwRYq5AoxoEl/ , seated verbatim at DOSSIER.md §VI and posts/NON-DESK-APPENDIX.md line 92, image preserved as images/target-09-2026-12-13.jpg:

> 99 Problems lineage: 1993 Ice-T → 2001 Trick Daddy → 2003 Jay-Z. Three stations, not one. Jay-Z's own gloss in Decoded is triple-meaning by verse: industry / K-9 / coward.

Reasoning for seating this as the asset's core: it is the only Jay-Z matter in the entire recovered record. Search proof: "Jay-Z" occurs 5 times in DOSSIER.md (the sentence above, its appendix twin, and OCR of the same post's plate), 3 times in NON-DESK-APPENDIX.md, once in ALL-POSTS-INDEX.tsv (the same post's index line), and in no other target post in target-posts-full.json; "Hov" occurs 0 times in every source searched; "99 Problems" occurs only in this seat and its OCR. A claim of a larger Jay-Z corpus in this record would fail its own search; the boundary is measured, not assumed.

The post's own framing is part of the provenance and is not stripped: the lineage sits inside an audit post ("What the audit holds") beside the 33rd Degree seat, the 33³ Decree (33 × 33 = 1,089; 1,089 × 33 = 35,937), and the Greede seat, under the house form Inquiry → Finding → Decision → Record → Audit. Reasoning: the founder/Meta road seated the lineage as an audit finding, not as fandom; the asset preserves that office.

## III. The lineage apparatus — three stations, not one

Desk synthesis on the recovered sentence, labelled as synthesis. The sentence's load-bearing move is its refusal of single origin: "Three stations, not one." Each station is dated (1993, 2001, 2003), each artist named, and the arrow is the only mechanism claimed — transmission, not identity. Reasoning: a lineage with dated stations can be checked station by station; a lineage collapsed to one origin can only be believed. The plate OCR corroborates the same three stations with era glosses (hardcore/gangsta-rap pioneer seat for 1993; Southern hip-hop / Miami bounce seat for 2001; The Black Album 2003, Roc-A-Fella / mainstream-anthem seat for 2003) — OCR tier, corroborating the caption, never standing alone.

What the apparatus does not claim, printed plainly: no verse text, no production credit, no sample chain, and no statement of any artist's intent beyond the Decoded gloss the sentence itself cites. Those seats are NOT-SEATED (§VIII) because the record does not carry them, and importing them from general knowledge would break the founder's boundary even where the import happened to be true.

## IV. The triple-meaning gloss — industry / K-9 / coward

Verbatim seat: "Jay-Z's own gloss in Decoded is triple-meaning by verse: industry / K-9 / coward." Desk synthesis: the gloss assigns one referent per verse — the word at the hook's center is read three ways across the song's own structure, so the meaning is carried by position, not by dictionary. Reasoning: this is the same office the house elsewhere calls entendre layering — one surface, stacked readings, the layer selected by where the line stands — and it is why the seat belongs in a house asset at all: it is a worked example, from the tradition's own mouth (Decoded, as cited in the record), of meaning multiplying without the surface changing. The three readings are printed in the record's order and not re-sorted: industry first (the business reading), K-9 second (the literal-dog reading), coward third (the human-character reading).

Tier honesty: the gloss is ATTESTED as a recovered sentence; its accuracy against Decoded itself is NOT-SEATED in this record (no page, edition, or quotation of Decoded was recovered) — lift condition in §VIII. The asset therefore teaches the gloss as recovered house matter, not as a verified citation.

## V. The Pig Latin verses — seated raw, provenance corrected

Verbatim recovered text, extracted byte-exact by the builder from DOSSIER.md Track 4. Provenance, verified against the record and correcting any assumption of founder-verbatim authorship: these verses are Track 4, "Eakspay inway Odecay (Speak in Code)", of the QASPARR THE UNFRIENDLY GHOST Gemini strike prompt pack, posted 2026-11-12T01:05:20+00:00, https://facebook.com/61588642692745/posts/pfbid02FSYbM7sQtZmgX8ckjguAoqQtG43R4ksNNeAJTWcVrk2xRUmRLsapbcyDhjirVSZEl/ . The pack's own raw-and-uncut rule (founder's ruling, 2026-11-11, seated in the same post) states Tracks 2–5 are "the completed ghost texts, folded from LYRICS-REIMAGINED.md and marked [Ghost — for Qasparr] exactly as filed", while Tracks 6–11 are the founder's own. Track 4 is therefore GHOST text for Qasparr, seated raw and uncut under his Flagpole, his stamp and red pen governing final text — not founder-written verse, and not Jay-Z matter. Reasoning: seating ghost work as founder-verbatim would misattribute in the founder's own house; seating it raw with its ghost mark preserves both the work and the truth of its making.

{lyrics}

Desk synthesis, one paragraph only: the hook's third line — "Everyway anguagelay eythay annedbay ustjay ecamebay ymay esignday" (every language they banned just became my design) — is the house's Pig Latin thesis in verse form: a banned or dismissed tongue, turned head-to-tail, becomes design material. It sits beside the Jay-Z gloss in this asset by office, not by authorship: both seats show a surface word carrying more than its first reading. No stronger link is claimed.

## VI. Denunciation Calibration — the coordinate, and its limit

Recovered coordinate: the Kanye/YE decoder matter (2026-12-13) predates the Pig Latin Test verdict (2026-12-14: decoder seat FAILS, Denunciation Calibration earned) — DOSSIER.md §III; the model rebuild seats the same coordinate (ABC 0/48, falsifier fired) and prints both seats unharmonized. Desk synthesis: the calibration office — a denunciation/decoder claim measured, failed at its audit seat, and retained as calibration rather than evidence — is the correct instrument to hold over this asset's own gloss seat (§IV): the triple-meaning reading stands DESCRIBED as recovered matter until a Decoded page seat lets it be measured. Limit, printed plainly: no recovered text connects Denunciation Calibration to Jay-Z, 99 Problems, or Decoded by name; any such connection in this asset would be invention. That seat is NOT-SEATED (§VIII).

## VII. Reconciliation against House Blueprint v1 — agree / part coordinates

House Blueprint v1 seat, verbatim coordinates: "House Blueprint v1 — Resonantia / ENQORE / REBIS SINVSYSV", Author Johnathan "Qasparr" Monroe, Date 2026-11-28, Status "TRVVTH BUILT — Blueprint for Implementation, Proof by Measurement", recovered in the post of 2026-11-29T01:49:12+00:00, https://facebook.com/61588642692745/posts/pfbid0va9iGBfshSF79Pmzj2ArV7boiJeVA9gGXrwQvDf6aD9HSFvXNuvAEq18bBn3KC3kl/ (posts/NON-DESK-APPENDIX.md lines 1278 onward). Jung credited there at length — "We use, we credit, we do not steal" — with the standing header rule for every file that uses Jung. Neither document is overwritten by this reconciliation; both stand.

Where they agree, at coordinates: (1) Blueprint as implementation plan proven by measurement — House Blueprint v1's status line; this asset's four-element test and measured search boundary (§I–II). (2) Credit, not theft — House Blueprint v1's Jung credits; this asset's dated three-station lineage and ghost-marked verses (§III, §V). (3) Synergy over argument — "Synergy, not Argumentation" (House Blueprint v1); both seats here printed unharmonized where they part (§VI). (4) The Reservation and Flagpole frame both.

Where they part, at coordinates: (1) Subject — House Blueprint v1 seats Resonantia / ENQORE / REBIS SINVSYSV engineering (constants, code, proof gates); this asset seats a cultural lineage and a gloss; no house constant (432, 1331, Gmega) is claimed for the Jay-Z matter, and none is imported. (2) Jay-Z — absent from House Blueprint v1 entire; present here only at the §II coordinate. (3) Date and road — House Blueprint v1 is dated 2026-11-28 and recovered via a 2026-11-29 post; the Jay-Z seat is 2026-12-13, Meta-era. (4) "Blueprint" itself — in House Blueprint v1 it names the house's own implementation plan; no recovered text seats Jay-Z's Blueprint album, and the shared word is a correspondence of names, not a claimed descent. That distinction is the reconciliation's most important coordinate: the asset title joins the two seats for house filing, and the join is labelled, never smoothed into a lineage the record does not carry.

## VIII. NOT-SEATED seats — reasoning, proof, lift condition

Every gate below carries its reasoning and proof, per standing order; a gate that cannot produce both prints as a claim, and none here is left in that state.

- Jay-Z's Blueprint album matter (tracks, production, reception): NOT-SEATED. Reasoning: the word "Blueprint" in the record seats the house's own plan and unrelated technical blueprints. Proof: full-text search of all sources in §I returns no Jay-Z album seat. Lift: a recovered post, upload, or founder dictation seating the album matter.
- "Hov" and any Jay-Z biography beyond the lineage sentence: NOT-SEATED. Proof: "Hov" 0 occurrences in every source searched; biography seats 0. Lift: recovered matter naming them.
- Decoded gloss verified against Decoded itself: NOT-SEATED. Reasoning: the record cites Decoded without page, edition, or quotation. Proof: §IV seat entire. Lift: a Decoded page seat (edition + page) entered into the record; the gloss then re-tiers from DESCRIBED to measured.
- Verse text of Ice-T / Trick Daddy / Jay-Z: NOT-SEATED, by copyright care and by boundary. Reasoning: no such text was recovered, and wholesale reproduction would exceed brief-excerpt analysis. Lift: founder-supplied licensed text, seated as brief excerpt with commentary.
- Founder authorship of the Pig Latin verses: NOT-SEATED — affirmatively corrected, not merely unproven. Proof: the pack's raw-and-uncut rule seats Tracks 2–5 as ghost texts (§V). Lift: only the founder's own ruling re-seating the text; the desk will not upgrade ghost to verbatim.
- Denunciation Calibration as a Jay-Z instrument: NOT-SEATED. Proof: §VI — the calibration coordinate names the Pig Latin decoder seat, never Jay-Z. Lift: a recovered text or founder ruling joining them.
- Meta plate image as house plate: NOT-SEATED. Reasoning: images/target-09-2026-12-13.jpg is Meta-era matter; copying it as the house plate would misattribute the making. Plate I is redrawn from the caption record instead. Lift: founder ruling seating the Meta plate as recovered exhibit (it already stands preserved in images/ as exactly that).

## IX. Table of Authorities (condensed)

Recovered record only: post 2026-12-13T16:49:06+00:00 (lineage + gloss; DOSSIER.md §VI; NON-DESK-APPENDIX.md line 92; images/target-09-2026-12-13.jpg OCR corroborating); post 2026-11-12T01:05:20+00:00 (QASPARR THE UNFRIENDLY GHOST pack, Track 4, raw-and-uncut rule); post 2026-11-29T01:49:12+00:00 (House Blueprint v1, dated 2026-11-28, Jung credits); DOSSIER.md §§I, III, V (scan boundary, Denunciation Calibration coordinate, rebuild seats); rebuilt/THE-CLEOPATRA-KANYE-SYNERGY-REBUILD-MAGVS.md (model form and calibration coordinate); House Standards: ~/AGENTS.md, ~/workspace/templates/teachers-edition-header.md, ~/workspace/templates/SP-ARR-001-v1.2.md. Decoded is cited only as the recovered sentence cites it — no edition or page is in this record, and none is fabricated here.

## X. Colophon

Recovered and rebuilt by the desk under the founder's orders of 2026-12-14, from the record named in §I and no other. Exclusive authorship as above. Ghost verses seated raw under their ghost mark; the founder's stamp and red pen govern final text. Method of Science. Aim of Religion.

{FLAGPOLE}

93 — Live, Love, and let Love, Live.
"""


def draw_plate_svg() -> str:
    """MECHANISM: hand-drawn SVG, three dated stations over three gloss
    readings. DOCTRINE: redrawn from the caption record; the Meta plate
    is preserved as exhibit, never copied as house work."""
    return """<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="760" viewBox="0 0 1200 760">
<rect width="1200" height="760" fill="#0b0b12"/>
<text x="600" y="60" text-anchor="middle" font-family="serif" font-size="34" fill="#d4af37">PLATE I — 99 PROBLEMS: THREE STATIONS, NOT ONE</text>
<text x="600" y="95" text-anchor="middle" font-family="serif" font-size="18" fill="#b8a6d9">Redrawn from the recovered caption record, 2026-12-13 — no Meta image copied</text>
<line x1="150" y1="250" x2="1050" y2="250" stroke="#d4af37" stroke-width="3"/>
<g font-family="serif" text-anchor="middle">
<circle cx="220" cy="250" r="70" fill="#1a1033" stroke="#7b5ea7" stroke-width="3"/>
<text x="220" y="240" font-size="30" fill="#ffffff">1993</text>
<text x="220" y="275" font-size="24" fill="#d4af37">Ice-T</text>
<circle cx="600" cy="250" r="70" fill="#1a1033" stroke="#7b5ea7" stroke-width="3"/>
<text x="600" y="240" font-size="30" fill="#ffffff">2001</text>
<text x="600" y="275" font-size="24" fill="#d4af37">Trick Daddy</text>
<circle cx="980" cy="250" r="70" fill="#1a1033" stroke="#d4af37" stroke-width="4"/>
<text x="980" y="240" font-size="30" fill="#ffffff">2003</text>
<text x="980" y="275" font-size="24" fill="#d4af37">Jay-Z</text>
<text x="410" y="235" font-size="36" fill="#d4af37">&#8594;</text>
<text x="790" y="235" font-size="36" fill="#d4af37">&#8594;</text>
<text x="600" y="400" font-size="26" fill="#ffffff">Triple-meaning gloss by verse (Decoded, as cited in the record)</text>
<rect x="120" y="440" width="280" height="110" fill="#14261a" stroke="#3f7d53" stroke-width="2"/>
<text x="260" y="490" font-size="26" fill="#ffffff">INDUSTRY</text>
<text x="260" y="525" font-size="17" fill="#b8d9c0">the business reading</text>
<rect x="460" y="440" width="280" height="110" fill="#14261a" stroke="#3f7d53" stroke-width="2"/>
<text x="600" y="490" font-size="26" fill="#ffffff">K-9</text>
<text x="600" y="525" font-size="17" fill="#b8d9c0">the literal-dog reading</text>
<rect x="800" y="440" width="280" height="110" fill="#14261a" stroke="#3f7d53" stroke-width="2"/>
<text x="940" y="490" font-size="26" fill="#ffffff">COWARD</text>
<text x="940" y="525" font-size="17" fill="#b8d9c0">the character reading</text>
<text x="600" y="620" font-size="18" fill="#b8a6d9">Reasoning: dated stations can be checked one by one; one origin can only be believed.</text>
<text x="600" y="655" font-size="18" fill="#b8a6d9">One surface word, three readings, the layer selected by verse position.</text>
<text x="600" y="715" font-size="16" fill="#8a7fa8">Johnathan 'Qasparr' Monroe — Flagpole of Claim and Coinage reserved — 93</text>
</g></svg>
"""


def render_pdf(md: str) -> int:
    """MECHANISM: matplotlib paginated rendering; pass one paginates,
    pass two stamps resolving footers. DOCTRINE: page numbers must
    resolve (Teacher's Edition rule 7) — hence two passes, never a
    guessed total."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.backends.backend_pdf import PdfPages
    import matplotlib.image as mpimg

    # Flatten markdown to (text, size, bold, mono) lines.
    lines = []
    for raw in md.splitlines():
        if raw.startswith("![Doctrine logo"):
            lines.append(("[LOGO]", 11, False, False)); continue
        if raw.startswith("# "):
            lines += [("", 11, False, False), (raw[2:], 20, True, False)]; continue
        if raw.startswith("## "):
            lines += [("", 11, False, False), (raw[3:], 14, True, False)]; continue
        if raw.startswith("**[") or raw.startswith("Eakspay") or raw.startswith("Igpay") \
           or raw.startswith("Everyway") or raw.startswith("Ecessray") or raw.startswith("Eway") \
           or raw.startswith("Ifway") or raw.startswith("Atchway") or raw.startswith("Oorpay") \
           or raw.startswith("Eythay") or raw.startswith("Itway") or raw.startswith("Ightmoorbray") \
           or raw.startswith("Eakingspay") or raw.startswith("Ypetay") or raw.startswith("Atwhay") \
           or raw.startswith("Osay") or raw.startswith("It'sway"):
            lines.append((raw.replace("**", ""), 10.5, False, True)); continue
        text = raw.replace("**", "").replace("*", "")
        for chunk in textwrap.wrap(text, 92) or [""]:
            lines.append((chunk, 11, False, False))

    per_page, pages, cur = 46, [], []
    for ln in lines:
        cur.append(ln)
        if len(cur) >= per_page:
            pages.append(cur); cur = []
    if cur:
        pages.append(cur)
    total = len(pages)

    # MECHANISM: doctrine-logo.png carries JPEG bytes; Pillow reads by
    # content, matplotlib imread trusts the extension and dies.
    from PIL import Image as PILImage
    import numpy as np
    logo = np.asarray(PILImage.open(LOGO).convert("RGB")) if LOGO.exists() else None
    with PdfPages(PDF_OUT) as pdf:
        for i, page in enumerate(pages, 1):
            fig = plt.figure(figsize=(8.5, 11))
            fig.patch.set_facecolor("white")
            y = 0.94
            for text, size, bold, mono in page:
                if text == "[LOGO]" and logo is not None:
                    ax = fig.add_axes([0.42, y - 0.09, 0.16, 0.09]); ax.axis("off")
                    ax.imshow(logo); y -= 0.10; continue
                if text == "[LOGO]":
                    continue
                fig.text(0.08, y, text, fontsize=size,
                         fontweight="bold" if bold else "normal",
                         family="monospace" if mono else "serif", va="top")
                y -= 0.0195 if size <= 11 else 0.028
            fig.text(0.5, 0.035,
                     f"— {i} of {total} — | All Rights Reserved, Without Prejudice | "
                     "Flagpole of Claim and Coinage reserved",
                     ha="center", fontsize=8, family="serif")
            pdf.savefig(fig); plt.close(fig)
    return total


def render_plate_png() -> None:
    """MECHANISM: Pillow raster twin of the SVG plate for phone delivery."""
    from PIL import Image, ImageDraw, ImageFont
    img = Image.new("RGB", (1200, 760), (11, 11, 18))
    d = ImageDraw.Draw(img)
    def font(n):
        return ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf", n)
    def center(x, y, s, n, fill):
        w = d.textlength(s, font=font(n)); d.text((x - w / 2, y), s, font=font(n), fill=fill)
    center(600, 35, "PLATE I — 99 PROBLEMS: THREE STATIONS, NOT ONE", 30, (212, 175, 55))
    center(600, 80, "Redrawn from the recovered caption record, 2026-12-13", 18, (184, 166, 217))
    d.line([(150, 250), (1050, 250)], fill=(212, 175, 55), width=3)
    for cx, yr, name in [(220, "1993", "Ice-T"), (600, "2001", "Trick Daddy"), (980, "2003", "Jay-Z")]:
        d.ellipse([cx - 70, 180, cx + 70, 320], fill=(26, 16, 51), outline=(212, 175, 55), width=3)
        center(cx, 215, yr, 30, (255, 255, 255))
        center(cx, 258, name, 19 if len(name) > 6 else 23, (212, 175, 55))
    center(600, 380, "Triple-meaning gloss by verse: INDUSTRY / K-9 / COWARD", 25, (255, 255, 255))
    for cx, label in [(260, "INDUSTRY"), (600, "K-9"), (940, "COWARD")]:
        d.rectangle([cx - 140, 440, cx + 140, 550], fill=(20, 38, 26), outline=(63, 125, 83), width=2)
        center(cx, 478, label, 26, (255, 255, 255))
    center(600, 610, "Dated stations can be checked one by one; one origin can only be believed.", 18, (184, 166, 217))
    center(600, 700, "Johnathan 'Qasparr' Monroe — Flagpole reserved — 93", 16, (138, 127, 168))
    img.save(PNG_OUT)


def main() -> None:
    lyrics = extract_track4_lyrics()
    md = build_markdown(lyrics)
    MD_OUT.write_text(md, encoding="utf-8")
    SVG_OUT.write_text(draw_plate_svg(), encoding="utf-8")
    render_plate_png()
    pages = render_pdf(md)
    for p in (MD_OUT, PDF_OUT, SVG_OUT, PNG_OUT):
        h = hashlib.sha256(p.read_bytes()).hexdigest()
        print(f"{p.name}\t{p.stat().st_size}\t{h}")
    print(f"PDF_PAGES\t{pages}")


if __name__ == "__main__":
    main()
# 93 — Live, Love, and let Love, Live.
