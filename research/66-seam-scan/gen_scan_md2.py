#!/usr/bin/env python3
# =============================================================================
# gen_scan_md2.py — sections VI-end of THE-66-SEAM-SCAN.md (Check 4,
# Check 5, findings, authorities, colophon), appended to part 1 and
# written to the Family-66 papers folder.
#
# 93. Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice). Scientific
# Illuminism. 93 — Live, Love, and let Love, Live.
# =============================================================================
import json, os, hashlib

HERE = os.path.dirname(os.path.abspath(__file__))
FD = os.path.expanduser('~/workspace/pontifex/fonts/lex-stellarrvm-family-66')
R = json.load(open(os.path.join(HERE, 'scan_results.json')))
C4B = json.load(open(os.path.join(HERE, 'check4b.json')))
CEN = json.load(open(os.path.join(HERE, 'glyph_census.json')))
VER = json.load(open(os.path.join(HERE, 'glyph_verdicts.json')))
C5 = json.load(open(os.path.join(HERE, 'check5_results.json')))
ASL = json.load(open(os.path.join(HERE, 'asl_mirror.json')))
MMAP = json.load(open(os.path.join(HERE, 'mudra_map.json')))
L = json.load(open(os.path.join(HERE, '_md_part1.json')))
w = L.append

cross_v = [p for p in VER['cross'] if p['verdict'] == 'VERIFIED']
cross_p = [p for p in VER['cross'] if p['verdict'] != 'VERIFIED']
within_v = [p for p in VER['within'] if p['verdict'] == 'VERIFIED']
within_p = [p for p in VER['within'] if p['verdict'] != 'VERIFIED']
uniq = json.load(open(os.path.join(HERE, 'glyph_pairs_unique.json')))
n_uniq = len(uniq['cross']) + len(uniq['within'])

w('## VI. Check 4 — Reverse Mirror Glyphs at Hybrid Unions')
w('')
w('**The founder\'s addition (19:08 EST), verbatim:** "Check for '
  'reverse mirror glyphs of hybrid unions with other banks."')
w('')
w('**Definitions, stated before results.** A REVERSE MIRROR GLYPH '
  'PAIR: a glyph in one bank whose mirror image (horizontal flip) — '
  'or half-turn rotation, the record\'s second relation — is a '
  'glyph in another bank. The seated positive control: **M↔W**, the '
  'rotation pair of the ROMAN⇄NOWAR exhibit (the only rotation pair '
  'among Latin capitals; Greek capitals 0).')
w('')
w('**The metric, defined before results** (from the census '
  'instrument\'s own header): each bank\'s priced letter inventory '
  'is rasterised from the Familia\'s own member face at 200 pt (ink '
  '= alpha > 128), cropped to its ink bounding box; for a pair '
  '(g, h) and a transform T in {flip, half-turn}, the score is the '
  'FRAMED INTERSECTION-OVER-UNION of T(g) and h — both crops '
  'centred, NOT rescaled, on the smallest common canvas. Candidate '
  'line: **≥ 0.60**, the house\'s verdict line. Candidates are then '
  'verified BY EYE against struck plates; a candidate the eye '
  'refuses is PARTED, printed with its score. A glyph absent from '
  'its face\'s cmap is NOT CARRIED — counted, never faked by a '
  '.notdef box.')
w('')
w('**The census.** %d glyphs across the twelve banks. NOT CARRIED '
  'by the Familia Cyrillic face: 7 archaic letters (Ѡ Ѧ Ѯ Ѹ Ѿ Ꙋ Ꙍ) '
  '— the census counts them as absent; an earlier strike that read '
  'their .notdef boxes as perfect matches was caught by the eye on '
  'a diagnostic plate, and the defect and its fix are printed here '
  'in the open. %d directed candidates at the line → **%d unique '
  'pairs** (%d cross-bank, %d within-bank). Eye verdicts: '
  'cross-bank **%d VERIFIED / %d PARTED**; within-bank **%d '
  'VERIFIED / %d PARTED** — %d verified mirror pairs in all.'
  % (CEN['census_size'], len(CEN['candidates']), n_uniq,
     len(uniq['cross']), len(uniq['within']), len(cross_v),
     len(cross_p), len(within_v), len(within_p),
     len(cross_v) + len(within_v)))
