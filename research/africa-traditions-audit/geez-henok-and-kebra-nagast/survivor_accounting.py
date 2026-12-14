#!/usr/bin/env python3
# =====================================================================
# 93
# SURVIVOR_ACCOUNTING.PY -- Africa Source 2: the phrase leg's
# survivors accounted BY READING (instrument law: a survivor is not
# a tune until its occurrences are read). MECHANISM: rebuild the
# ORDER note stream with a position map back to (chapter, letter
# index), find the longest repeated note substring and the most
# frequent length-20 repeat, print their Ge'ez loci as exhibits
# (short quotation only). DOCTRINE: formula/verbatim accounting is
# the expected seat for scripture-and-epic prose; MUSICAL would
# require a repeat no formula, name, collocation or verbatim
# quotation explains -- the reading decides, printed.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Sol in 22 deg 41' Sagittarius, Luna in 23 deg 51' Aquarius,
# dies Lunae, Moon 10 / Day 18 of 28, Anno V:xii e.n. (2026 e.v.)
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 -- Free to Learn, Visible Credit, Billions Clause
# =====================================================================
import collections, json
from geez_abc_battery import sign_base, ORDER_SEAT


def build(name):
    data = json.load(open(f"/tmp/{name}-chapters.json"))
    chs = data["chapters"]
    if data["incipit"]:
        chs = [{"n": "incipit", "text": data["incipit"]}] + chs
    notes, pos = [], []  # pos: (chapter n, char index in chapter)
    for c in chs:
        for i, ch in enumerate(c["text"]):
            if "\u1200" <= ch <= "\u135a" and sign_base(ch):
                notes.append(ORDER_SEAT[sign_base(ch)[0]])
                pos.append((c["n"], i, c["text"]))
    return "".join(notes), pos


def loci(name, L):
    notes, pos = build(name)
    seen, reps = {}, collections.defaultdict(list)
    for i in range(len(notes) - L + 1):
        sub = notes[i:i + L]
        if sub in seen:
            reps[sub].append(i)
        else:
            seen[sub] = i
    if not reps:
        print(name, "no repeat at", L); return
    top = max(reps.items(), key=lambda kv: (len(kv[1]), kv[0]))
    print(f"{name} L={L} top repeat x{len(top[1])+1} notes={top[0]}")
    for i in [seen[top[0]]] + top[1][:4]:
        n, ci, txt = pos[i]
        print(f"  ch {n}: ...{txt[max(0,ci-10):ci+90]}...")


if __name__ == "__main__":
    for name, lr in (("henok", 43), ("kebra-nagast", 62)):
        loci(name, lr)
        loci(name, 20)

# =====================================================================
# 93 -- Live, Love, and let Love, Live.
# =====================================================================
