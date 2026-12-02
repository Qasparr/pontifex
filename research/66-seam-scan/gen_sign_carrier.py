#!/usr/bin/env python3
# =============================================================================
# gen_sign_carrier.py — the SIGN seat of the founder's fourfold carrier
# (2026-12-01 19:37 EST: "native tongue and abc and braille and
# sign"), in liftable form: per-term letter sequences with their
# attestation tiers, drawn from Check 5's sourced registers only.
#
# 93. Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice). Scientific
# Illuminism. 93 — Live, Love, and let Love, Live.
# =============================================================================
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
ASL = json.load(open(os.path.join(HERE, 'asl_mirror.json')))
MMAP = json.load(open(os.path.join(HERE, 'mudra_map.json')))

out = {
 'carrier': 'SIGN — fourth seat of the fourfold carrier (native '
            'tongue · ABC · braille · sign), founder\'s ruling '
            '2026-12-01 19:37 EST',
 'asl_iconic_letters': [
   {'letter': r['letter'], 'sequence': [r['letter']],
    'attestation': r['attestation'],
    'verified_mirror_pairs': r['verified_mirror_pairs'],
    'source': 'check5-sources-B.md Part 1 (Padden & Gunsauls 2003; '
              'Borstell 2024; teaching-source consensus as tabulated)'}
   for r in ASL],
 'asl_note': 'The full ASL alphabet is attested as a system; only '
             'the letters above carry sourced picturing claims. The '
             'remaining letters\' handshapes are arbitrary per the '
             'scholarly sources — no sequence in this file upgrades '
             'them.',
 'bsl_note': 'BSL: two-handed alphabet, BANZSL, "unrelated to the '
             'alphabet that ASL uses" (BSL Corpus Project via '
             'check5-sources-B.md); vowels pointed to on fingertips.',
 'semaphore': {'system': 'ATTESTED entire (1866, handheld form of '
               'Popham\'s optical telegraph; Wikipedia citing '
               'Alexander J. Field)',
               'form': 'letter = arm/flag position pair; sequences '
                       'are the letters themselves, DESCRIBED tier '
                       'for shape comparisons'},
 'street_letter_derived': [
   {'set': 'Bloods', 'sign': 'B', 'sequence': ['B'],
    'also_spelled': ['B', 'L', 'O', 'O', 'D'],
    'tier': 'ATTESTED (source captions)', 'source': 'NAGIA QuickGuide; NJ AG guide'},
   {'set': 'Crips', 'sign': 'C', 'sequence': ['C'],
    'tier': 'ATTESTED (source captions)', 'source': 'NAGIA QuickGuide; NJ AG guide'},
   {'set': 'Vice Lords', 'sign': 'vl', 'sequence': ['V', 'L'],
    'tier': 'ATTESTED (source captions)', 'source': 'NAGIA QuickGuide'},
   {'set': 'Insane Vice Lords', 'sign': 'ivl', 'sequence': ['I', 'V', 'L'],
    'tier': 'ATTESTED (source captions)', 'source': 'NAGIA QuickGuide'},
   {'set': 'Latin Kings', 'sign': 'K', 'sequence': ['K'],
    'tier': 'ATTESTED (initialism)', 'source': 'NAGIA QuickGuide'},
   {'set': 'Westside', 'sign': 'W', 'sequence': ['W'],
    'tier': 'ATTESTED (source captions; weakest cell — one training '
            'summary)', 'source': 'Brown training deck via check5-sources-B.md'},
   {'set': 'Southside / Sureno', 'sign': 'S', 'sequence': ['S'],
    'tier': 'ATTESTED (source captions)', 'source': 'Brown training deck'},
   {'set': 'Norteno', 'sign': 'N', 'sequence': ['N'],
    'tier': 'ATTESTED (source captions)', 'source': 'Brown training deck'}],
 'street_shape_only': [
   {'set': 'Neta', 'form': 'crossed index/middle fingers',
    'coincides_with': 'ASL R handshape',
    'tier': 'DESCRIBED — shape coincidence; the documenting source '
            'claims NO letter derivation',
    'source': 'NAGIA QuickGuide via check5-sources-B.md'}],
 'street_emblem_no_letter': [
   'Latin King crown', 'Trinitarios 3NI', 'Folk/GD pitchfork',
   'MS-13 (dual in its source: inverted M and the devil\'s face; '
   'DOJ S.D. Tex. 3:22-cr-00018)'],
 'nyasa_hand_sequences': [
   {'locus': loc['locus'], 'n': loc['n'],
    'series_e_sequence': loc['series_e'],
    'bija_example': loc['bija_example'],
    'tier': 'ATTESTED (scheme and series as printed by the sources)',
    'sources': loc['sources']} for loc in MMAP['loci']],
 'nyasa_series_examples': {
   'hr-series [N2]': ['hrāṁ', 'hrīṁ', 'hrūṁ', 'hraiṁ', 'hrauṁ', 'hraḥ'],
   'vam-series [N5]': ['vāṁ', 'vīṁ', 'vūṁ', 'vaiṁ', 'vauṁ', 'vaḥ']}}
json.dump(out, open(os.path.join(HERE, 'sign_carrier.json'), 'w'),
          ensure_ascii=False, indent=1)
print('sign_carrier.json written:',
      len(out['asl_iconic_letters']), 'ASL letters,',
      len(out['street_letter_derived']), 'letter-derived signs,',
      len(out['nyasa_hand_sequences']), 'nyasa loci')
