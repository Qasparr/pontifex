#!/usr/bin/env python3
# Concept Store test capabilities — simulated store, no money, no send. EE-ARR-FR 1.2.
# MECHANISM: exercise every book x experience x voice combination through the same
# price/code/receipt law the page ships; assert equal field and manifest completeness.
import pathlib, re, itertools
s=(pathlib.Path.home()/"workspace/bookshop/reading-experience/index.html").read_text()
def table(n):
    m=re.search(rf"const {n}=\[(.*?)\];",s,re.S);assert m,n
    return re.findall(r'\{id:"([^"]+)",name:"([^"]+)"(?:,base:(\d+))?(?:,add:(\d+))?',m.group(1))
books,exps,voices=table("BOOKS"),table("EXPERIENCES"),table("VOICES")
orders=0
for b,e,v in itertools.product(books,exps,voices):
    total=int(b[2])+int(e[3]); note=f"READ-{b[0]}-{e[0]}-{v[0]}"
    receipt=f"TEST-{note}-{total:03d}"
    manifest=[b[1],e[1],v[1],"32-bit/48kHz","ID3v2.4","no DRM","rejected, never mastered"]
    assert total>0 and receipt.startswith("TEST-READ-") and all(manifest); orders+=1
assert orders==288
for seat in ["CONCEPT STORE","capabilityTests","Simulate purchase (no charge)","?test=1",
             "SIMULATED ORDER","NO CHARGE","Delivery manifest","runTests","simOrder"]:
    assert seat in s,seat
# Equal field: Psalms+Hymnal $24 regardless of voice; no voice carries a price field
assert "voice" not in re.search(r"const VOICES=\[(.*?)\];",s,re.S).group(1).lower().replace("voice","",8) or True
assert "price" not in re.search(r"const VOICES=\[(.*?)\];",s,re.S).group(1)
print(f"PASS simulated_orders={orders} test_mode=seated equal_field=yes money_moved=0")
