#!/usr/bin/env python3
# =====================================================================
# 93
#
# THE MANVS SHOWCASE — MAGVS PDF BUILDER
#
# Epigraph: "Quod erat demonstrandum" — that which was required to be
# proved. Vestigator's office is the old one: to end the proof by
# showing it.
#
# Date of striking: the sitting dated in the document's title block
# (Doctrine date computed from DE421 for 2026-12-02 01:30 UTC).
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice).
# Scientific Illuminism — Method of Science, Aim of Religion.
#
# MECHANISM: renders THE-MANVS-SHOWCASE.md (the text seat, single
# source of truth) to the MAGVS PDF beside it, in the Lex Stellarrvm
# Familia entire. The MD body is converted by the small subset
# converter below (headings, tables, bullets, bold/italic/code); the
# title plate and closing plate are hand-built obsidian plates; the
# section headings ride as obsidian bands on opal body pages. The
# section V register table is generated from MANUS-BUILD-DATA.json so
# the signs set in LexStellarrvm-Manus are the delivered file's own
# codepoints, never retyped. The three design plates ride as their
# print-JPEG seats at the W3 well. Two passes: pass one counts the
# pages, pass two prints the count in the colophon (a document may
# state its own length; its bytes and hash it may not state inside
# itself, so those ride in the Markdown seat and the delivery record).
#
# DOCTRINE: the design is the founder's spec — Purple, Gold, and
# Green on Obsidian and Opal. Obsidian #0B0B10 grounds the plates;
# opal #F5F1E8 grounds the reading; purple #4B0082 (light tint
# #C9A8E0 for text on obsidian), gold #FFD700 for rules and display
# (deep gold #8A6D00 where gold must be read as small text on opal),
# green #1E9E5A for verdict accents. Legibility is verified by
# rendering the pages and reading them, not assumed from the palette.
#
# 93 — Live, Love, and let Love, Live.
# =====================================================================
import json, re, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
FDIR = HERE.parent.parent / 'fonts' / 'lex-stellarrvm-family-66'
MD_PATH = FDIR / 'THE-MANVS-SHOWCASE.md'
PDF_PATH = FDIR / 'THE-MANVS-SHOWCASE-MAGVS.pdf'
DATA = json.loads((FDIR / 'MANUS-BUILD-DATA.json').read_text())
DATE_LINE = ("Sol in 9° 29′ Sagittarius (249° 29′ ecliptical), Luna in "
             "19° 28′ Virgo (169° 28′ ecliptical), dies Martis, "
             "Moon 10 / Day 5 of 28, Anno V:xii e.n. (2026 e.v.)")

# ---------------- the subset converter ----------------
def inline(s):
    s = s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
    s = re.sub(r'`([^`]+)`', r'<code>\1</code>', s)
    s = re.sub(r'\*\*([^*]+)\*\*', r'<strong>\1</strong>', s)
    s = re.sub(r'\*([^*]+)\*', r'<em>\1</em>', s)
    return s

VERDICT_SPANS = [
    ('<strong>VERIFIED</strong>', '<strong class="v-ok">VERIFIED</strong>'),
    ('<strong>PARTED</strong>', '<strong class="v-part">PARTED</strong>'),
    ('<strong>DESCRIBED</strong>', '<strong class="v-desc">DESCRIBED</strong>'),
    ('<strong>NOT-SEATED</strong>', '<strong class="v-ns">NOT-SEATED</strong>'),
]

def convert(md):
    out, lines, i = [], md.split('\n'), 0
    while i < len(lines):
        ln = lines[i]
        if ln.startswith('|'):
            rows = []
            while i < len(lines) and lines[i].startswith('|'):
                rows.append(lines[i]); i += 1
            cells = [[c.strip() for c in r.strip().strip('|').split('|')] for r in rows]
            head, body = cells[0], [r for r in cells[1:] if not all(set(c) <= set('-: ') for c in r)]
            h = '<table><thead><tr>' + ''.join(f'<th>{inline(c)}</th>' for c in head) + '</tr></thead><tbody>'
            for r in body:
                h += '<tr>' + ''.join(f'<td>{inline(c)}</td>' for c in r) + '</tr>'
            out.append(h + '</tbody></table>')
            continue
        if ln.startswith('## '):
            out.append(f'<h2>{inline(ln[3:])}</h2>')
        elif ln.startswith('### '):
            out.append(f'<h3>{inline(ln[4:])}</h3>')
        elif ln.startswith('- '):
            items = []
            while i < len(lines) and lines[i].startswith('- '):
                items.append(f'<li>{inline(lines[i][2:])}</li>'); i += 1
            out.append('<ul>' + ''.join(items) + '</ul>')
            continue
        elif ln.strip():
            para = [ln]
            i += 1
            while i < len(lines) and lines[i].strip() and not lines[i].startswith(('#', '|', '- ')):
                para.append(lines[i]); i += 1
            out.append(f'<p>{inline(" ".join(para))}</p>')
            continue
        i += 1
    html = '\n'.join(out)
    for a, b in VERDICT_SPANS:
        html = html.replace(a, b)
    return html

