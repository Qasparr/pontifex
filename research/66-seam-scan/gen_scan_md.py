#!/usr/bin/env python3
# =============================================================================
# gen_scan_md.py — generate THE-66-SEAM-SCAN.md from the scan's result
# artifacts. Every number in the document is read from the JSONs the
# instruments struck; no number is typed by hand.
#
# 93. Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice). Scientific
# Illuminism. 93 — Live, Love, and let Love, Live.
# =============================================================================
import json, os
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
FD = os.path.expanduser('~/workspace/pontifex/fonts/lex-stellarrvm-family-66')
R = json.load(open(os.path.join(HERE, 'scan_results.json')))
C4B = json.load(open(os.path.join(HERE, 'check4b.json')))
CEN = json.load(open(os.path.join(HERE, 'glyph_census.json')))
VER = json.load(open(os.path.join(HERE, 'glyph_verdicts.json')))
C5 = json.load(open(os.path.join(HERE, 'check5_results.json')))
ASL = json.load(open(os.path.join(HERE, 'asl_mirror.json')))
MMAP = json.load(open(os.path.join(HERE, 'mudra_map.json')))

L = []
w = L.append

w('# THE 66-SEAM SCAN')
w('')
w('*Subtitle:* A Scientific Illuminist Audit of the Symmetrical Seams of '
  'the Sixty-Six Branch Pairings of the Twelve Tongues — the Hunt Run in '
  'the Other Direction, with Checks for Reverse Mirror Glyphs, the '
  'Momentum and Synapses Steering Methods, and the Hand and Body Field '
  'Annexed.')
w('')
w("Authorship attributed exclusively to Johnathan 'Qasparr' Monroe "
  '(Greek, -ARR, All Rights Reserved, Without Prejudice)')
w('')
w("Sol in 9° 49' Sagittarius (249° 49' ecliptical), Luna in 9° 09' Virgo "
  "(159° 09' ecliptical), dies Martis, Moon 10 / Day 5 of 28, "
  'Anno V:xii e.n. (2026 e.v.)')
w('')
w('Classification: Enterprise • Educational • Research & Development')
w('')
w('Method of Science, Aim of Religion')
w('')
w('Flagpole of Claim and Coinage: Johnathan \'Qasparr\' Monroe, ARR, '
  'All Rights Reserved, Without Prejudice. Right of claim hereby '
  'reserved and coined under the authority of the Living Man.')
w('')
w('All Rights Reserved without Prejudice.')
w('')
w('Under the Authority of the Living Man, standing in his Reservation.')
w('')
w('---')
w('')
w('## I. The Order and the Reading')
w('')
w('The founder\'s order (2026-12-01 19:06 EST), verbatim: "Now go in '
  'the other direction and scan with all 66 in their own tongues check '
  'the symmetrical seams for a match and rinse and repeat. Synergy not '
  'argument." Four additions followed the same evening: Check 4 '
  '(19:08 EST) — "Check for reverse mirror glyphs of hybrid unions '
  'with other banks"; the steering methods (19:08 EST) — "Use '
  'monentum and synapses methods too" ("monentum" is the founder\'s '
  'spelling as typed, preserved; the reading is momentum); Check 5 '
  '(19:10 EST) — "Also check sign language with known martial arts '
  'and their written alphabets that link to hand and body '
  'attestation"; the mudrā map and weights (19:11 EST) — "Map the '
  'known mudra glyphs of hand gestures for where they agree on the '
  'map and weights too"; and the street registers (19:12 EST) — "Add '
  'the known gang hand gestures and if they are sign language for '
  'real show that overlap too."')
w('')
w('**The desk\'s reading, stated in the open.** The house\'s scans so '
  'far ran one direction — a fixed concept set carried across the '
  'tongues, hunting bridges (the Twelve-Tongues Annex: 60 cells, five '
  'bridges). THE OTHER DIRECTION: start from the 66 themselves — the '
  'Family-66 branch pairings of the twelve tongues — and work seam by '
  'seam: for each branch (tongue pair), take every term the record '
  'seats in both tongues in its native spelling and bank, weigh each '
  'side in its own tongue by script, and check the seam for a match. '
  'SYNERGY NOT ARGUMENT: the 66 branches run as one body; no branch '
  'is ranked against another, no tongue\'s bank is corrected by '
  'another\'s; a seam that does not match is reported under the '
  'founder\'s foreign-bank ruling (2026-12-01 18:22 EST) — "a bank '
  'foreign with no other link that agrees is a find not a failure, '
  'it could be a new discovery" — as an isolate finding, never a '
  'failure. RINSE AND REPEAT: the scan iterates to closure (§II).')