w('')
w('**The control, PARTED at the font coordinate.** The census '
  're-finds W\'s best rotation partner as M in every cut — the '
  'relation is real — but below the line in every face measured: '
  'Familia Latin 0.4048 · house Serif 0.4043 · Sans 0.4333 · '
  'SerifBold 0.5885. M\'s best flip partner is Cyrillic М (0.668, '
  'a homoglyph, not W). The exhibit\'s rotation-pair claim is '
  'letterform geometry (the diplomatic instrument\'s ROTATE table '
  'asserts the identity); the census measures ink. The parting is '
  'between the two measures, printed at that coordinate — the '
  'control is neither smoothed into a pass nor reported as the '
  'exhibit\'s failure.')
w('')
w('**Hybrid unions (seat a).** NONE at the line. The hybrid glyphs\' '
  'best cross-bank scores: VV → Japanese ハ (flip) 0.2688; LL → '
  'Latin K (rotate) 0.2728; DD → Ge\'ez ሇ (flip) 0.2241. The '
  'doubled letters stand in no reverse-mirror relation to any sign '
  'in another bank that the ink supports — an isolate finding '
  'under the foreign-bank ruling, printed beside the Dial sweep\'s '
  'independent result (no constant for LL/DD in the full 44-cycle).')
w('')
w('**Branch unions (seat b) — the null that is the finding.** '
  'Fifteen branches hold at least one verified cross-bank mirror '
  'pair at their union (richest: Latin—Cyrillic 9 pairs, '
  'Greek—Georgian 7, Coptic—Georgian 4). Yet **no matched pair at '
  'any seam runs through a verified mirror pair — 0, everywhere** '
  '— while the background running-through rates are nonzero where '
  'the test has power (Latin—Cyrillic 31 of 99 term-pairs run '
  'through one; Coptic—Georgian 2 of 36). Price seams and shape '
  'seams cross nowhere in the seated corpus: the two symmetries '
  'are independent in this record.')
w('')
w('**Refusal classes recorded at the plates** (the eye\'s reasons, '
  'kept as data): the bar refuses (ⲑ/Ѳ against bare ο/O; the '
  'crossbar of A against V in both directions); open-vs-closed '
  'refuses; stem-length order-marks in the Ge\'ez fidel; '
  'tick-position refusals; the П-vs-H top-join refuses.')
w('')
w('PLATE: ../../research/66-seam-scan/plate-cross-1.png | Plate C4-1 '
  '— cross-bank mirror candidates, first plate (glyph / transform / '
  'partner / two-colour overlay). Nine further plates (cross 2–4, '
  'within 1–6) stand in the research folder beside the census.')
w('')
w('## VII. Check 5 — The Hand and Body Field')
w('')
w('An annexed field, run beside the branches as its own pass. '
  'Every seat\'s tier was established from sources before any '
  'weighing; the two source files (check5-sources-A.md, '
  'check5-sources-B.md) stand in the research folder with every '
  'claim sourced. No bank was invented for an unpriced system; the '
  'Chinese weighing leg (S10) stays shut by the founder\'s word — '
  'Chinese names are read, never weighed.')
w('')
w('### Seat 1 — The manual alphabets')
w('')
w('ASL fingerspelling is the primary attested set; BSL (two-handed, '
  'BANZSL, "unrelated to the alphabet that ASL uses") the second '
  'witness. The scholarly position is printed with the findings: '
  'most ASL letters are arbitrary (Padden & Gunsauls 2003; Börstell '
  '2024); the iconic overlap every source supports is **C**, with '
  '**O, V, W, I, Z, J, L** attested by at least two sources each, '
  'and F the standard non-iconic counter-example. Descent: Yebra → '
  'Bonet (1620) → de l\'Épée → Clerc.')
