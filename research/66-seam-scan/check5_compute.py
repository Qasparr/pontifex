#!/usr/bin/env python3
# 93 — Check 5 computations for the 66-seam scan: martial registers, mudra
# weights, street-register weights, ASL mirror status, mudra map data.
# Every price struck by script through the house engines; doors fail closed.
import sys, os, json
sys.path.insert(0, os.path.expanduser('~/workspace/pontifex'))
from pontifex.engine import weigh
from pontifex.katapayadi import katapayadi_decode, aryabhatiya_decode

OUT = os.path.dirname(os.path.abspath(__file__))
res = json.load(open(os.path.join(OUT, 'scan_results.json')))
TARGETS = sorted({p['value'] for p in res['pair_register']} | {777})
def W(spelling, system):
    try: return weigh(spelling, system)['value']
    except Exception: return None
def door(fn, s):
    try: return fn(s)
    except Exception: return None

out = {'targets': TARGETS}

# --- martial registers: kata (kana spellings from check5-sources-A [K1][K2]) ---
KATA = [('HEIAN','ヘイアン'),('TEKKI','テッキ'),('BASSAI','バッサイ'),
        ('KANKU','カンクー'),('ENPI','エンピ'),('JION','ジオン'),
        ('HANGETSU','ハンゲツ'),('JITTE','ジッテ'),('GANKAKU','ガンカク'),
        ('UNSU','ウンス')]
import pontifex
out['kata'] = [{'name': n, 'kana': k, 'value': pontifex.kana(k)['value']} for n, k in KATA]
# --- poomsae (fully-spelled hangul from [T1][T2]) ---
POOM = [('TAEGEUK-IL','태극일장'),('TAEGEUK-I','태극이장'),('TAEGEUK-SAM','태극삼장'),
        ('TAEGEUK-SA','태극사장'),('TAEGEUK-O','태극오장'),('TAEGEUK-YUK','태극육장'),
        ('TAEGEUK-CHIL','태극칠장'),('TAEGEUK-PAL','태극팔장')]
out['poomsae'] = [{'name': n, 'hangul': h, 'value': pontifex.hangul(h)['value']} for n, h in POOM]
# --- street registers: set names in the Latin banks (Worker B sources) ---
SETS = ['BLOODS','CRIPS','VICE LORDS','INSANE VICE LORDS','LATIN KINGS',
        'WESTSIDE','SOUTHSIDE','NORTE','NETA','TRINITARIOS','FOLK NATION',
        'GANGSTER DISCIPLES','MS']
out['street'] = [{'name': n, 'latin_ordinal': W(n, 'latin_ordinal'),
                  'agrippa': W(n, 'agrippa')} for n in SETS]
# --- mudra names through both Sanskrit doors (Abhinaya Darpana spellings, [H1][H3][H5]) ---
MUDRA = ['पताक','त्रिपताक','अर्धपताक','कर्तरीमुख','मयूर','अर्धचन्द्र','अराल',
         'शुकतुण्ड','मुष्टि','शिखर','कपित्थ','कटकामुख','सूची','चन्द्रकला',
         'पद्मकोश','सर्पशीर्ष','मृगशीर्ष','सिंहमुख','काङ्गूल','अलपद्म','चतुर',
         'भ्रमर','हंसास्य','हंसपक्ष','सन्दंश','मुकुल','ताम्रचूड','त्रिशूल',
         'ज्ञानमुद्रा','चिन्मुद्रा','अञ्जलिमुद्रा','ध्यानमुद्रा','भूमिस्पर्शमुद्रा',
         'अभयमुद्रा']
out['mudra'] = [{'name': m, 'katapayadi': door(katapayadi_decode, m),
                 'aryabhatiya': door(aryabhatiya_decode, m)} for m in MUDRA]
# --- the matrka letters through both doors ---
VOW = ['अ','आ','इ','ई','उ','ऊ','ऋ','ॠ','ऌ','ॡ','ए','ऐ','ओ','औ','अं','अः']
CONS = ['क','ख','ग','घ','ङ','च','छ','ज','झ','ञ','ट','ठ','ड','ढ','ण','त','थ',
        'द','ध','न','प','फ','ब','भ','म','य','र','ल','व','श','ष','स','ह','क्ष','ळ']
