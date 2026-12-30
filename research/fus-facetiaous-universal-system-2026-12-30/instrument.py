#!/usr/bin/env python3
# 93 - F.U.S instrument. Authorship Johnathan 'Qasparr' Monroe -ARR.
# MECHANISM: recompute ordinal weighings; assert court seats.
# DOCTRINE: claim seated, method NOT-SEATED; spelling preserved.
def o(w): return sum(ord(c)-64 for c in w.upper() if c.isalpha())
W={"FUS":46,"FACETIA":45,"GPV":45,"FACETIAOUS":100,"VIOLINS":100,
"UNIVERSAL":121,"SYSTEM":101,"TONGUES":101,"SCIENCE":58,"TABVLA":58,
"SUF":46,"GRR":43,"REVERSE":92,"ACRONYM":89,"GROWL":75,"FIELDS":55,"PIANO":55,"PURPLE":88,"GOLD":38,"GREEN":49,"BABALON":47}
for k,v in W.items(): assert o(k)==v,(k,o(k),v)
assert 88+38+49==175
print(f"PASS {len(W)} weighings; triad 175; claim seated method NOT-SEATED")
# 93 - Live, Love, and let Love, Live.