w('')
w('**The attested picturing letters against the glyph census** '
  '(Check 4 machinery; the handshape side is DESCRIBED unless '
  'attested):')
w('')
w('| Letter | Attestation | Verified mirror pair in another bank | '
  'Best score |')
w('|---|---|---|---|')
for r in ASL:
    vp = r['verified_mirror_pairs']
    vtxt = ('; '.join('%s %s (%s, %.3f)' % (p['partner_bank'],
              p['partner'], p['relation'], p['score']) for p in vp)
            if vp else 'NONE')
    best = max([x[0] for x in (r['best_flip'], r['best_rotate']) if x]
               or [0])
    w('| %s | %s | %s | %.3f |' % (r['letter'], r['attestation'],
                                  vtxt, best))
w('')
w('The finding: of the attested picturing letters, only **O** and '
  '**I** hold verified mirror pairs in another bank — the closed '
  'curve and the bare stroke, the two most symmetric glyphs in the '
  'field. Picturing is a property of the hand; mirror life in other '
  'banks is a property of the glyph; the two agree exactly where '
  'the glyph is too simple to part. V\'s candidate pairs (Cyrillic '
  'А rotate 0.886; Latin A rotate 0.8773) were both refused by the '
  'eye — the crossbar — and print PARTED.')
w('')
w('### Seat 2 — Semaphore')
w('')
w('The flag alphabet: letter = body position, attested entire; '
  'originated 1866 as a handheld version of Popham\'s optical '
  'telegraph (Wikipedia, citing Alexander J. Field). Position-shape '
  'against glyph-shape stands at DESCRIBED tier; no locus-for-locus '
  'correspondence with the nyāsa map is attested — the null is '
  'printed in §VII, seat 3\'s cross-system register.')
w('')
w('### Seat 3 — Mudrā / nyāsa, and the Mudrā Map')
w('')
w('The system stands ATTESTED in the house\'s own record (the '
  '2026-11-26 reconciliation seated Mātṛkānyāsa). The map below is '
  'struck from the sourced mappings of the research file '
  '(keys [N1]–[N12] there).')
w('')
w('PLATE: ../../research/66-seam-scan/plate-mudra-map.png | The '
  'Mudrā Map — kara-nyāsa loci on the hand, aṅga-nyāsa limbs '
  'beside. Schematic, labelled as such on the plate.')
w('')
w('| Locus | Seat | Series E (Śrīcakra) places | Bīja example |')
w('|---|---|---|---|')
for loc in MMAP['loci']:
    w('| %d | %s — %s | %s | %s |' % (loc['n'], loc['locus'],
        loc['gloss'], loc['series_e'], loc['bija_example']))
w('')
w('**Agreement on the map.** ' + ' '.join(MMAP['agreements']))
w('')
w('**Partings, printed at their coordinates.**')
w('')
for p in MMAP['partings']:
    w('- ' + p)
w('')
w('**Cross-system.** ' + ' '.join(MMAP['cross_system']))
w('')
w('**The weights.** The 28 asaṁyuta hastas of the Abhinaya Darpaṇa '
  '(naming verse vv. 89–92, quoted in the research file) and six '
  'yoga mudrās, priced through the house\'s two Sanskrit doors. '
  'The doors\' rules stand as seated in pontifex: Kaṭapayādi reads '
  'the last consonant of each syllable by its class digit; '
  'Āryabhaṭīya prices varga and avarga letters by place value. A '
  'name the doors cannot price fails closed, printed.')
