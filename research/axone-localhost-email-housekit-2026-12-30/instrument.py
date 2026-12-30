#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
AXONE LOCALHOST / EMAIL / HOUSE KIT instrument — XXX day of December,
Dies Mercurii, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
MECHANISM: boots the House kit on ephemeral localhost ports, walks
the pathway HTTP root/tv/kit/mail/manifest, store+shop alias 302 to
the GitHub store page, SMTP deliver to root@ and shop@ alias, POP3
and IMAP readback, outbox queue to sykosys93@gmail.com with receipt,
hash-chain verify. Syndrome only in the ledger.
DOCTRINE: STORE 77 = AXONEME 77 · EMAIL 40 = KIT 40 ·
ALIAS 42 = SELF 42 · VERIFY 85 · SERVERS 106 = RHAPSODY 106.
93 — Live, Love, and let Love, Live.
"""
import hashlib, imaplib, json, os, poplib, smtplib, sys, tempfile
import urllib.request, urllib.error
from email.message import EmailMessage

HERE = os.path.dirname(os.path.abspath(__file__))
os.environ["HOUSE_KIT_HOME"] = tempfile.mkdtemp(prefix="axone-kit-")
sys.path.insert(0, os.path.join(HERE, "house-kit"))
import house_kit as kit  # noqa: E402


def o(w):
    return sum(ord(c) - 64 for c in w.upper() if c.isalpha())


W = {"LOCALHOST": 105, "PATHWAY": 94, "EMAIL": 40, "KIT": 40,
     "SERVER": 87, "SERVERS": 106, "RHAPSODY": 106, "HOUSE": 68,
     "ROOT": 68, "STORE": 77, "AXONEME": 77, "ALIAS": 42, "SELF": 42,
     "TV": 42, "GITHUB": 67, "VERIFY": 85, "MAIL": 35, "AXONE": 59,
     "INBOX": 64, "RECEIPT": 76, "SHOP": 58, "BOOKSHOP": 101}
for k, v in W.items():
    assert o(k) == v, (k, o(k), v)

servers = kit.serve(http_port=28081, smtp_port=22525, pop3_port=21110,
                    imap_port=21143)
try:
    def get(path, host=None):
        req = urllib.request.Request(
            "http://127.0.0.1:28081" + path,
            headers={"Host": host} if host else {})
        return urllib.request.urlopen(req, timeout=5).read().decode()

    assert "AXONE.ME ROOT" in get("/")
    assert "TVRRIS" in get("/tv")
    assert "TVRRIS" in get("/", "root.tv.axone.me")
    assert "HOUSE KIT" in get("/kit")
    assert "AXONE MAIL" in get("/mail")
    assert json.loads(get("/health"))["ok"] is True
    m = json.loads(get("/manifest.json"))
    assert m["mail"] == "root@axone.me"
    assert m["store_alias"] == "https://qasparr.github.io/bookshop/"
    assert m["layers"] == list(range(14)) and m["syndrome_only"] is True

    class NoRedirect(urllib.request.HTTPRedirectHandler):
        def redirect_request(self, *a, **k):
            return None
    opener = urllib.request.build_opener(NoRedirect)
    for path in ("/store", "/shop"):
        try:
            opener.open("http://127.0.0.1:28081" + path, timeout=5)
            raise AssertionError("alias did not redirect")
        except urllib.error.HTTPError as e:
            assert e.code == 302
            assert e.headers["Location"] == \
                "https://qasparr.github.io/bookshop/"

    msg = EmailMessage()
    msg["From"] = "root@axone.me"
    msg["To"] = "root@axone.me"
    msg["Subject"] = "AXONE LOCALHOST PATHWAY VERIFY"
    msg.set_content("localhost pathway verified; store alias seated.")
    with smtplib.SMTP("127.0.0.1", 22525, timeout=5) as s:
        refused = s.send_message(msg, to_addrs=[
            "root@axone.me", "shop@axone.me", "postmaster@axone.me"])
    assert refused == {}, refused

    pop = poplib.POP3("127.0.0.1", 21110, timeout=5)
    pop.user("root@axone.me")
    pop.pass_("local-seat")
    count, _ = pop.stat()
    assert count == 1, count
    _, lines, _ = pop.retr(1)
    assert b"AXONE LOCALHOST PATHWAY VERIFY" in b"\n".join(lines)
    pop.quit()

    imap = imaplib.IMAP4("127.0.0.1", 21143)
    imap.login("root@axone.me", "local-seat")
    typ, data = imap.select("INBOX")
    assert typ == "OK" and data == [b"1"], (typ, data)
    typ, data = imap.fetch("1", "(RFC822)")
    assert typ == "OK" and b"PATHWAY VERIFY" in data[0][1]
    imap.logout()

    name, h = kit.queue_outbound(
        "sykosys93@gmail.com", "AXONE ROOT — localhost pathway verified",
        "root@axone.me House kit local; store alias seated.")
    assert os.path.exists(os.path.join(kit.HOME, "outbox", name))

    ledger = [json.loads(x) for x in open(
        os.path.join(kit.HOME, "ledger", "receipts.jsonl"))]
    prev = "0" * 64
    for rec in ledger:
        assert rec["prev"] == prev
        body = {k: v for k, v in rec.items() if k != "hash"}
        assert hashlib.sha256(json.dumps(
            body, sort_keys=True).encode()).hexdigest() == rec["hash"]
        prev = rec["hash"]
    assert len(ledger) == 2  # deliver + outbox
finally:
    for s in servers:
        s.shutdown()

print(f"PASS weighings={len(W)} http=8/8 store_alias=302 smtp=delivered "
      f"pop3=read imap=read outbox=queued ledger={len(ledger)} chain ok")