out['matrka'] = [{'letter': c, 'katapayadi': door(katapayadi_decode, c),
                  'aryabhatiya': door(aryabhatiya_decode, c)} for c in VOW + CONS]
# --- Series E (Sricakra kara-nyasa [N6]): first letter per locus vs locus ordinal ---
SERIES_E = [(1, 'क', 'ka-varga, thumbs'), (2, 'च', 'ca-varga, index'),
            (3, 'ट', 'ta-varga (retroflex), middle'), (4, 'त', 'ta-varga (dental), ring'),
            (5, 'प', 'pa-varga, little'), (6, 'य', 'antahstha+usman remainder, palm/back')]
out['series_e_locus_check'] = [
    {'locus': L, 'first_letter': c, 'seat': s,
     'katapayadi': door(katapayadi_decode, c),
     'aryabhatiya': door(aryabhatiya_decode, c),
     'kat_match': door(katapayadi_decode, c) == L,
     'ary_match': door(aryabhatiya_decode, c) == L} for L, c, s in SERIES_E]
# --- target hits across all Check-5 prices ---
def hits(rows, key, label):
    return [{'field': label, 'name': r.get('name') or r.get('letter'),
             'value': r[key]} for r in rows
            if r.get(key) is not None and r[key] in TARGETS]
out['target_hits'] = (hits(out['kata'], 'value', 'kata/kana')
    + hits(out['poomsae'], 'value', 'poomsae/hangul')
    + hits(out['street'], 'latin_ordinal', 'street/latin_ordinal')
    + hits(out['street'], 'agrippa', 'street/agrippa')
    + hits(out['mudra'], 'katapayadi', 'mudra/katapayadi')
    + hits(out['mudra'], 'aryabhatiya', 'mudra/aryabhatiya')
    + hits(out['matrka'], 'katapayadi', 'matrka/katapayadi')
    + hits(out['matrka'], 'aryabhatiya', 'matrka/aryabhatiya'))
# --- corpus extension: priced seats in the twelve tongues join the re-run ---
ext = []
for r in out['kata']:
    ext.append({'concept': 'KATA:' + r['name'], 'tongue': 'Japanese',
                'word': r['kana'], 'bank': 'kana', 'door': 'kana',
                'tier': 'DESCRIBED',
                'source': 'check5-sources-A.md [K1][K2] (martial register, name attested)'})
for r in out['poomsae']:
    ext.append({'concept': 'POOMSAE:' + r['name'], 'tongue': 'Korean',
                'word': r['hangul'], 'bank': 'hangul', 'door': 'hangul',
                'tier': 'DESCRIBED',
                'source': 'check5-sources-A.md [T1][T2] (martial register, name attested)'})
for r in out['street']:
    ext.append({'concept': 'SET:' + r['name'], 'tongue': 'Latin',
                'word': r['name'], 'bank': 'latin_ordinal', 'door': None,
                'tier': 'DESCRIBED',
                'source': 'check5-sources-B.md (street register, name as documented)'})
out['corpus_extension'] = ext
json.dump(out, open(os.path.join(OUT, 'check5_results.json'), 'w'),
          ensure_ascii=False, indent=1)
json.dump(ext, open(os.path.join(OUT, 'corpus_extension.json'), 'w'),
          ensure_ascii=False, indent=1)
print('targets:', TARGETS)
print('kata:', [(r['name'], r['value']) for r in out['kata']])
print('poomsae:', [(r['name'], r['value']) for r in out['poomsae']])
print('street:', [(r['name'], r['latin_ordinal'], r['agrippa']) for r in out['street']])
print('target hits:', out['target_hits'])
print('series E locus check:', [(r['locus'], r['first_letter'], r['katapayadi'], r['aryabhatiya'], r['kat_match'], r['ary_match']) for r in out['series_e_locus_check']])
print('extension entries:', len(ext))