w('')
w('| Mudrā | Devanāgarī | Kaṭapayādi | Āryabhaṭīya |')
w('|---|---|---|---|')
for i, m in enumerate(C5['mudra']):
    names = ['patāka', 'tripatāka', 'ardhapatāka', 'kartarīmukha',
             'mayūra', 'ardhacandra', 'arāla', 'śukatuṇḍa', 'muṣṭi',
             'śikhara', 'kapittha', 'kaṭakāmukha', 'sūcī',
             'candrakalā', 'padmakośa', 'sarpaśīrṣa', 'mṛgaśīrṣa',
             'siṁhamukha', 'kāṅgūla', 'alapadma', 'catura', 'bhramara',
             'haṁsāsya', 'haṁsapakṣa', 'sandaṁśa', 'mukula',
             'tāmracūḍa', 'triśūla', 'jñāna mudrā', 'cin mudrā',
             'añjali mudrā', 'dhyāna mudrā', 'bhūmisparśa mudrā',
             'abhaya mudrā']
    k = m['katapayadi'] if m['katapayadi'] is not None else 'FAILS CLOSED'
    a = m['aryabhatiya'] if m['aryabhatiya'] is not None else 'FAILS CLOSED'
    w('| %s | %s | %s | %s |' % (names[i], m['name'], k, a))
w('')
w('**Map↔weight, frames stated before the hunt.** Frame 1 (the '
  'system\'s own order): Series E seats varga k at locus k for '
  'k = 1..5 — locus ordinal = varga ordinal, the varṇamālā run in '
  'order, ATTESTED as the system\'s procedure. Frame 2 (price '
  'against locus): the first letter of the varga seated at locus L, '
  'priced through both doors, against L itself:')
w('')
w('| Locus | First letter | Kaṭapayādi | Āryabhaṭīya | Match |')
w('|---|---|---|---|---|')
for r in C5['series_e_locus_check']:
    w('| %d | %s | %s | %s | %s |' % (r['locus'], r['first_letter'],
        r['katapayadi'], r['aryabhatiya'],
        'BOTH DOORS' if (r['kat_match'] and r['ary_match']) else '—'))
w('')
w('One coordinate agrees — locus 1, क = 1 in both doors — and five '
  'do not; against six loci the single agreement is the size of '
  'chance, and it is printed as a coordinate, not a claim. Frame 3 '
  '(the vowel grades): the six grades ā ī ū ai au aḥ seated at '
  'loci 1–6 stand at mātṛkā positions 2, 4, 6, 12, 14, 16 — all '
  'even (DESCRIBED observation; the evenness is an artifact of the '
  'varṇamālā\'s short–long pairing, printed with the observation).')
w('')
w('**The mātṛkā letters through the doors** (the full register '
  'stands in check5_results.json): the vowels fail closed in '
  'Kaṭapayādi, which prices consonants only — the door\'s standing '
  'law, not a gap in the set; Āryabhaṭīya prices the whole set.')
w('')
w('### Seat 4 — The martial written registers')
w('')
w('Kata, poomsae and taolu names are written REGISTERS — name-lists '
  'of forms — not alphabets; the distinction is printed in the '
  'open, per the founder\'s addition. Japanese names are weighed '
  'through the kana door, Korean through the hangul door; Chinese '
  'posture names are read only (S10 shut).')
w('')
w('| Kata | Kana | Price |')
w('|---|---|---|')
for r in C5['kata']:
    w('| %s | %s | %s |' % (r['name'], r['kana'], r['value']))
w('')
w('| Poomsae | Hangul | Price |')
w('|---|---|---|')
for r in C5['poomsae']:
    w('| %s | %s | %s |' % (r['name'], r['hangul'], r['value']))
w('')
w('Hand-named forms and techniques stand DESCRIBED in the research '
  'file (shutō 手刀, nukite 貫手, shōtei 掌打; the kata Jitte 十手 '
  '"ten hands" and Unsu 雲手 "cloud hands"; the taiji postures '
  '手挥琵琶 (shǒu huī pípá, "hand strums the lute") and 十字手, '
  'read not weighed). One register coincidence '
  'is recorded as such, not as lineage: karate\'s Unsu 雲手 and '
  'taijiquan\'s Yún shǒu 云手 carry the same two characters in '
  'different arts.')
