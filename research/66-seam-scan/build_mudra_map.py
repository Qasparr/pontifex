#!/usr/bin/env python3
# 93 — ASL iconic-letter mirror status (Check 5 seat 1 x Check 4 verdicts)
# and the mudra map data + plate (Addition 4). Findings only; seats nothing.
import json, os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
verd = json.load(open(os.path.join(HERE, 'glyph_verdicts.json')))
cens = json.load(open(os.path.join(HERE, 'glyph_census.json')))

# --- ASL letters attested iconic (Worker B: >=2 sources; C all sources) ---
ICONIC = {'C': 'all sources', 'O': '>=2 sources', 'V': '>=2 sources',
          'W': '>=2 sources', 'I': '>=2 sources', 'Z': '>=2 sources',
          'J': '>=2 sources', 'L': '>=2 sources', 'Y': '1 source (weak)'}
asl = []
for letter, strength in ICONIC.items():
    pairs = []
    for p in verd['cross']:
        (ba, ga), (bb, gb) = p['a'], p['b']
        if p['verdict'] != 'VERIFIED':
            continue
        if ba == 'Latin' and ga == letter:
            pairs.append({'partner_bank': bb, 'partner': gb,
                          'relation': p['transform'], 'score': p['score']})
        elif bb == 'Latin' and gb == letter:
            pairs.append({'partner_bank': ba, 'partner': ga,
                          'relation': p['transform'], 'score': p['score']})
    bp = cens['best_partners']
    bf = bp.get('Latin|%s|flip' % letter)
    br = bp.get('Latin|%s|rotate' % letter)
    asl.append({'letter': letter, 'attestation': strength,
                'verified_mirror_pairs': pairs,
                'best_flip': bf, 'best_rotate': br})
json.dump(asl, open(os.path.join(HERE, 'asl_mirror.json'), 'w'),
          ensure_ascii=False, indent=1)
for r in asl:
    print(r['letter'], r['attestation'], '->', r['verified_mirror_pairs'],
          '| best flip', r['best_flip'], 'rotate', r['best_rotate'])

# --- the mudra map: kara-nyasa loci + Series E seats (sources A [N1]-[N7]) ---
c5 = json.load(open(os.path.join(HERE, 'check5_results.json')))
mudra_map = {
 'loci': [
   {'n': 1, 'locus': 'angustha', 'dev': 'अङ्गुष्ठ', 'gloss': 'thumbs',
    'series_e': 'aṁ kaṁ khaṁ gaṁ ghaṁ ṅaṁ āṁ (ka-varga)',
    'bija_example': 'hrāṁ / vāṁ', 'sources': ['N1', 'N2', 'N3', 'N5', 'N7']},
   {'n': 2, 'locus': 'tarjani', 'dev': 'तर्जनी', 'gloss': 'index fingers',
    'series_e': 'iṁ caṁ chaṁ jaṁ jhaṁ ñaṁ īṁ (ca-varga)',
    'bija_example': 'hrīṁ / vīṁ', 'sources': ['N1', 'N2', 'N3', 'N5', 'N7']},
   {'n': 3, 'locus': 'madhyama', 'dev': 'मध्यमा', 'gloss': 'middle fingers',
    'series_e': 'uṁ ṭaṁ ṭhaṁ ḍaṁ ḍhaṁ ṇaṁ ūṁ (ṭa-varga)',
    'bija_example': 'hrūṁ / vūṁ', 'sources': ['N1', 'N2', 'N3', 'N5', 'N7']},
   {'n': 4, 'locus': 'anamika', 'dev': 'अनामिका', 'gloss': 'ring fingers',
    'series_e': 'aiṁ taṁ thaṁ daṁ dhaṁ naṁ aiṁ (ta-varga)',
    'bija_example': 'hraiṁ / vaiṁ', 'sources': ['N1', 'N2', 'N3', 'N5', 'N7']},
   {'n': 5, 'locus': 'kanisthika', 'dev': 'कनिष्ठिका', 'gloss': 'little fingers',
    'series_e': 'auṁ paṁ phaṁ baṁ bhaṁ maṁ auṁ (pa-varga)',
    'bija_example': 'hrauṁ / vauṁ', 'sources': ['N1', 'N2', 'N3', 'N5', 'N7']},
   {'n': 6, 'locus': 'karatala-karaprstha', 'dev': 'करतलकरपृष्ठ',
    'gloss': 'palms and backs of the hands',
    'series_e': 'aṁ yaṁ raṁ laṁ baṁ [as printed] śaṁ ṣaṁ saṁ haṁ ḻaṁ kṣaṁ aḥ',
    'bija_example': 'hraḥ / vaḥ', 'sources': ['N1', 'N2', 'N3', 'N5', 'N7']}],
 'anga_loci': [
   {'n': 1, 'limb': 'hrdaya (heart)', 'ending': 'namah'},
   {'n': 2, 'limb': 'siras (head)', 'ending': 'svaha'},
   {'n': 3, 'limb': 'sikha (crown-tuft)', 'ending': 'vasat'},
   {'n': 4, 'limb': 'kavaca (armour)', 'ending': 'hum'},
   {'n': 5, 'limb': 'netratraya (three eyes)', 'ending': 'vausat'},
   {'n': 6, 'limb': 'astra (weapon)', 'ending': 'phat'}],
 'agreements': [
   'The six-locus skeleton and its order agree across [N1][N2][N3][N5][N7].',
   'The six sadanga endings (namah svaha vasat hum vausat phat) are identical '
   'in every source consulted.',
   'Series E seats varga k at locus k for k = 1..5: the locus ordinal equals '
   'the varga ordinal — the varnamala order itself, the system\'s stated '
   'procedure (ATTESTED as procedure).'],
 'partings': [
   'Kara endings: [N2] ends every hand locus namah; [N3][N4] carry the six '
   'sadanga endings into the hand, one per finger — same syllables, same '
   'loci, different endings.',
   '[N5]: the anga syllables do not simply repeat its kara series.',
   '[N6] palm row prints baṁ where the alphabet order requires vaṁ — '
   'recorded as printed, not corrected.',
   '[N10] prints aṁ twice among the sixteen vowels (positions 1 and 15).',
   'The matrka count: 50 (16 vowels + 33 consonants + ksa) vs 51 in the '
   'Sricakra list, the extra being ḻa counted separately [N6][N11].'],
 'series_e_locus_check': c5['series_e_locus_check'],
 'cross_system': [
   'ASL attested picturing letters (C O V W I Z J L) are Latin letters on '
   'hands; the nyasa loci seat Sanskrit varnas — no letter is shared between '
   'the two systems, so no same-letter cross-system agreement coordinate '
   'exists to mark. The systems agree only in kind: both write letters on '
   'the hand. Printed as the null it is.',
   'Semaphore seats letters at body positions (arms), not hand loci; no '
   'locus-for-locus correspondence with the nyasa map is attested. Null.']}
