#!/usr/bin/env python3
# =============================================================================
# build_scan_pdf.py — strike THE-66-SEAM-SCAN-MAGVS.pdf from the .md.
# The Familia entire: every script rides its own member face, chosen
# by a cmap router (no silent glyph drops — the audit prints any
# character no face holds). Devanagari rides the host's Noto Sans
# Devanagari, printed as a routing in the colophon.
#
# 93. Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice). Scientific
# Illuminism. 93 — Live, Love, and let Love, Live.
# =============================================================================
import os, re, sys
sys.path.insert(0, os.path.expanduser('~/.local/lib/python3.13/site-packages'))
from fpdf import FPDF
from fpdf.enums import XPos, YPos
from fontTools.ttLib import TTFont

HERE = os.path.dirname(os.path.abspath(__file__))
FD = os.path.expanduser('~/workspace/pontifex/fonts/lex-stellarrvm-family-66')
SRC = os.path.join(FD, 'THE-66-SEAM-SCAN.md')
OUT = os.path.join(FD, 'THE-66-SEAM-SCAN-MAGVS.pdf')
LOGO = os.path.expanduser('~/workspace/templates/doctrine-logo.png')
MARGIN, PAGE_W = 18.0, 210.0
TEXT_W = PAGE_W - 2 * MARGIN
INK, PURPLE, MUTED, RULE = (30, 25, 45), (75, 0, 130), (110, 100, 130), (150, 130, 200)

FACES = {
    'lex': 'LexStellarrvm.ttf', 'abc': 'LexStellarrvm-ABC.ttf',
    'script': 'LexStellarrvm-Script.ttf', 'grk': 'LexStellarrvm-Greek.ttf',
    'heb': 'LexStellarrvm-Hebrew.ttf', 'ara': 'LexStellarrvm-Arabic.ttf',
    'arm': 'LexStellarrvm-Armenian.ttf', 'cop': 'LexStellarrvm-Coptic.ttf',
    'geo': 'LexStellarrvm-Georgian.ttf', 'cyr': 'LexStellarrvm-Cyrillic.ttf',
    'gla': 'LexStellarrvm-Glagolitic.ttf', 'gez': 'LexStellarrvm-Geez.ttf',
    'jpn': 'LexStellarrvm-Japanese.ttf', 'kor': 'LexStellarrvm-Korean.ttf',
}
DEVA = '/usr/share/fonts/truetype/noto/NotoSansDevanagari-Regular.ttf'
NOTO = '/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf'
SYR = '/usr/share/fonts/truetype/noto/NotoSansSyriac-Regular.ttf'
CMAPS = {}
for name, fn in FACES.items():
    CMAPS[name] = set(TTFont(os.path.join(FD, fn)).getBestCmap().keys())
CMAPS['deva'] = set(TTFont(DEVA).getBestCmap().keys())
CMAPS['noto'] = set(TTFont(NOTO).getBestCmap().keys())
CMAPS['syr'] = set(TTFont(SYR).getBestCmap().keys())

BLOCKS = [(0x0370, 0x03FF, 'grk'), (0x1F00, 0x1FFF, 'grk'),
          (0x0590, 0x05FF, 'heb'), (0x0700, 0x074F, 'syr'),
          (0x0600, 0x06FF, 'ara'),
          (0x0750, 0x077F, 'ara'), (0x0530, 0x058F, 'arm'),
          (0x2C80, 0x2CFF, 'cop'), (0x03E2, 0x03EF, 'cop'),
          (0x10A0, 0x10FF, 'geo'), (0x0400, 0x04FF, 'cyr'),
          (0x0500, 0x052F, 'cyr'), (0x2C00, 0x2C5F, 'gla'),
          (0x1200, 0x137F, 'gez'), (0x3040, 0x30FF, 'jpn'),
          (0x4E00, 0x9FFF, 'jpn'), (0xAC00, 0xD7AF, 'kor'),
          (0x1100, 0x11FF, 'kor'), (0x0900, 0x097F, 'deva'),
          (0x2100, 0x214F, 'script'), (0x1D400, 0x1D7FF, 'script')]
ORDER = ['script', 'jpn', 'kor', 'grk', 'heb', 'syr', 'ara', 'arm', 'cop',
         'geo', 'cyr', 'gla', 'gez', 'deva', 'noto', 'lex']
UNHELD = set()

def font_for(ch):
    cp = ord(ch)
    for lo, hi, fam in BLOCKS:
        if lo <= cp <= hi and cp in CMAPS[fam]:
            return fam
    for fam in ORDER:
        if cp in CMAPS[fam]:
            return fam
    UNHELD.add(ch)
    return 'lex'

