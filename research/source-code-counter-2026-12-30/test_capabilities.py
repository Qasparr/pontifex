# MAESTRO MAGVS — Source Code Counter concept-store test capabilities
# 93 — Live, Love, and let Love, Live.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR,
# All Rights Reserved, Without Prejudice). EE-ARR-FR 1.2.
# MECHANISM: simulate every product x language order at the counter; offered
# seats must price, code, and carry noted limits; refused seats must carry
# reasoning and lift; the acknowledgement gate must stop an unacknowledged order.
# DOCTRINE: more choice, happier customers — choice with its limits printed.
import sys
from instrument import catalog

def simulate(cat, product, lang, acknowledged):
    tier = product["langs"][lang["id"]]
    if tier == "NO":
        return {"status": "REFUSED", "reason": cat["refusals"][lang["id"]], "charged": 0}
    if not acknowledged:
        return {"status": "HELD-ACK", "charged": 0,
                "reason": "limits not yet acknowledged; a real order stops here"}
    return {"status": "SIMULATED", "charged": 0, "would_charge": product["base"],
            "note": f"CODE-{product['id']}-{lang['id']}-{tier}",
            "limits": lang["limits"], "toolchain": lang["toolchain"]}

def main():
    cat, _ = catalog()
    orders = simulated = refused = held = 0
    for p in cat["products"]:
        for l in cat["languages"]:
            orders += 1
            r = simulate(cat, p, l, acknowledged=True)
            if r["status"] == "SIMULATED":
                simulated += 1
                assert r["would_charge"] == p["base"]  # equal field, $0 language delta
                assert r["limits"] and r["toolchain"]
            else:
                refused += 1
                assert "lift:" in r["reason"]
            # unacknowledged orders never complete
            r2 = simulate(cat, p, l, acknowledged=False)
            assert r2["status"] in ("HELD-ACK", "REFUSED") and r2["charged"] == 0
            held += r2["status"] == "HELD-ACK"
    assert orders == 48 and simulated + refused == 48
    print(f"PASS {orders} seats simulated: {simulated} offered orders, "
          f"{refused} refused with lift, {held} held at ack gate, money moved $0")
    return 0

if __name__ == "__main__":
    sys.exit(main())