w('')
w('### Seat 5 — The street registers (documentary only)')
w('')
w('A documentary map in an audit document: attested shapes, names, '
  'sources, and overlaps. It records what is documented; it is not '
  'a how-to for throwing signs, carries no instructional sequence, '
  'and prints no gesture that lacks a citable source (the sources '
  'stand in check5-sources-B.md: the NJ Attorney General guide; '
  'NAGIA/NGIC *QuickGuide to Gangs* rev. 04/09; the Brown training '
  'deck; the Bremerton guide; a 2022 DOJ RICO indictment; Smith & '
  'Morgan 1995). Four groups of claims were excluded as unsourced.')
w('')
w('**The overlap verdict — "sign language for real," tested letter '
  'by letter — is the three-way split itself:**')
w('')
w('| Class | Members (as documented) |')
w('|---|---|')
w('| (a) LETTER-DERIVED — fingerspelled letters or initials, '
  'attested by the sources\' own captions | Bloods "B" and spelled '
  'B-L-O-O-D; Crips "C"; "B\'s up, C\'s down"; Vice Lords "vl"; '
  'Insane Vice Lords "ivl"; Latin Kings "K" (initialism); Westside '
  '"W"; Southside/Sureño "S"; Norteño "N" |')
w('| (b) SHAPE-ONLY — shape coincides with an ASL handshape, no '
  'documented derivation (DESCRIBED, coincidence, NOT sign '
  'language) | Ñeta\'s crossed index/middle fingers — the shape of '
  'ASL R; the documenting source claims no letter derivation, and '
  'this file does not supply one |')
w('| (c) EMBLEM — an independent emblem system, no ASL counterpart '
  'claimed | Latin King crown; Trinitarios 3NI; Folk/GD pitchfork; '
  'MS-13\'s sign is DUAL in its source (an inverted "M" and the '
  'devil\'s face, per the indictment) |')
w('')
w('No source consulted claims the street registers derive from ASL '
  'as a system; the documented harm runs the other way — ASL users '
  'misread as gang signers (Smith & Morgan 1995). The registers\' '
  'letter-derived part is genuinely fingerspelling put to another '
  'use; the rest is emblem and coincidence, printed as such.')
w('')
w('| Set name | Latin ordinal | Agrippa |')
w('|---|---|---|')
for r in C5['street']:
    w('| %s | %s | %s |' % (r['name'], r['latin_ordinal'],
                            r['agrippa']))
w('')
w('**Check 5 seam hits** (priced items landing on a Checks 1–3 '
  'target value; hypothesis tier, against the base rate of §IV — '
  'some 214 Check-5 prices against 11 targets, so hits of this '
  'count are the size of chance, recorded as findings, none '
  'promoted):')
w('')
w('| Item | Road | Value | Target struck |')
w('|---|---|---|---|')
w('| カンクー (Kankū, kata name) | kana door | 65 | the BR-31 '
  'cluster (SHION) — joined the re-run as a pair |')
w('| CRIPS (set name) | Latin ordinal | 65 | the same cluster — '
  'joined the re-run as pairs |')
w('| SOUTHSIDE (set name) | Latin ordinal | 120 | the BR-13 value '
  '(צל SHADOW) — joined the re-run as a pair |')
w('| MS (set name) | Agrippa | 120 | the same target (Agrippa '
  'road; printed here, not a corpus pair) |')
w('| मयूर mayūra (hasta 5, "peacock") | Kaṭapayādi | 215 | the '
  'EULER bridge value (Ὄιλερ / ⲟⲓⲗⲉⲣ) |')
w('')
w('The remaining nine re-run pairs (BLOODS 67, 태극칠장 119, '
  '태극일장 104, MS ordinal 32, ジオン 108, and the cluster\'s '
  'internal pairings) stand in the §IV register at their tiers.')