json.dump(mudra_map, open(os.path.join(HERE, 'mudra_map.json'), 'w'),
          ensure_ascii=False, indent=1)

# --- the plate: a schematic hand, house colours, loci numbered ----------
FD = os.path.expanduser('~/workspace/pontifex/fonts/lex-stellarrvm-family-66')
DEV = '/usr/share/fonts/truetype/noto/NotoSansDevanagari-Bold.ttf'
LAT = os.path.join(FD, 'LexStellarrvm.ttf')
img = Image.new('RGB', (1480, 980), (26, 14, 46))
d = ImageDraw.Draw(img)
gold, cream, violet = (255, 215, 0), (245, 238, 220), (150, 120, 220)
try:
    fT = ImageFont.truetype(LAT, 42); fB = ImageFont.truetype(LAT, 30)
    fS = ImageFont.truetype(LAT, 23); fD = ImageFont.truetype(DEV, 34)
except Exception:
    fT = fB = fS = fD = ImageFont.load_default()
d.text((40, 26), 'THE MVDRA MAP — KARA-NYASA LOCI', font=fT, fill=gold)
d.text((40, 82), 'Six loci, one order, five witnesses [N1][N2][N3][N5][N7].',
       font=fS, fill=cream)
d.text((40, 112), 'Series E (Sricakra [N6]) seats the varga of the same '
                 'number at each locus.', font=fS, fill=cream)
fingers = [(300, 190, 370, 470, '5'), (395, 160, 465, 510, '4'),
           (490, 140, 560, 530, '3'), (585, 170, 655, 500, '2'),
           (700, 370, 850, 460, '1')]
d.rounded_rectangle([280, 440, 680, 780], 60, outline=gold, width=5)
for x0, y0, x1, y1, n in fingers:
    d.rounded_rectangle([x0, y0, x1, y1], 30, outline=gold, width=5)
    cx, cy = (x0 + x1) // 2, y0 + 46
    d.ellipse([cx - 30, cy - 30, cx + 30, cy + 30], fill=gold)
    d.text((cx - 10, cy - 17), n, font=fB, fill=(26, 14, 46))
d.ellipse([440, 580, 500, 640], fill=gold)
d.text((460, 593), '6', font=fB, fill=(26, 14, 46))
legend = ['1 angustha — thumbs', '2 tarjani — index fingers',
          '3 madhyama — middle fingers', '4 anamika — ring fingers',
          '5 kanisthika — little fingers',
          '6 karatala-karaprstha — palms and backs']
for i, line in enumerate(legend[:3]):
    d.text((40, 812 + i * 34), line, font=fS, fill=cream)
for i, line in enumerate(legend[3:]):
    d.text((560, 812 + i * 34), line, font=fS, fill=cream)
devs = ['अङ्गुष्ठ', 'तर्जनी', 'मध्यमा', 'अनामिका', 'कनिष्ठिका', 'करतलकरपृष्ठ']
d.text((1090, 806), '  '.join(devs[:3]), font=fD, fill=cream)
d.text((1090, 846), '  '.join(devs[3:5]), font=fD, fill=cream)
d.text((1090, 886), devs[5], font=fD, fill=cream)
d.text((40, 928), 'SCHEMATIC — a locus diagram, not an anatomical plate.',
       font=fS, fill=violet)
x = 920
d.text((x, 170), 'ANGA-NYASA', font=fB, fill=gold)
for i, a in enumerate(mudra_map['anga_loci']):
    d.text((x, 225 + i * 56), '%d  %s' % (a['n'], a['limb']), font=fS,
           fill=cream)
    d.text((x + 16, 225 + i * 56 + 27), 'ending: ' + a['ending'], font=fS,
           fill=violet)
img.save(os.path.join(HERE, 'plate-mudra-map.png'))
print('plate-mudra-map.png written')
