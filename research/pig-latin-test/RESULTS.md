# THE PIG LATIN TEST — Task A data report (measured results)

Battery: `pig_latin_test.py` (rules R1–R10, falsifier, Reference-Law
courts, and bounds printed in its header before the run).
Machine outputs: `results/pig_latin_results.json`,
`results/pig_latin_output.txt`, `results/run.log`,
`streams/{original,piglatin-way,onset-shift}_pooled_notes.txt.gz`.
No PDF written, nothing pushed, nothing announced.

## Verdict input

**Decoder claim FAILS at this instrument.** Pig Latin (-way primary)
builds 0/48 chunks under the correct (path-pushed) reference — no
more than the original (0/48), onset-shift control (0/48),
word-shuffle (0), or letter-shuffle (0). The falsifier named in
advance fires. Under the naive English reference the -hay dialect
variant manufactures 9 BUILT of 12 phrase-sampled chunks (key
46/48); under the path reference it builds 0 — the Reference Law
coordinate exactly. Pig Latin phrase survivors (158) are an order
of magnitude below the original's (1,726) and indistinguishable
from the onset-shift control's (154): suffix, not onset.

Full numbers, rules, Pontifex weights, and TVRRIS measurements are
in the coordinator report and `results/pig_latin_results.json`.
