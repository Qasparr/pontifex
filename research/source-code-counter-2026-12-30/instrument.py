# MAESTRO MAGVS — Source Code Counter instrument
# 93 — Live, Love, and let Love, Live.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR,
# All Rights Reserved, Without Prejudice). EE-ARR-FR 1.2.
# MECHANISM: the catalog JSON embedded in the counter page is the single source
# of truth; this instrument extracts it and courts every product x language seat.
# DOCTRINE: limits visible and noted before purchase; a refusal without
# reasoning, proof, and lift is a claim, not a finding.
import json, re, sys
from pathlib import Path

PAGE = Path.home() / "workspace/bookshop/source-code-counter/index.html"

def catalog():
    html = PAGE.read_text()
    m = re.search(r'<script type="application/json" id="catalog">(.*?)</script>', html, re.S)
    assert m, "catalog JSON not seated in page"
    return json.loads(m.group(1)), html

def weigh(word):  # English ordinal, native bank
    return sum(ord(c) - 64 for c in word.upper() if c.isalpha())

def main():
    cat, html = catalog()
    products, langs = cat["products"], cat["languages"]
    assert len(products) == 6 and len(langs) == 8, "catalog census"
    seats = offered = refused = 0
    for p in products:
        assert p["base"] > 0 and p["note"]
        for l in langs:
            seats += 1
            t = p["langs"][l["id"]]
            assert t in ("NATIVE", "GENERATED", "SPEC", "NO"), (p["id"], l["id"], t)
            if t == "NO":
                refused += 1
                # refusal must carry reasoning + lift, printed at the counter
                assert cat["refusals"].get(l["id"]) and "lift:" in cat["refusals"][l["id"]]
            else:
                offered += 1
                assert len(l["limits"]) > 40 and len(l["toolchain"]) > 5
                assert re.fullmatch(r"CODE-[A-Z]+-[A-Z]+-(NATIVE|GENERATED|SPEC)",
                                    f"CODE-{p['id']}-{l['id']}-{t}")
    assert seats == 48 and offered + refused == 48
    # equal field: language never changes price (price is product base alone)
    assert "language never changes the price" in html
    # acknowledgement gates the payment note; limits visible before purchase
    assert 'id="ack"' in html and "I have read the limits above" in html
    assert "visible and noted at the counter, before you pay" in html
    assert "EE-ARR-FR 1.2" in html and "not open-source" in html
    # Tabvla, correspondence tier, reasoning in the MAGVS
    expected = {"SOURCE": 81, "CODE": 27, "COUNTER": 96, "LANGUAGE": 68,
                "LIMITS": 82, "PICKER": 62, "CHOICE": 43, "CUSTOMER": 114,
                "GENERATE": 75, "NATIVE": 71, "HAPPY": 66}
    for w, v in expected.items():
        assert weigh(w) == v, (w, weigh(w), v)
    print(f"PASS seats={seats} offered={offered} refused={refused} "
          f"weighings={len(expected)} equal-field ack-gate limits-noted")
    return 0

if __name__ == "__main__":
    sys.exit(main())
