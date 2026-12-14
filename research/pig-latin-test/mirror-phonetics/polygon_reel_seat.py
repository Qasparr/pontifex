#!/usr/bin/env python3
# 93
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR,
# All Rights Reserved, Without Prejudice). Scientific Illuminism.
# Method of Science. Aim of Religion.
#
# MECHANISM: recompute the reel's geometry claims (14 regular polygons,
# triangle to hexadecagon), ordinal weighings, inscriptional dress, and
# denunciation transforms. DOCTRINE: every value carries reasoning; flanks
# printed, never rounded; correspondence never promoted past evidence.
import json

def ordinal(w):  # English ordinal bank, native for English dress
    return sum(ord(c) - 64 for c in w.upper() if c.isalpha())

def denunciate(w):  # Pig Latin calibration transform, reference seat only
    w = w.lower()
    if w[0] in "aeiou":
        return w + "way"
    i = 0
    while i < len(w) and w[i] not in "aeiou":
        i += 1
    return w[i:] + w[:i] + "ay"

names = {3:"TRIANGLE",4:"QUADRILATERAL",5:"PENTAGON",6:"HEXAGON",
         7:"HEPTAGON",8:"OCTAGON",9:"NONAGON",10:"DECAGON",
         11:"HENDECAGON",12:"DODECAGON",13:"TRIDECAGON",
         14:"TETRADECAGON",15:"PENTADECAGON",16:"HEXADECAGON"}
rows = []
for n, name in names.items():
    rows.append({"n": n, "name": name,
                 "interior_angle_deg": (n-2)*180/n,
                 "interior_sum_deg": (n-2)*180,
                 "ordinal": ordinal(name),
                 "denunciation": denunciate(name)})
out = {"count_3_to_16_inclusive": len(names),
       "rows": rows,
       "weighings": {w: ordinal(w) for w in
                     ["POLYGON","POLYGONS","GEOMETRY","TRIANGLE","HEXADECAGON",
                      "QVADRILATERAL","QUADRILATERAL","TETRAGON","ENNEAGON","NONAGON"]},
       "denunciation": {w: denunciate(w) for w in ["POLYGON","TRIANGLE","HEXADECAGON"]},
       "constructible_gauss_wantzel_3_16": [n for n in names
           if n in (3,4,5,6,8,10,12,15,16)]}
print(json.dumps(out, indent=1))
with open("polygon-reel-results.json","w") as f:
    json.dump(out, f, indent=1)
# 93 — Live, Love, and let Love, Live.