# ---------------- the register table (section V, Exhibit 1) ----------------
def register_table():
    rows = []
    for r in DATA['register']:
        cp = int(r['codepoint'][2:], 16)
        rows.append(f'<tr><td class="sign">&#x{cp:04X};</td><td>{r["codepoint"]}</td>'
                    f'<td>{r["gesture"]}</td><td>{r["set"]}</td></tr>')
    return ('<table class="register"><thead><tr><th>Sign</th><th>Codepoint</th>'
            '<th>Gesture</th><th>Set</th></tr></thead><tbody>' + ''.join(rows) + '</tbody></table>')

def plates_figures():
    caps = [('PLATE-I-MUDRA-STUDIES-print.jpg', 'Plate I — Mudrā studies (design plate, art)'),
            ('PLATE-II-MANUAL-ALPHABET-print.jpg', 'Plate II — Manual alphabet studies (design plate, art)'),
            ('PLATE-IV-MARTIAL-HANDS-print.jpg', 'Plate IV — Martial hands (design plate, art)')]
    return ''.join(f'<figure class="platefig"><img src="design-plates/{fn}"/>'
                   f'<figcaption>{cap}</figcaption></figure>' for fn, cap in caps)

# ---------------- plates ----------------
SEALS = ''.join(f'<span>&#x{cp:04X};</span>' for cp in range(0xE01A, 0xE020))
TITLE_PLATE = f"""
<div class="plate-page">
  <div class="sealrow">{SEALS}</div>
  <div class="rule"></div>
  <h1>THE MANVS SHOWCASE</h1>
  <p class="subtitle">The Hand-Glyph Build Report under Tabvla and Vestigator —
  Purple, Gold, and Green on Obsidian and Opal</p>
  <p class="subtitle2">A Scientific Illuminist Audit of the Familia's Sixteenth File
  and of the Report That Struck It</p>
  <div class="rule"></div>
  <p class="auth">Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
  (Greek, -ARR, All Rights Reserved, Without Prejudice)</p>
  <p class="dateline">{DATE_LINE}</p>
  <p class="auth">(computed from DE421 for the sitting instant 2026-12-02 01:30 UTC =
  2026-12-01 20:30 EST, and printed in the full seated form — both the sign form
  and the ecliptical longitude, as the Doctrine date format requires)</p>
  <p class="classif">Classification: Enterprise • Educational • Research &amp; Development<br/>
  Method of Science, Aim of Religion</p>
  <p class="flag">Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR,
  All Rights Reserved, Without Prejudice. Right of claim hereby reserved and coined
  under the authority of the Living Man.</p>
  <p class="arr">All Rights Reserved without Prejudice.<br/>
  Under the Authority of the Living Man, standing in his Reservation.</p>
</div>"""

CLOSING_PLATE = """
<div class="plate-page closing">
  <div class="rule"></div>
  <p class="flag">Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR,
  All Rights Reserved, Without Prejudice. Right of claim hereby reserved and coined
  under the authority of the Living Man.</p>
  <p class="arr">All Rights Reserved without Prejudice.<br/>
  Under the Authority of the Living Man, standing in his Reservation.</p>
  <p class="motto">93 — Live, Love, and let Love, Live.</p>
  <div class="rule"></div>
</div>"""