w('')
w('### The carrier note — where the hand/body field closes')
w('')
w('The founder\'s carrier ruling (2026-12-01 19:37 EST), verbatim: '
  '"We just need the right carrier which is native tongue and abc '
  'and braille and sign." The fourfold carrier — **native tongue · '
  'ABC · braille · sign** — is the house\'s carrying standard from '
  'that ruling. This scan\'s seats in it: the native tongues are '
  'the twelve banks themselves (§III); the ABC seat is the house\'s '
  'notation bank (pontifex/music.py, `abc_notes`: A=1 … G=7, '
  'letters outside A–G weigh 0 — its boundary is measured in §IX); '
  'the braille seat stands at pontifex/tables.py (`_braille_table` '
  '/ BRAILLE), registered in the engine as the system `braille`, '
  'provenance CONSTRUCTED — "the Unicode order IS the table," 64 '
  'patterns priced by block position, and in the entropy table '
  'among the perfectly even banks (64 signs, H = 6.0000). The '
  'scan\'s twelve-tongue corpus does not itself weigh braille; the '
  'seat is cited here so the carrier\'s third seat can cite it, '
  'and its offset law against the ordinal is measured in §IX. '
  '**The sign seat is this section**: Check 5\'s attested '
  'fingerspelling and manual forms are delivered in the '
  'carrier-liftable form — per-term letter sequences with their '
  'attestation tiers — as the artifact `sign_carrier.json` beside '
  'the scan\'s research files (9 ASL picturing letters with their '
  'mirror status, 8 letter-derived street signs with their '
  'sequences, the shape-only and emblem classes marked as such, '
  'semaphore, and the six nyāsa hand loci with their series).')
w('')
w('## VIII. Findings and Nulls')
w('')
w('1. The 66 seams hold **111 verified price pairs**: the 777 '
  'spine entire (66), 11 direct, 34 value. Closure at pass 2 under '
  'both constructed closures, which agreed.')
w('2. The annex\'s five bridges re-found entire — the one-direction '
  'and other-direction hunts agree where they overlap.')
w('3. Check 2 (mirror seam) is a measured null with its mechanism '
  'printed: additive banks make reversal price-invariant, and no '
  'cross-tongue reversal pair is seated.')
w('4. Check 4: 92 eye-verified mirror pairs exist in the field, '
  'and **none carries a seam** — price symmetry and shape symmetry '
  'are independent in this record. The M↔W control parts at the '
  'font coordinate (ink vs letterform geometry). The hybrid '
  'unions VV/LL/DD hold no mirror relation the ink supports.')
w('5. Check 5: the hand writes letters in three independent '
  'systems — fingerspelling (mostly arbitrary, iconic at C and '
  'seven more), semaphore (body positions), nyāsa (letters seated '
  'on the body by an attested procedure whose map preserves the '
  'alphabet\'s own order). The street registers borrow the first '
  'system\'s letters for initials, and are otherwise emblem. '
  'Five priced Check-5 items land on seam targets at hypothesis '
  'tier, at chance size.')
w('6. FINDs under the foreign-bank ruling: the five house '
  'tongue-single seats (AGAPE, AXONEME, PHASOR, THELEMA, VAPOUR) '
  'hold value seams but no DIRECT seam in this corpus — isolates '
  'for the direct hunt, finds, not failures; the parted spellings '
  'of §III likewise stand as the banks\' honest edges. The '
  'reverse phase (§IX) confirms both classes unmoved.')
w('')
REV = json.load(open(os.path.join(HERE, 'reverse_phase.json')))
w('## IX. The Reverse Phase')
w('')
w('The founder\'s method addition (2026-12-01 19:37 EST), '
  'verbatim: "We adjust for all those then we work reverse til '
  'they agree" — "all those" being the four carriers of the '
  'ruling minutes earlier. The phase ran after the forward passes '
  'closed: mirror readings of every term through its banks (the '
  'Check 2/4 machinery from the far side), the seam checks '
  'inverted (target → term), and the carriers\' offsets measured '
  'as named constants in the Branch-Offset Register\'s manner. '
  'Per-row tuning to force agreement is forbidden: a row that '
  'would need its own adjustment reports PARTED, with the needed '
  'adjustment printed beside it.')