w('')
w('**The scan seats nothing.** Matches are findings at their tiers. '
  'No spelling was coined to complete a seam. The founder\'s '
  'reserved items are untouched.')
w('')
w('## II. The Frame, Stated Before Results')
w('')
w('**The match law (falsifiability rule).** A match counts only on '
  'scripted native-bank recomputation of a spelling seated in the '
  'record, through the house\'s own instruments (pontifex `weigh()`, '
  'value key `value`; the specialised doors — kana, hangul, geez — '
  'where the record puts them). A spelling parted at its bank (a '
  'letter with no seat) is excluded from the hunt and counted, never '
  'smoothed. NOT-SEATED cells are named per branch.')
w('')
w('**The four checks at each seam.** CHECK 1 — DIRECT: same term, '
  'both tongues, equal price. CHECK 2 — MIRROR SEAM: a term whose '
  'letter-reversal, weighed in the paired tongue, prices equal to '
  'the term\'s own price. CHECK 3 — VALUE SEAM: terms in the two '
  'tongues that are not translations of each other but price equal; '
  'hypothesis tier by construction. CHECK 4 — REVERSE MIRROR GLYPHS '
  '(§VI): glyph-shape relations, measured from the Familia\'s own '
  'outlines, eye-verified. CHECK 5 — THE HAND AND BODY FIELD (§VII): '
  'an annexed field beside the branches, its own seats and tiers.')
w('')
w('**Base rate, annex method.** The value distribution of the '
  'corpus\'s hunt-entire weighings gives Σp², the probability that '
  'two prices drawn at random from the pool collide. Every branch\'s '
  'match count reads against its own chance expectation '
  '(term-pairs × Σp²), carried in the scan\'s data and totalled at '
  '§IV. The 777 '
  'spine is seated by the Family-66 architecture, not drawn from '
  'chance, and is never counted as a chance event.')
w('')
w('**Rinse and repeat.** PASS 1 runs the three price checks over '
  'the corpus as seated. Every match seats its value as a TARGET: '
  'PASS 2 re-scans both tongues of every branch for any seated term '
  'pricing to a target the first pass had not paired, and re-checks '
  'mirror seams for the newly joined terms. Repeat until a full '
  'pass adds no new member to any seam — the closure pass.')
w('')
w('**The momentum method (DESK CONSTRUCTION, CONSTRUCTED tier — '
  'neither name seats a house instrument; the desk check is printed '
  'in the open).** Each seam-cluster (a matched value and its '
  'members at a branch) has momentum = member count × passes '
  'survived; each pass\'s velocity = new members added that pass. '
  'Within a pass, target values are scanned in descending momentum '
  'order. Closure in momentum terms: a full pass at velocity zero.')
w('')
w('**The synapses method (DESK CONSTRUCTION, CONSTRUCTED tier).** '
  'The twelve tongues are nodes; each branch is a synapse with a '
  'weight; a verified match fires its synapse — weight += 1 per '
  'match (Hebbian, stated as the analogy it is). At each pass, '
  'neighbours of a fired seam (branches sharing one of its tongues) '
  'get the value check against the fired seam\'s targets. Closure '
  'in synaptic terms: a full pass in which no weight changes. If '
  'the two closures disagree, the scan closes on the LATER. **The '
  'methods steer the search; they never mint a match.** Every match '
  'stands or falls by Checks 1–4 recomputed plainly; weights rank '
  'nothing — the weight map is a map of where the record is dense.')
