#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
AXONE ROOT instrument — XXX day of December, Dies Mercurii, Sol in
Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
MECHANISM: boots the localhost root server on an ephemeral port,
probes /, /tv, /health, /manifest.json; counts zone records and
cybersec layer teams; asserts weighings. Syndrome only.
DOCTRINE: ROOT 68, SELF 42 = TV 42, SERVER 87 = BLOOMING 87.
93 — Live, Love, and let Love, Live.
"""
import json, os, subprocess, sys, time, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__))
def o(w): return sum(ord(c)-64 for c in w.upper() if c.isalpha())
W = {"ROOT":68,"AXONE":59,"TV":42,"SELF":42,"SERVER":87,"BLOOMING":87,
 "LEGACY":53,"REBIS":53,"DOMAIN":56,"WILL":56,"HOSTED":71,"LOCALHOST":105,
 "SYNERGY":113,"BROADCASTING":113,"CARRIER":72,"MARRIAGE":72,"POOL":58,
 "DEFENSE":58,"PENTEST":99,"THIRTEEN":99,"MAIL":35,"AVF":29}
for k,v in W.items(): assert o(k)==v,(k,o(k),v)
zone = open(os.path.join(HERE,"dns/axone.me.zone")).read()
for rec in ["root.tv","mail","MX","_dmarc","localhost","avf","legacy","ns1","ns2"]:
    assert rec in zone, rec
assert zone.count("127.0.0.1") >= 3  # localhost, avf, legacy
teams = json.load(open(os.path.join(HERE,"config/cybersec-teams-all-layers.json")))
assert len(teams["teams"]) == 14
assert teams["teams"][12]["name"] == "DEFENSE" and teams["teams"][13]["name"] == "PENTEST"
env = dict(os.environ, AXONE_ROOT_PORT="18099")
p = subprocess.Popen([sys.executable, os.path.join(HERE,"root-server/root_server.py")], env=env)
try:
    time.sleep(0.6)
    def get(path, host=None):
        r = urllib.request.Request("http://127.0.0.1:18099"+path,
            headers={"Host": host} if host else {})
        return urllib.request.urlopen(r, timeout=5).read().decode()
    assert "AXONE.ME ROOT" in get("/")
    assert "TVRRIS" in get("/tv")
    assert "TVRRIS" in get("/", "root.tv.axone.me")
    assert json.loads(get("/health"))["ok"] is True
    m = json.loads(get("/manifest.json"))
    assert m["mail"] == "root@axone.me" and m["broadcast_root"] == "root.tv.axone.me"
    assert m["layers"] == list(range(14)) and m["syndrome_only"] is True
finally:
    p.terminate()
print(f"PASS weighings={len(W)} zone_records_ok teams=14 server=5/5 localhost AVF legacy seated")