def runs(text):
    out = []
    for ch in text:
        f = font_for(ch)
        if ch in UNHELD:
            # held by no face: carried by coordinate, marked in the
            # open (the colophon prints this rule) — never dropped
            seg = '〔%04X〕' % ord(ch)
            if out and out[-1][0] == 'lex':
                out[-1][1] += seg
            else:
                out.append(['lex', seg])
            continue
        if out and out[-1][0] == f:
            out[-1][1] += ch
        else:
            out.append([f, ch])
    return out

class Audit(FPDF):
    def footer(self):
        self.set_y(-13)
        self.set_font('lex', '', 7.5)
        self.set_text_color(*MUTED)
        self.cell(0, 6, '— %d of {nb} — | All Rights Reserved, Without '
                  'Prejudice | Flagpole of Claim and Coinage reserved'
                  % self.page_no(), align='C')

def write_runs(pdf, text, lh):
    fam0, size0 = pdf.font_family, pdf.font_size_pt
    for fam, seg in runs(text):
        if not seg:
            continue
        pdf.set_font(fam, '', size0)
        pdf.write(lh, seg)
    pdf.set_font(fam0, '', size0)

def spans(text):
    out, pos = [], 0
    for m in re.finditer(r'\*\*(.+?)\*\*|`(.+?)`|\*(.+?)\*', text):
        if m.start() > pos:
            out.append(('plain', text[pos:m.start()]))
        if m.group(1) is not None:
            out.append(('bold', m.group(1)))
        elif m.group(2) is not None:
            out.append(('code', m.group(2)))
        else:
            out.append(('italic', m.group(3)))
        pos = m.end()
    if pos < len(text):
        out.append(('plain', text[pos:]))
    return out

def para(pdf, text, size=10.5, lh=5.6, indent=0.0):
    pdf.set_x(MARGIN + indent)
    pdf.set_font('lex', '', size)
    first = True
    for kind, seg in spans(text):
        pdf.set_text_color(*(PURPLE if kind == 'bold' else
                             (90, 40, 130) if kind == 'code' else
                             MUTED if kind == 'italic' else INK))
        if first and indent:
            pdf.set_x(MARGIN + indent)
        write_runs(pdf, seg, lh)
        first = False
    pdf.set_text_color(*INK)
    pdf.ln(lh + 1.6)