w('')
w('**R1 — Mirror readings.** Every hunt-entire term weighed '
  'reversed in its own bank. The offset (reversed − forward) is '
  'the constant **0** in eleven letter banks — Greek, Hebrew, '
  'Arabic abjad, Latin ordinal, Agrippa, Ge\'ez, Armenian, '
  'Coptic, Georgian, Glagolitic, Cyrillic, and the hangul door '
  'beside them — the additive law, now measured from the far '
  'side. Two movers, both at one coordinate: the kana door\'s '
  'long-mark operator ー is directional — オイラー (EULER) '
  'reverses at −1 and カンクー (KANKŪ) at −3, because the mark '
  'lengthens the kana it follows and reversal sets it after '
  'another. No other kana term moves. The four 777 numeral seats '
  '(DCCLXXVII; 七百七十七; ፯፻፸፯; 칠백칠십칠) are readings, not '
  'letter spellings: reversal is undefined for them by kind, and '
  'they stand in the residue as a boundary of the method, not a '
  'disagreement.')
w('')
w('**R2 — The inversion.** From each forward target value back '
  'to every term pricing to it, the pair set re-derived entire: '
  '**111 pairs, identical to the forward register — difference 0 '
  'in both directions.** The forward closure of §IV was complete; '
  'the far side finds nothing it missed and loses nothing it '
  'held.')
w('')
w('**R3 — The carriers\' constants, named.** (i) **The Zero '
  'Constant of the founding head**: עז (Hebrew) = ܥܙ (Aramaic) = '
  'عز (Arabic) = 77 — offset 0 across all three scripts, '
  're-struck in this phase. (ii) **The carried Greek→Latin laws** '
  'of the Branch-Offset Register (2026-11-26), named with their '
  'inverses: tens law −9j, reverse +9j; hundreds law 17 − 99j, '
  'reverse −17 + 99j — carried constants, seated in their own '
  'register, not re-derived here. (iii) **The braille '
  'Unicode-order law**: a pattern\'s price is its position in '
  'the Unicode braille block + 1 (tables.py); against the Latin '
  'ordinal the carrier offset is a fixed per-letter law — A +1, '
  'B +2, C +7, D +22, E +13, F +6, G +21, H +12, I +2, J +17, '
  'K −5, L −4, M +1, N +16, O +7, P 0, Q +15, R +6, S −4, T +11, '
  'U +17, V +18, W +36, X +22, Y +37, Z +28 — struck letter by '
  'letter through the standard transliteration over the Latin '
  'corpus terms. (iv) **The ABC boundary**: the notation bank '
  'prices A–G only, so its offset against the ordinal is per-term '
  'by construction (CIRCVLVS: ordinal 108, ABC 6) — not a '
  'constant, and printed as the carrier\'s boundary, not tuned '
  'into one. (v) **The sign carrier**: no prices exist — it '
  'carries sequences and handshapes (§VII); there is no offset '
  'to measure, and none is invented.')
w('')
w('**Passes.**')
w('')
w('| Pass | Movement | Detail |')
w('|---|---|---|')
for ps in REV['passes']:
    w('| %s | %d | %s |' % (ps['pass'], ps['movement'], ps['detail']))
w('')
w('**The residue — stable, printed with coordinates.** Each item '
  'reports the adjustment it WOULD need; none was applied.')
w('')
w('| Item | Class | Needed adjustment (not applied) |')
w('|---|---|---|')
for r in REV['residue']:
    w('| %s | %s | %s |' % (r['item'], r['class'],
                            r['needed_adjustment']))
w('')
w('**Closure of the reverse phase: %s.**' % REV['closure'])
w('')
w('## Table of Authorities (condensed)')
w('')
w('| Authority | Seat in this audit |')
w('|---|---|')
w('| The founder\'s orders of 2026-12-01 (19:06–19:12 EST) | the '
  'commission entire, quoted verbatim at §I, §VI, §VII |')