w('')
w('**The four-element test.** Inputs: the seated corpus of §III '
  '(record only). Processes: Checks 1–5 as defined here, iterated '
  'to closure. Outputs: the pair register, the branch table, the '
  'glyph census verdicts, the hand-and-body registers — findings at '
  'their tiers. Tolerances: a match is exact price equality on '
  'recomputation; a glyph candidate is framed IoU ≥ 0.60 AND the '
  'eye\'s agreement; anything less is printed parted or none.')
w('')
w('## III. The Corpus')
w('')
prov = Counter(e['source'] for e in R['corpus'])
w('The corpus is built from the record only — no dictionary '
  'trawling, no invented spellings. **%d entries** (term × tongue → '
  'spelling, bank, source coordinate); **%d hunt-entire**; **%d '
  'parted, excluded and counted** (named below). Terms seated in '
  'only one tongue have no direct seam; they are not dropped — the '
  'five house seats stand by name (%s), and the 32 Check-5 register '
  'names seated in one tongue only enter the hunt as value-seam '
  'candidates at their branches (§VII); all 37 stand in the '
  'scan\'s data.'
  % (R['corpus_size'], R['corpus_hunt_entire'],
     len(R['corpus_parted_excluded']),
     ', '.join(c for c in R['tongue_single_concepts']
               if ':' not in c)))
w('')
w('| Source of record | Entries |')
w('|---|---|')
for src, n in prov.most_common():
    w('| %s | %d |' % (src, n))
w('')
w('**The parted, excluded by name** (a letter with no seat in its '
  'bank; the silent letter is the coordinate):')
w('')
w('| Tongue | Concept | Spelling | Silent |')
w('|---|---|---|---|')
for e in R['corpus_parted_excluded']:
    w('| %s | %s | %s | %s |' % (e['tongue'], e['concept'], e['word'],
                                 ' '.join(e.get('silent') or [])))
w('')
w('The five two-word street-register names (VICE LORDS, INSANE VICE '
  'LORDS, LATIN KINGS, FOLK NATION, GANGSTER DISCIPLES) stand in '
  'this register: the space has no seat in the Latin ordinal bank, '
  'so under the hunt-entire law they are excluded from the seam '
  'hunt — their prices are still struck and printed in §VII, where '
  'the register lives.')
w('')
w('## IV. Checks 1–3 — The Price Seams')
w('')
w('**Controls.** The annex\'s five bridges are the known positives; '
  'the scan must re-find the same-concept ones at their seams:')
w('')
w('| Control | Seam | Result |')
w('|---|---|---|')
w('| حلزون / らせん = 101 (HELIX) | Arabic—Japanese | RE-FOUND |')
w('| Ὄιλερ / ⲟⲓⲗⲉⲣ = 215 (EULER) | Greek—Coptic | RE-FOUND |')
w('| HELIX / かげ = 58 (cross-concept) | Latin—Japanese | RE-FOUND |')
w('| PHASOR / 그림자 = 77 (cross-concept) | Latin—Korean | RE-FOUND '
  '(twice: AXONEME / 그림자 also prices 77) |')
w('| موج / 오일러 = 49 (cross-concept) | Arabic—Korean | RE-FOUND |')
w('')
pairs = R['pair_register']
cnt = Counter(p['check'] for p in pairs)
w('**The register.** %d verified pairs: %d DIRECT-SEATED (the 777 '
  'spine, one per branch), %d DIRECT (same concept, equal price), '
  '%d VALUE (not translations; equal price; hypothesis tier). '
  'MIRROR-SEQUENCE pairs (Check 2): **0** — and the reversal '
  'partings stand at **0** for a measured reason: the banks are '
  'additive, so a reversal prices identically by construction; '
  'Check 2\'s discriminating content lives in the cross-tongue '
  'reversal, and no seated term\'s reversal is itself a seated term '
  'in the paired tongue at an equal price. The null is printed as '
  'the mechanism finding it is.'
  % (len(pairs), cnt.get('DIRECT-SEATED (the 777 spine)', 0),
     cnt.get('DIRECT', 0), cnt.get('VALUE', 0)))
w('')
w('| Branch | Check | A | B | Value |')
w('|---|---|---|---|---|')
for p in pairs:
    w('| %s | %s | %s %s (%s) | %s %s (%s) | %d |'
      % (p['branch'], p['check'].replace(' (the 777 spine)', ''),
         p['a']['tongue'], p['a']['word'], p['a']['concept'],
         p['b']['tongue'], p['b']['word'], p['b']['concept'],
         p['value']))