def heading(pdf, text, level):
    if level == 2:
        pdf.ln(4)
        pdf.set_font('lex', '', 15)
        pdf.set_text_color(*PURPLE)
        pdf.multi_cell(0, 7.5, text, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        pdf.set_draw_color(*RULE)
        pdf.set_line_width(0.5)
        y = pdf.get_y() + 0.8
        pdf.line(MARGIN, y, PAGE_W - MARGIN, y)
        pdf.ln(3.4)
    else:
        pdf.ln(2.5)
        pdf.set_font('lex', '', 12)
        pdf.set_text_color(*PURPLE)
        pdf.multi_cell(0, 6.5, text, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        pdf.ln(1.2)
    pdf.set_text_color(*INK)

def table(pdf, rows):
    head = [c.strip() for c in rows[0]]
    n = len(head)
    weights = []
    for ci in range(n):
        weights.append(min(64, max(6, max(len(r[ci]) for r in rows))))
    tot = sum(weights)
    widths = [max(11.0, TEXT_W * x / tot) for x in weights]
    scale = TEXT_W / sum(widths)
    widths = [x * scale for x in widths]
    pdf.set_font('lex', '', 8.4)
    for ri, row in enumerate(rows):
        lines_max, cell_lines = 1, []
        for ci, cell in enumerate(row):
            txt = re.sub(r'[*`]', '', cell.strip())
            got = pdf.multi_cell(widths[ci] - 1.5, 4.3, txt,
                                 dry_run=True, output='LINES')
            cell_lines.append((txt, got))
            lines_max = max(lines_max, len(got))
        rh = lines_max * 4.3 + 1.6
        if pdf.get_y() + rh > 297 - 20:
            pdf.add_page()
        x, y0 = MARGIN, pdf.get_y()
        for ci, (txt, got) in enumerate(cell_lines):
            pdf.set_text_color(*(PURPLE if ri == 0 else INK))
            for li, line_txt in enumerate(got):
                cx, cy = x, y0 + li * 4.3 + 4.0
                for fam, seg in runs(line_txt):
                    pdf.set_font(fam, '', 8.4)
                    pdf.text(cx, cy, seg)
                    cx += pdf.get_string_width(seg)
            x += widths[ci]
        pdf.set_xy(MARGIN, y0 + rh)
        pdf.set_draw_color(200, 190, 220)
        pdf.set_line_width(0.2)
        pdf.line(MARGIN, y0 + rh - 0.8, PAGE_W - MARGIN, y0 + rh - 0.8)
    pdf.ln(2.5)

def main():
    lines = open(SRC, encoding='utf-8').read().splitlines()
    pdf = Audit('P', 'mm', 'A4')
    pdf.set_margins(MARGIN, 16, MARGIN)
    pdf.set_auto_page_break(True, 20)
    pdf.alias_nb_pages()
    for name, fn in FACES.items():
        pdf.add_font(name, '', os.path.join(FD, fn))
    pdf.add_font('deva', '', DEVA)
    pdf.add_font('noto', '', NOTO)
    pdf.add_font('syr', '', SYR)
    pdf.add_page()
    i = 0
    if os.path.exists(LOGO):
        pdf.image(LOGO, x=(PAGE_W - 34) / 2, w=34)
        pdf.ln(3)
    while i < len(lines):
        ln = lines[i]
        i += 1
        if ln.startswith('# '):
            pdf.set_font('lex', '', 23)
            pdf.set_text_color(*PURPLE)
            pdf.multi_cell(0, 10.5, ln[2:].strip(), align='C',
                           new_x=XPos.LMARGIN, new_y=YPos.NEXT)
            pdf.ln(1.5)
        elif ln.startswith('*Subtitle:*'):
            pdf.set_font('lex', '', 11.5)
            pdf.set_text_color(*MUTED)
            pdf.multi_cell(0, 6.2, ln.replace('*', ''), align='C',
                           new_x=XPos.LMARGIN, new_y=YPos.NEXT)
            pdf.ln(2.5)
        elif ln.strip() == '---':
            pdf.set_draw_color(*RULE)
            pdf.set_line_width(0.6)
            y = pdf.get_y() + 1
            pdf.line(MARGIN, y, PAGE_W - MARGIN, y)
            pdf.ln(5)
            break
        elif ln.strip():
            pdf.set_font('lex', '', 10.5)
            pdf.set_text_color(*INK)
            pdf.multi_cell(0, 5.8, ln.strip(), align='C',
                           new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.set_text_color(*INK)
    while i < len(lines):
        ln = lines[i]
        if ln.startswith('## '):
            heading(pdf, ln[3:].strip(), 2)
            i += 1
        elif ln.startswith('### '):
            heading(pdf, ln[4:].strip(), 3)
            i += 1
        elif ln.startswith('PLATE: '):
            path, _, cap = ln[7:].partition(' | ')
            full = os.path.normpath(os.path.join(FD, path.strip()))
            pdf.ln(2)
            if os.path.exists(full):
                pdf.image(full, x=MARGIN, w=TEXT_W)
            pdf.set_font('lex', '', 8.6)
            pdf.set_text_color(*MUTED)
            pdf.multi_cell(0, 4.6, cap.strip(), new_x=XPos.LMARGIN,
                           new_y=YPos.NEXT)
            pdf.set_text_color(*INK)
            pdf.ln(2.5)
            i += 1
        elif ln.startswith('|'):
            rows = []
            while i < len(lines) and lines[i].startswith('|'):
                cells = [c for c in lines[i].strip().strip('|').split('|')]
                if not all(set(c.strip()) <= set('-: ') for c in cells):
                    rows.append(cells)
                i += 1
            if rows:
                table(pdf, rows)
        elif ln.strip() == '---':
            pdf.ln(2)
            pdf.set_draw_color(*RULE)
            pdf.set_line_width(0.4)
            y = pdf.get_y()
            pdf.line(MARGIN, y, PAGE_W - MARGIN, y)
            pdf.ln(4)
            i += 1
        elif ln.startswith('- '):
            para(pdf, '• ' + ln[2:].strip(), indent=4.0)
            i += 1
        elif ln.strip():
            para(pdf, ln.strip())
            i += 1
        else:
            i += 1
    pdf.output(OUT)
    print('pages:', pdf.pages_count)
    print('unheld chars:', sorted(UNHELD) if UNHELD else 'NONE')
    import hashlib
    data = open(OUT, 'rb').read()
    print('wrote', OUT, len(data), 'bytes sha256',
          hashlib.sha256(data).hexdigest())

if __name__ == '__main__':
    main()