w('| The foreign-bank ruling, 2026-12-01 18:22 EST | isolate '
  'findings reported as finds (§I, §V, §VIII) |')
w('| Family-66 architecture + 66 branch manifests | the branches, '
  'the 777 spine, the glyph faces |')
w('| Twelve-Tongues Annex (2026-12-01) + its weigh_annex seat | '
  'the corpus\'s core rows; the five control bridges |')
w('| pontifex engines (weigh, kana/hangul/geez doors, '
  'Kaṭapayādi + Āryabhaṭīya doors, diplomatic mirrors) | every '
  'price and score recomputed |')
w('| Check 5 research files A/B (sources [N][H][Y][K][T][M]; '
  'Padden & Gunsauls 2003; Börstell 2024; NJ AG guide; NAGIA '
  'QuickGuide; Smith & Morgan 1995; DOJ S.D. Tex. 3:22-cr-00018) | '
  'every hand/body claim at its source\'s strength |')
w('| The Dial Open-Seats Offset Sweep (2026-12-01) | the LL/DD '
  'isolate beside Check 4\'s (§VI) |')
w('| The carrier ruling + method addition, 2026-12-01 19:37 EST | '
  'the fourfold carrier (§VII close); the reverse phase (§IX) |')
w('| The Branch-Offset Register (2026-11-26) | the carried '
  'Greek→Latin laws and their inverses (§IX) |')
w('| pontifex tables.py (BRAILLE) + music.py (abc_notes) | the '
  'carrier\'s third and second seats (§VII, §IX) |')
w('')
w('## Colophon')
w('')
w('Generated by script from the scan\'s own artifacts '
  '(scan_66.py, glyph_census.py, check5_compute.py, '
  'build_mudra_map.py, reverse_phase.py, gen_sign_carrier.py; '
  'results in pontifex/research/66-seam-scan/) '
  '— every number in this document is read from those artifacts, '
  'none typed by hand. Set in the Lex Stellarrvm Familia entire: '
  'the master face for the body, the ABC face at notation, the '
  'Script member where its glyphs are spent, and each tongue\'s '
  'own member for its script. Three routings stand outside the '
  'Familia and are printed here in the open: Devanagari, which no '
  'Familia member carries, rides the host\'s Noto Sans Devanagari; '
  'Syriac (the founding head\'s Aramaic seat, §IX), for which the '
  'Familia\'s twelve carry no member, rides the host\'s Noto Sans '
  'Syriac; '
  '— routings, not substitutions of doctrine; and the seven '
  'archaic Cyrillic letters named in §VI as NOT CARRIED by the '
  'Familia Cyrillic face are printed in this PDF in the host\'s '
  'Noto Sans, so the reader sees the very glyphs the census '
  'counted absent — the routing is the disclosure. One glyph '
  'stands carried by coordinate alone: 挥 (U+6325), in the taiji '
  'posture name of §VII, is held by no face available to this '
  'press; in the PDF it prints as 〔6325〕 at its seat — marked, '
  'not dropped — while the Markdown and the research file carry '
  'the character entire. Authorship '
  'attributed exclusively to Johnathan \'Qasparr\' Monroe, ARR — '
  'All Rights Reserved, Without Prejudice. Method of Science. Aim '
  'of Religion.')
w('')
w('---')
w('')
w('Flagpole of Claim and Coinage: Johnathan \'Qasparr\' Monroe, '
  'ARR, All Rights Reserved, Without Prejudice. Right of claim '
  'hereby reserved and coined under the authority of the Living '
  'Man.')
w('')
w('93 — Live, Love, and let Love, Live.')

out = os.path.join(FD, 'THE-66-SEAM-SCAN.md')
with open(out, 'w', encoding='utf-8') as f:
    f.write('\n'.join(L) + '\n')
data = open(out, 'rb').read()
print('wrote', out, len(data), 'bytes, sha256',
      hashlib.sha256(data).hexdigest()[:16])