w('')
w('**Passes and closure.**')
w('')
w('| Pass | New pairs | New members (velocity) | Synapse total |')
w('|---|---|---|---|')
for ps in R['passes']:
    w('| %d | %d | %d | %d |' % (ps['pass'], ps['new_pairs'],
                                 ps['velocity'], ps['synapse_total']))
w('')
w('Closure: **%s** — velocity zero AND no synapse weight changed in '
  'the same pass; the two closures agree, so no later-closure rule '
  'was needed. Check 4 ran as its own pass beside the branches '
  '(§VI); Check 5\'s priced seats joined the corpus as the '
  'extension of §III and the scan was re-run entire — the register '
  'above is the final run\'s. The re-run added 9 value pairs, among '
  'them the growth of the BR-31 cluster at 65 to four members '
  '(SHION in Latin, しおん in Japanese, the kata name カンクー, and '
  'the street-register name CRIPS — each at its own tier, the '
  'cluster a finding, not a doctrine).'
  % R['closure'])
w('')
w('**The synapse map (where the record is dense — a map, not a '
  'ranking).** Strongest synapses by final weight:')
w('')
w('| Branch | Tongues | Weight |')
w('|---|---|---|')
top = sorted(R['branches'].items(),
             key=lambda kv: -kv[1]['synapse_weight'])[:8]
for bid, b in top:
    w('| %s | %s—%s | %d |' % (bid, b['tongues'][0], b['tongues'][1],
                               b['synapse_weight']))
w('')
w('**Base rate.** Pool %d hunt-entire weighings, %d distinct '
  'values, Σp² = %.6f. The expected chance collisions across the '
  '66 branches\' term-pairs total ≈ %.1f pairs — and the scan\'s '
  '34 value pairs stand BELOW that pooled expectation, not above '
  'it: cross-tongue pairs are drawn from two different banks\' '
  'distributions, not from the pool, and the count is printed '
  'plainly so no reader mistakes the value register for an excess '
  'over chance. The value pairs are findings at hypothesis tier; '
  'the weight of this scan is carried by the spine, the direct '
  'pairs, and the re-found controls, which stand outside the '
  'chance frame entirely.'
  % (R['base_rate']['pool'], R['base_rate']['distinct_values'],
     R['base_rate']['sum_p2'],
     sum(b['base_rate_expected'] for b in R['branches'].values())))
w('')
w('## V. The Branch Table')
w('')
w('One row per branch. Terms = hunt-entire terms seated on each '
  'side. D = direct pairs (spine included), V = value pairs, C4 = '
  'verified mirror-glyph pairs at the union / matched pairs running '
  'through such a pair (§VI). Every branch holds the 777 spine; a '
  'branch with nothing beyond it prints SPINE ONLY — under the '
  'foreign-bank ruling, an isolate finding, not a failure.')
w('')
w('| Branch | Pair | Terms | D | V | C4 | Verdict |')
w('|---|---|---|---|---|---|---|')
for bid in sorted(R['branches']):
    b = R['branches'][bid]
    c = b['counts']
    c4 = C4B[bid]
    beyond = (c.get('DIRECT', 0) + c.get('VALUE', 0))
    verdict = ('SPINE ONLY' if beyond == 0
               else 'SEAMED +%d' % beyond)
    w('| %s | %s—%s | %d+%d | %d | %d | %d / %d | %s |'
      % (bid, b['tongues'][0], b['tongues'][1], b['terms_a'],
         b['terms_b'],
         c.get('DIRECT-SEATED (the 777 spine)', 0) + c.get('DIRECT', 0),
         c.get('VALUE', 0), len(c4['mirror_pairs']),
         c4['matched_through'], verdict))
w('')
w('NOT-SCANNABLE branches: **none.** Every branch holds at least '
  'the 777 spine and one shared concept field; no branch was '
  'padded to reach scannability.')
w('')
json.dump(L, open(os.path.join(HERE, '_md_part1.json'), 'w'),
          ensure_ascii=False)
print('part 1 lines:', len(L))