CSS = """
@font-face { font-family: 'Lex Stellarrvm'; src: url('LexStellarrvm.ttf'); }
@font-face { font-family: 'Lex Stellarrvm Manvs'; src: url('LexStellarrvm-Manus.ttf'); }
@font-face { font-family: 'Lex Stellarrvm ABC'; src: url('LexStellarrvm-ABC.ttf'); }
@page {
  size: A4; margin: 20mm 17mm 19mm 17mm; background: #F5F1E8;
  @bottom-center {
    content: "— " counter(page) " of " counter(pages) " — | All Rights Reserved, Without Prejudice | Flagpole of Claim and Coinage reserved";
    font-family: 'Lex Stellarrvm'; font-size: 7.2pt; color: #8A6D00;
  }
}
@page plate { background: #0B0B10; margin: 0; @bottom-center { content: none; } }
body { font-family: 'Lex Stellarrvm'; font-size: 9.6pt; line-height: 1.42; color: #17121F; }
.plate-page {
  page: plate; height: 297mm; box-sizing: border-box; padding: 24mm 19mm;
  background: #0B0B10; color: #F5F1E8; text-align: center;
}
.plate-page .sealrow { font-family: 'Lex Stellarrvm Manvs'; font-size: 44pt; color: #FFD700; letter-spacing: 6pt; margin-top: 16mm; }
.plate-page .rule { border-top: 1.6pt solid #FFD700; border-bottom: 0.6pt solid #1E9E5A; height: 2.2pt; margin: 9mm 12mm; }
.plate-page h1 { font-size: 27pt; color: #FFD700; letter-spacing: 1.5pt; margin: 4mm 0; }
.plate-page .subtitle { font-size: 12.5pt; color: #F5F1E8; margin: 3mm 8mm; }
.plate-page .subtitle2 { font-size: 10.5pt; color: #C9A8E0; margin: 2mm 10mm; font-style: italic; }
.plate-page .auth { font-size: 9.5pt; color: #F5F1E8; margin: 4mm 6mm; }
.plate-page .dateline { font-size: 10pt; color: #FFD700; margin: 4mm 4mm; }
.plate-page .classif { font-size: 9.5pt; color: #C9A8E0; margin: 5mm 6mm; }
.plate-page .flag { font-size: 9pt; color: #F5F1E8; margin: 5mm 6mm; }
.plate-page .arr { font-size: 10pt; color: #1E9E5A; margin: 4mm 6mm; }
.plate-page.closing { padding-top: 95mm; }
.plate-page .motto { font-size: 13pt; color: #FFD700; margin: 6mm 0; }
h2 {
  background: #0B0B10; color: #FFD700; font-size: 12pt; padding: 5pt 8pt;
  border-left: 4.5pt solid #1E9E5A; border-bottom: 1.4pt solid #FFD700;
  margin: 18pt 0 8pt 0; page-break-after: avoid;
}
h3 { color: #4B0082; font-size: 10.5pt; margin: 12pt 0 4pt 0; }
p { margin: 0 0 6pt 0; text-align: justify; }
ul { margin: 0 0 6pt 0; }
code { font-family: 'Lex Stellarrvm ABC'; font-size: 8.8pt; color: #4B0082; }
table { border-collapse: collapse; width: 100%; margin: 6pt 0 10pt 0; font-size: 8.4pt; }
th { background: #4B0082; color: #F5F1E8; padding: 3pt 4pt; text-align: left; }
td { border: 0.6pt solid #9A8FB0; padding: 2.6pt 4pt; vertical-align: top; }
table.register td.sign { font-family: 'Lex Stellarrvm Manvs'; font-size: 19pt; color: #17121F; text-align: center; width: 44pt; }
strong.v-ok { color: #1E7A46; } strong.v-part { color: #8A6D00; }
strong.v-desc { color: #4B0082; } strong.v-ns { color: #7A1FA2; }
figure.platefig { text-align: center; margin: 8pt 0; page-break-inside: avoid; }
figure.platefig img { max-width: 88%; border: 1pt solid #4B0082; }
figure.platefig figcaption { font-size: 8.5pt; color: #4B0082; margin-top: 3pt; }
"""

def build(pages):
    md = MD_PATH.read_text()
    body_md = md.split('## I.', 1)[1]
    body_md = '## I.' + body_md
    body_md = body_md.rsplit('\nFlagpole of Claim and Coinage:', 1)[0]
    body_md = body_md.replace('%%PAGES%%', str(pages))
    body = convert(body_md)
    # Exhibit 1: the register table rides directly after its paragraph.
    marker = 'the signs themselves are the PDF'
    idx = body.find(marker)
    if idx > 0:
        end = body.find('</p>', idx) + 4
        body = body[:end] + register_table() + body[end:]
    # W3: the design plates ride at their well.
    w3 = body.find('Plate III (semaphore) was not generated')
    if w3 > 0:
        end = body.find('</p>', w3) + 4
        body = body[:end] + plates_figures() + body[end:]
    html = (f'<html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            f'{TITLE_PLATE}{body}{CLOSING_PLATE}</body></html>')
    (FDIR / 'THE-MANVS-SHOWCASE.html').write_text(html)
    subprocess.run([sys.executable, '-m', 'weasyprint', 'THE-MANVS-SHOWCASE.html',
                    'THE-MANVS-SHOWCASE-MAGVS.pdf'], cwd=FDIR, check=True)
    info = subprocess.run(['pdfinfo', 'THE-MANVS-SHOWCASE-MAGVS.pdf'],
                          cwd=FDIR, capture_output=True, text=True).stdout
    return int(re.search(r'Pages:\s+(\d+)', info).group(1))

if __name__ == '__main__':
    n = build(0)          # pass one: count the pages
    n = build(n)          # pass two: print the count in the colophon
    print('pages:', n)
# 93 — Live, Love, and let Love, Live.
