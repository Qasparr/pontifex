#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
XXX day of December, Dies Mercurii, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause

AXONE HOUSE KIT — localhost pathway, email servers, store alias.
MECHANISM: one stdlib-only file, runs chamber-side, in Termux on the
Galaxy A16, or in the AVF guest — no Docker, no third party, no
permission from Samsung. Four servers on 127.0.0.1 by default:
  HTTP   root / tv / kit / mail status, /store + /shop alias (302)
         to the GitHub store page https://qasparr.github.io/bookshop/
  SMTP   receive for @axone.me, aliases resolved to root@axone.me,
         Maildir-style store, hash-chained receipt ledger (syndrome)
  POP3   read the root mailbox (USER/PASS local seat, LIST/RETR/DELE)
  IMAP   read the root mailbox (LOGIN/LIST/SELECT/FETCH subset)
Outbound: `send` queues to outbox with receipt; relay seat is named
(SMTP relay env HOUSE_KIT_RELAY) — never a forged From, never silent.
DOCTRINE: STORE 77 = AXONEME 77 · EMAIL 40 = KIT 40 ·
ALIAS 42 = SELF 42 = TV 42 · VERIFY 85 = CONVOKE 85 ·
SERVERS 106 = RHAPSODY 106 · PATHWAY 94 · LOCALHOST 105 ·
HOUSE 68 = ROOT 68 · RECEIPT 76 = FICTION 76 carried across proof.
93 — Live, Love, and let Love, Live.
"""
import argparse, hashlib, json, os, re, socketserver, sys, threading, time
from email import message_from_bytes, policy
from email.message import EmailMessage
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

DOMAIN = "axone.me"
ROOT_ADDR = "root@axone.me"
STORE_URL = "https://qasparr.github.io/bookshop/"
ALIASES = {a: ROOT_ADDR for a in (
    "root", "postmaster", "abuse", "shop", "store", "kit", "tv",
    "bleats", "carrier", "broadcast", "defense", "pentest")}
HOME = os.environ.get("HOUSE_KIT_HOME",
                      os.path.expanduser("~/.axone-house-kit"))


def home(*p):
    d = os.path.join(HOME, *p)
    os.makedirs(d, exist_ok=True)
    return d


def mailbox_dir():
    return home("maildir", ROOT_ADDR, "new")


def messages():
    d = mailbox_dir()
    out = []
    for name in sorted(os.listdir(d)):
        path = os.path.join(d, name)
        if os.path.isfile(path):
            out.append((name, open(path, "rb").read()))
    return out


def receipt(kind, detail):
    """Hash-chained syndrome receipt; payload stays in the mailbox."""
    path = os.path.join(home("ledger"), "receipts.jsonl")
    prev = "0" * 64
    if os.path.exists(path):
        lines = open(path).read().strip().splitlines()
        if lines:
            prev = json.loads(lines[-1])["hash"]
    rec = {"t": int(time.time()), "kind": kind, "detail": detail,
           "prev": prev}
    rec["hash"] = hashlib.sha256(
        json.dumps(rec, sort_keys=True).encode()).hexdigest()
    with open(path, "a") as f:
        f.write(json.dumps(rec) + "\n")
    return rec["hash"]


def deliver(raw, rcpts):
    stamp = f"{int(time.time()*1000)}.{os.getpid()}"
    name = stamp + ".eml"
    with open(os.path.join(mailbox_dir(), name), "wb") as f:
        f.write(raw)
    receipt("deliver", {"file": name, "rcpt": rcpts,
                        "sha256": hashlib.sha256(raw).hexdigest(),
                        "bytes": len(raw)})
    return name


# ---------------- HTTP root + store alias ----------------
MANIFEST = {"root": DOMAIN, "mail": ROOT_ADDR,
            "broadcast_root": "root.tv.axone.me",
            "store_alias": STORE_URL, "localhost": "127.0.0.1",
            "aliases": sorted(ALIASES), "layers": list(range(14)),
            "defense": "XII outside", "pentest": "XIII apex predator",
            "syndrome_only": True}


class HTTP(BaseHTTPRequestHandler):
    def do_GET(self):
        host = self.headers.get("Host", "").split(":")[0]
        path = self.path.split("?")[0]
        if path in ("/store", "/shop") or host in (
                "store.axone.me", "shop.axone.me"):
            self.send_response(302)
            self.send_header("Location", STORE_URL)
            self.send_header("Content-Length", "0")
            self.end_headers()
            return
        if path == "/health":
            body, ct = b'{"ok":true,"root":"axone.me","kit":"house"}', \
                "application/json"
        elif path == "/manifest.json":
            body, ct = json.dumps(MANIFEST).encode(), "application/json"
        elif path == "/mail":
            n = len(messages())
            body = (f"<h1>AXONE MAIL</h1><p>{ROOT_ADDR} · {n} messages"
                    f" local · SMTP/POP3/IMAP localhost</p>").encode()
            ct = "text/html"
        elif path == "/kit":
            body = ("<h1>HOUSE KIT</h1><p>localhost pathway · email "
                    "servers · <a href='/store'>store alias</a> · "
                    "<a href='/tv'>TVRRIS</a></p>").encode()
            ct = "text/html"
        elif path.startswith("/tv") or host.startswith("root.tv"):
            body, ct = b"<h1>TVRRIS VERITATIS Broadcasting</h1>" \
                       b"<p>root.tv.axone.me</p>", "text/html"
        else:
            body, ct = b"<h1>AXONE.ME ROOT</h1><p>root@axone.me - " \
                       b"<a href='/store'>store</a> - " \
                       b"<a href='/kit'>house kit</a></p>", "text/html"
        self.send_response(200)
        self.send_header("Content-Type", ct)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *a):
        pass


# ---------------- SMTP receive ----------------
class SMTP(socketserver.StreamRequestHandler):
    def send_line(self, s):
        self.wfile.write((s + "\r\n").encode())

    def handle(self):
        self.send_line(f"220 mail.{DOMAIN} AXONE HOUSE KIT ESMTP")
        mail_from, rcpts = None, []
        while True:
            line = self.rfile.readline()
            if not line:
                return
            text = line.decode("utf-8", "replace").strip()
            up = text.upper()
            if up.startswith(("HELO", "EHLO")):
                self.send_line(f"250-mail.{DOMAIN}")
                self.send_line("250 SIZE 10485760")
            elif up.startswith("MAIL FROM:"):
                mail_from = text[10:].strip()
                rcpts = []
                self.send_line("250 OK")
            elif up.startswith("RCPT TO:"):
                addr = re.search(r"<([^>]+)>", text)
                addr = (addr.group(1) if addr else text[8:]).strip().lower()
                local, _, dom = addr.partition("@")
                if dom == DOMAIN and local in ALIASES:
                    rcpts.append(addr)
                    self.send_line("250 OK")
                else:
                    self.send_line("550 no such seat at axone.me "
                                   "(reasoning: alias table; lift: "
                                   "founder seats the alias)")
            elif up == "DATA":
                if not rcpts:
                    self.send_line("503 need RCPT first")
                    continue
                self.send_line("354 end with <CR><LF>.<CR><LF>")
                chunks = []
                while True:
                    chunk = self.rfile.readline()
                    if chunk in (b".\r\n", b".\n", b""):
                        break
                    if chunk.startswith(b".."):
                        chunk = chunk[1:]
                    chunks.append(chunk)
                raw = b"".join(chunks)
                name = deliver(raw, rcpts)
                self.send_line(f"250 OK queued {name}")
                mail_from, rcpts = None, []
            elif up == "RSET":
                mail_from, rcpts = None, []
                self.send_line("250 OK")
            elif up == "QUIT":
                self.send_line("221 bye")
                return
            elif up == "NOOP":
                self.send_line("250 OK")
            else:
                self.send_line("502 command not seated")


# ---------------- POP3 read ----------------
class POP3(socketserver.StreamRequestHandler):
    def send_line(self, s):
        self.wfile.write((s + "\r\n").encode())

    def handle(self):
        self.send_line(f"+OK mail.{DOMAIN} AXONE HOUSE KIT POP3")
        user = None
        deleted = set()
        while True:
            line = self.rfile.readline()
            if not line:
                return
            parts = line.decode("utf-8", "replace").strip().split()
            if not parts:
                continue
            cmd, args = parts[0].upper(), parts[1:]
            msgs = messages()
            if cmd == "USER":
                user = args[0].lower() if args else ""
                self.send_line("+OK")
            elif cmd == "PASS":
                local = user.partition("@")[0] if user else ""
                if local in ALIASES:
                    self.send_line(f"+OK {len(msgs)} messages")
                else:
                    self.send_line("-ERR no such seat")
            elif cmd == "STAT":
                self.send_line(f"+OK {len(msgs)} "
                               f"{sum(len(m[1]) for m in msgs)}")
            elif cmd == "LIST":
                self.send_line(f"+OK {len(msgs)} messages")
                for i, (_, raw) in enumerate(msgs, 1):
                    self.send_line(f"{i} {len(raw)}")
                self.send_line(".")
            elif cmd == "RETR" and args:
                i = int(args[0]) - 1
                if 0 <= i < len(msgs):
                    raw = msgs[i][1]
                    self.send_line(f"+OK {len(raw)} octets")
                    self.wfile.write(raw.replace(b"\n.", b"\n.."))
                    if not raw.endswith(b"\n"):
                        self.wfile.write(b"\r\n")
                    self.send_line(".")
                else:
                    self.send_line("-ERR no such message")
            elif cmd == "DELE" and args:
                deleted.add(int(args[0]) - 1)
                self.send_line("+OK marked")
            elif cmd == "QUIT":
                for i in sorted(deleted, reverse=True):
                    if 0 <= i < len(msgs):
                        os.remove(os.path.join(mailbox_dir(), msgs[i][0]))
                self.send_line("+OK bye")
                return
            elif cmd == "CAPA":
                self.send_line("+OK")
                self.send_line("USER")
                self.send_line(".")
            else:
                self.send_line("-ERR not seated")


# ---------------- IMAP read (subset) ----------------
class IMAP(socketserver.StreamRequestHandler):
    def send_line(self, s):
        self.wfile.write((s + "\r\n").encode())

    def handle(self):
        self.send_line(f"* OK mail.{DOMAIN} AXONE HOUSE KIT IMAP ready")
        while True:
            line = self.rfile.readline()
            if not line:
                return
            text = line.decode("utf-8", "replace").strip()
            m = re.match(r"(\S+)\s+(\S+)(?:\s+(.*))?$", text)
            if not m:
                continue
            tag, cmd, args = m.group(1), m.group(2).upper(), m.group(3) or ""
            msgs = messages()
            if cmd == "CAPABILITY":
                self.send_line("* CAPABILITY IMAP4rev1")
                self.send_line(f"{tag} OK CAPABILITY completed")
            elif cmd == "LOGIN":
                user = args.split()[0].strip('"').lower() if args else ""
                if user.partition("@")[0] in ALIASES:
                    self.send_line(f"{tag} OK LOGIN completed")
                else:
                    self.send_line(f"{tag} NO no such seat")
            elif cmd == "LIST":
                self.send_line('* LIST (\\HasNoChildren) "/" INBOX')
                self.send_line(f"{tag} OK LIST completed")
            elif cmd in ("SELECT", "EXAMINE"):
                self.send_line(f"* {len(msgs)} EXISTS")
                self.send_line("* 0 RECENT")
                self.send_line("* OK [UIDVALIDITY 1] UIDs valid")
                self.send_line(f"{tag} OK [READ-WRITE] SELECT completed")
            elif cmd == "FETCH":
                fm = re.match(r"(\d+)", args)
                i = int(fm.group(1)) - 1 if fm else -1
                if 0 <= i < len(msgs):
                    raw = msgs[i][1]
                    self.send_line(f"* {i+1} FETCH (RFC822 {{{len(raw)}}}")
                    self.wfile.write(raw)
                    self.send_line(")")
                    self.send_line(f"{tag} OK FETCH completed")
                else:
                    self.send_line(f"{tag} NO no such message")
            elif cmd == "LOGOUT":
                self.send_line("* BYE")
                self.send_line(f"{tag} OK LOGOUT completed")
                return
            elif cmd in ("NOOP", "CLOSE"):
                self.send_line(f"{tag} OK completed")
            else:
                self.send_line(f"{tag} BAD not seated")


def serve(http_port=8080, smtp_port=2525, pop3_port=1110, imap_port=1143,
          bind="127.0.0.1"):
    servers = []
    for cls, port in ((ThreadingHTTPServer, http_port),):
        s = cls((bind, port), HTTP)
        servers.append(s)
    class ReuseServer(socketserver.ThreadingTCPServer):
        allow_reuse_address = True
        daemon_threads = True
    for handler, port in ((SMTP, smtp_port), (POP3, pop3_port),
                          (IMAP, imap_port)):
        servers.append(ReuseServer((bind, port), handler))
    for s in servers:
        threading.Thread(target=s.serve_forever, daemon=True).start()
    return servers


def queue_outbound(to, subject, body):
    """Seat an outbound message in the outbox with a receipt.
    Relay is a named seat: HOUSE_KIT_RELAY=host:port with credentials
    in env only, or public DNS activation. Never forged, never silent."""
    msg = EmailMessage()
    msg["From"] = ROOT_ADDR
    msg["To"] = to
    msg["Subject"] = subject
    msg["Date"] = time.strftime("%a, %d %b %Y %H:%M:%S +0000",
                                time.gmtime())
    msg.set_content(body)
    raw = msg.as_bytes(policy=policy.SMTP)
    name = f"{int(time.time()*1000)}.eml"
    with open(os.path.join(home("outbox"), name), "wb") as f:
        f.write(raw)
    h = receipt("outbox", {"file": name, "to": to, "subject": subject,
                           "sha256": hashlib.sha256(raw).hexdigest()})
    return name, h


def main():
    ap = argparse.ArgumentParser(description="AXONE HOUSE KIT")
    ap.add_argument("cmd", choices=("serve", "status", "send"))
    ap.add_argument("--http", type=int, default=8080)
    ap.add_argument("--smtp", type=int, default=2525)
    ap.add_argument("--pop3", type=int, default=1110)
    ap.add_argument("--imap", type=int, default=1143)
    ap.add_argument("--bind", default="127.0.0.1")
    ap.add_argument("--to")
    ap.add_argument("--subject", default="AXONE ROOT")
    ap.add_argument("--body", default="")
    a = ap.parse_args()
    if a.cmd == "serve":
        serve(a.http, a.smtp, a.pop3, a.imap, a.bind)
        print(f"HOUSE KIT live http://{a.bind}:{a.http}/ "
              f"smtp {a.bind}:{a.smtp} pop3 {a.bind}:{a.pop3} "
              f"imap {a.bind}:{a.imap} store alias -> {STORE_URL}",
              flush=True)
        threading.Event().wait()
    elif a.cmd == "status":
        print(json.dumps({"home": HOME, "messages": len(messages()),
                          "outbox": len(os.listdir(home("outbox"))),
                          "manifest": MANIFEST}, indent=2))
    elif a.cmd == "send":
        if not a.to:
            sys.exit("--to required")
        name, h = queue_outbound(a.to, a.subject, a.body)
        print(f"queued {name} receipt {h} relay seat: "
              "HOUSE_KIT_RELAY or DNS activation")


if __name__ == "__main__":
    main()
